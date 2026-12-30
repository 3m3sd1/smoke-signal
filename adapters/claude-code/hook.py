"""Tell the Smoke Signal Windows client what Claude Code is doing.

Claude Code runs this for each hook event and passes the details on standard input. It never answers, never blocks
Claude and always succeeds: if the client is closed, nothing happens.
"""

from base64 import b64encode
from contextlib import contextmanager
from datetime import datetime, timezone
import http.client
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from uuid import uuid4

TOKEN_FILE = Path(__file__).resolve().parents[2] / "adapter.token"
LOGO_FILE = Path(__file__).with_name("logo.png")
PORT = 8788
NOTES = Path(tempfile.gettempdir()) / "smoke-signal-claude"
# Windows takes about two seconds to refuse a closed local port. An open one answers at once.
CONNECT_SECONDS = 0.25
ACTIVITY_SECONDS = 15
CLOSED_PAUSE_SECONDS = 20
# Tool events run beside Claude, so the last one can arrive just after the end.
LATE_SECONDS = 5
TEXT_LIMIT = 400
STALE_SECONDS = 2 * 24 * 60 * 60
HELPERS = {"subagent", "workflow", "teammate"}
SESSION = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,63}")
# Reports from helpers and scheduled wake-ups arrive as prompts too, wrapped in a tag. They are not the user's words.
AUTOMATIC = re.compile(r"\s*<(?!pasted_content)[a-z][a-z-]*[ >]")
PASTE_MARK = re.compile(r"</?pasted_content[^>]*>")
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.DOTALL)


def excerpt(text):
    if not isinstance(text, str):
        return None
    text = PASTE_MARK.sub(" ", text).encode("utf-8", "ignore").decode("utf-8")
    return " ".join(text.split())[:TEXT_LIMIT] or None


class Client:
    def __init__(self, port, token):
        self.port = port
        self.token = token
        self.reachable = True

    def send(self, kind, operation, text=None):
        if not self.reachable:
            return
        event = {
            "version": 2, "source": "claude-code", "name": "Claude",
            "logo": b64encode(LOGO_FILE.read_bytes()).decode("ascii"),
            "event_id": uuid4().hex, "kind": kind, "operation_id": operation,
            "occurred_at": datetime.now(timezone.utc).isoformat(timespec="microseconds"),
        }
        if text:
            event["text"] = text
        if self.post(event) == 400:
            # A client from before version 2 knows no logos.
            self.post({key: value for key, value in event.items() if key not in ("name", "logo")} | {"version": 1})

    def post(self, event):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=CONNECT_SECONDS)
        try:
            connection.connect()
            connection.sock.settimeout(1)
            connection.request("POST", "/events", json.dumps(event).encode("ascii"), {
                "Authorization": "Bearer " + self.token, "Content-Type": "application/json",
            })
            response = connection.getresponse()
            response.read()
            return response.status
        except (OSError, http.client.HTTPException):
            self.reachable = False
        finally:
            connection.close()


def handle(details, notes, client, now):
    """Send what one hook event means. `notes` is what this chat remembers between events."""
    event = details.get("hook_event_name")
    helper = details.get("agent_id")
    # One piece of work lasts from the user's message until Claude stops. The client cannot reopen a finished one.
    work = notes.get("work")

    def begin():
        notes["work"] = f"{details['session_id']}:{uuid4().hex}"
        return notes["work"]

    if event == "UserPromptSubmit" and not helper:
        work = work or begin()
        notes.pop("waiting", None)
        client.send("started", work)
        prompt = REMINDER.sub(" ", str(details.get("prompt") or ""))
        if not AUTOMATIC.match(prompt) and (text := excerpt(prompt)):
            client.send("input", work, text)
    elif event in ("PermissionRequest", "PreToolUse", "Notification"):
        # PreToolUse and Notification are set up only for questions and permission prompts.
        notes["waiting"] = helper or "main"
        client.send("attention", work or begin())
    elif event in ("PostToolUse", "PostToolUseFailure"):
        if not work and now < notes.get("ended", 0) + LATE_SECONDS:
            return
        waiting = notes.get("waiting")
        if waiting and waiting != (helper or "main"):
            return  # Another helper is still waiting for the user.
        if not waiting and work and now < notes.get("next", 0):
            return
        notes.pop("waiting", None)
        notes["next"] = now + ACTIVITY_SECONDS
        work = work or begin()
        client.send("started", work)
        client.send("activity", work, excerpt(f"Claude used {details.get('tool_name', 'a tool')}"))
        if not client.reachable:
            notes["next"] = now + CLOSED_PAUSE_SECONDS
    elif event == "Stop" and not helper and work:
        text = excerpt(details.get("last_assistant_message"))
        tasks = details.get("background_tasks")
        if any(isinstance(task, dict) and task.get("type") in HELPERS for task in tasks or []):
            notes.pop("waiting", None)
            client.send("started", work)
            if text:
                client.send("reply", work, text)
            return
        client.send("finished", work, text)
        notes.clear()
        notes["ended"] = now
    elif event in ("Interrupt", "StopFailure", "SessionEnd") and not helper:
        if work:
            client.send("cancelled", work)
        notes.clear()
        notes["ended"] = now


@contextmanager
def remembered(session):
    """Load and save one chat's notes. Tools can finish together, so only one event at a time may change them."""
    NOTES.mkdir(exist_ok=True)
    path = NOTES / session
    with open(path, "a+b") as stream:
        if os.name == "nt":
            import msvcrt
            for _ in range(100):
                try:
                    stream.seek(1 << 20)
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError:
                    time.sleep(0.02)
            else:
                raise TimeoutError
        stream.seek(0)
        try:
            notes = json.loads(stream.read())
        except ValueError:
            notes = {}
        yield notes
        stream.seek(0)
        stream.truncate()
        stream.write(json.dumps(notes).encode("ascii"))
        stream.flush()
        if os.name == "nt":
            stream.seek(1 << 20)
            msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)


def forget_old_chats(now):
    for path in NOTES.iterdir():
        try:
            if now - path.stat().st_mtime > STALE_SECONDS:
                path.unlink()
        except OSError:
            pass


def main():
    details = json.loads(sys.stdin.buffer.read())
    if not SESSION.fullmatch(details["session_id"]):
        return
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    client = Client(port, TOKEN_FILE.read_text(encoding="utf-8-sig").strip())
    now = time.time()
    with remembered(details["session_id"]) as notes:
        handle(details, notes, client, now)
    if details.get("hook_event_name") == "SessionEnd":
        forget_old_chats(now)


if __name__ == "__main__":
    try:
        main()
    except Exception:  # A display must never get in Claude's way.
        pass
