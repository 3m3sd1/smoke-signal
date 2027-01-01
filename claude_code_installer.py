"""Turn the Claude Code adapter on or off in the user's personal Claude Code settings.

The hook program is copied beside those settings, so it keeps working when Smoke Signal moves. Other settings and hooks
stay as they are.
"""

from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from uuid import uuid4

SOURCE = Path(__file__).resolve().parent / "adapters" / "claude-code"
MARK = "smoke-signal"
# Claude Code settings from before the client could install this contain the older mark in a Python command.
OLD_MARK = "smoke-signal-claude-adapter"
# Event: (matcher, runs beside Claude). Tool events are frequent, so Claude does not wait for them.
EVENTS = {
    "UserPromptSubmit": (None, False),
    "PreToolUse": ("AskUserQuestion|ExitPlanMode", False),
    "PermissionRequest": (None, False),
    "Notification": ("permission_prompt", False),
    "PostToolUse": (None, True),
    "PostToolUseFailure": (None, True),
    "Stop": (None, False),
    "StopFailure": (None, False),
    "Interrupt": (None, False),
    "SessionEnd": (None, False),
}


class ClaudeInstallError(Exception):
    """An installer error safe to show in the desktop app."""


def claude_folder():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")


@lru_cache
def hook_name():
    """The name changes with the program, so an update never replaces a file that is running."""
    content = (SOURCE / "hook.cs").read_bytes().replace(b"\r\n", b"\n") + (SOURCE / "logo.png").read_bytes()
    return f"claude-hook-{sha256(content).hexdigest()[:12]}.exe"


def build_hook(target):
    """Compile the hook with the C# compiler included in Windows."""
    compiler = Path(os.environ["WINDIR"]) / "Microsoft.NET" / "Framework64" / "v4.0.30319" / "csc.exe"
    done = subprocess.run(
        [compiler, "/nologo", "/optimize", "/warnaserror", "/target:winexe", "/platform:anycpu", f"/out:{target}",
         "/reference:System.Web.Extensions.dll", f"/resource:{SOURCE / 'logo.png'},logo.png", SOURCE / "hook.cs"],
        capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    if done.returncode:
        raise OSError(done.stdout.decode(errors="replace"))


def _hook_program():
    bundled = SOURCE / hook_name()
    if bundled.is_file():
        return bundled.read_bytes()
    with TemporaryDirectory() as folder:
        built = Path(folder) / "hook.exe"
        build_hook(built)
        return built.read_bytes()


def _read_settings(path):
    try:
        text = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        return {}
    settings = json.loads(text) if text.strip() else {}
    hooks = settings.get("hooks", {}) if isinstance(settings, dict) else None
    if not isinstance(hooks, dict) or not all(
            isinstance(groups, list) and all(isinstance(group, dict) and isinstance(group.get("hooks"), list) for group in groups)
            for groups in hooks.values()):
        raise ValueError
    return settings


def _is_ours(hook):
    if not isinstance(hook, dict):
        return False
    command = str(hook.get("command", "")).replace("/", "\\").split("\\")
    return (command[-2:-1] == [MARK] and command[-1].startswith("claude-hook-")
            or any(OLD_MARK in str(part) for part in hook.get("args") or []))


def without_ours(settings):
    hooks = {}
    for event, groups in settings.get("hooks", {}).items():
        kept = []
        for group in groups:
            rest = [hook for hook in group["hooks"] if not _is_ours(hook)]
            if rest or not group["hooks"]:
                kept.append(group | {"hooks": rest})
        if kept or not groups:
            hooks[event] = kept
    result = dict(settings)
    if hooks:
        result["hooks"] = hooks  # Keeps its place in the file.
    elif settings.get("hooks"):
        del result["hooks"]
    return result


def with_ours(settings, program, token_file, port):
    settings = without_ours(settings)
    hooks = dict(settings.get("hooks", {}))
    for event, (matcher, beside) in EVENTS.items():
        hook = {"type": "command", "command": str(program), "args": [str(port), str(token_file)], "timeout": 5}
        group = ({"matcher": matcher} if matcher else {}) | {"hooks": [hook | ({"async": True} if beside else {})]}
        hooks[event] = [*hooks.get(event, []), group]
    return settings | {"hooks": hooks}


def _has_ours(settings):
    return any(_is_ours(hook) for groups in settings.get("hooks", {}).values() for group in groups for hook in group["hooks"])


def claude_status(token_file, port):
    """Return missing, unreadable, off, blocked, outdated or on."""
    folder = claude_folder()
    if not folder.is_dir():
        return "missing"
    try:
        settings = _read_settings(folder / "settings.json")
    except (OSError, ValueError, RecursionError):
        return "unreadable"
    if not _has_ours(settings):
        return "off"
    program = folder / MARK / hook_name()
    wanted = with_ours(settings, program, token_file.absolute(), port)
    ours = lambda value: [(event, group) for event, groups in value["hooks"].items() for group in groups
                          if any(_is_ours(hook) for hook in group["hooks"])]
    if not program.is_file() or sorted(map(repr, ours(settings))) != sorted(map(repr, ours(wanted))):
        return "outdated"
    return "blocked" if settings.get("disableAllHooks") is True else "on"


def _change(folder, change):
    # A link to a settings file kept elsewhere stays a link.
    path = (folder / "settings.json").resolve()
    try:
        before = _read_settings(path)
    except (ValueError, RecursionError):
        raise ClaudeInstallError("Your Claude Code settings file has a mistake in it, so it was left unchanged. "
                                 f"Fix it and try again: {path}") from None
    after = change(before)
    if after == before:
        return
    staged = path.with_name(f"settings.json.{uuid4().hex}.smoke-signal")
    try:
        staged.write_bytes((json.dumps(after, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


def _remove_programs(folder, keep=None):
    for path in (folder / MARK).glob("claude-hook-*.exe"):
        if path.name != keep:
            try:
                path.unlink()
            except OSError:
                pass  # It is running. The next change removes it.
    try:
        (folder / MARK).rmdir()
    except OSError:
        pass


def connect_claude(token_file, port):
    folder = claude_folder()
    if not folder.is_dir():
        raise ClaudeInstallError("Claude Code was not found on this PC. Install it and open it once, then try again.")
    try:
        program = folder / MARK / hook_name()
        if not program.is_file():
            program.parent.mkdir(exist_ok=True)
            staged = program.with_suffix(f".{uuid4().hex}.new")
            try:
                staged.write_bytes(_hook_program())
                staged.replace(program)
            finally:
                staged.unlink(missing_ok=True)
        _change(folder, lambda settings: with_ours(settings, program, token_file.absolute(), port))
        _remove_programs(folder, keep=program.name)
    except OSError:
        raise ClaudeInstallError("Could not write to your Claude Code folder. Check folder access and try again.") from None


def disconnect_claude():
    folder = claude_folder()
    try:
        _change(folder, without_ours)
        _remove_programs(folder)
    except OSError:
        raise ClaudeInstallError("Could not write to your Claude Code folder. Check folder access and try again.") from None


if __name__ == "__main__":  # The desktop build: put the finished hook program in the given folder.
    build_hook(Path(sys.argv[1]) / hook_name())
