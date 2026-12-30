import importlib.util
import io
import json
from pathlib import Path
from secrets import token_urlsafe
import socket
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from activity_adapters import AdapterListener
from adapter_state import AdapterState

HOOK = Path(__file__).parents[1] / "adapters" / "claude-code" / "hook.py"
spec = importlib.util.spec_from_file_location("claude_hook", HOOK)
hook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class ClaudeAdapterTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        token = token_urlsafe(32)
        (root / "adapter.token").write_text(token + "\n", encoding="ascii")
        self.enterContext(patch.object(hook, "TOKEN_FILE", root / "adapter.token"))
        self.enterContext(patch.object(hook, "NOTES", root / "notes"))
        self.listener = self.enterContext(AdapterListener(token, 0))
        self.port = self.listener.port
        self.state = AdapterState()
        self.now = time.time()

    def tell(self, event, session="chat-1", port=None, **details):
        body = json.dumps({"session_id": session, "hook_event_name": event, **details}).encode()
        with patch.object(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(body))), \
                patch.object(sys, "argv", ["hook.py", str(port or self.port)]), \
                patch.object(hook.time, "time", return_value=self.now):
            hook.main()

    def shown(self, codex="quiet"):
        state, _, signals = self.state.poll(self.now, codex, int(codex == "working"), self.listener.drain())
        return state, [(kind, text) for kind, text, _ in signals]

    def test_message_works_then_lands_with_the_reply(self):
        self.tell("UserPromptSubmit", prompt="Fix the lamp")
        self.assertEqual(self.shown(), ("working", [("input", "Fix the lamp")]))
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown(), ("working", [("activity", "Claude used Bash")]))
        self.tell("Stop", last_assistant_message="The lamp\nis fixed.", background_tasks=[])
        self.assertEqual(self.shown(), ("landed", [("reply", "The lamp is fixed.")]))
        self.tell("UserPromptSubmit", prompt="Thanks")
        self.assertEqual(self.shown()[0], "working")

    def test_question_asks_for_attention_until_that_agent_goes_on(self):
        self.tell("UserPromptSubmit", prompt="Go")
        self.tell("PermissionRequest", tool_name="Bash")
        self.assertEqual(self.shown()[0], "attention")
        self.tell("PostToolUse", tool_name="Read", agent_id="helper")
        self.assertEqual(self.shown()[0], "attention")
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "working")

    def test_two_chats_land_only_when_both_are_done(self):
        for session in ("one", "two"):
            self.tell("UserPromptSubmit", session, prompt="Go")
        self.tell("Stop", "one", last_assistant_message="Done")
        self.assertEqual(self.shown()[0], "working")
        self.tell("Stop", "two", last_assistant_message="Done too")
        self.assertEqual(self.shown()[0], "landed")

    def test_stopping_or_failing_does_not_land(self):
        for event in ("Interrupt", "StopFailure", "SessionEnd"):
            with self.subTest(event=event):
                self.tell("UserPromptSubmit", prompt="Go")
                self.shown()
                self.tell(event)
                self.assertEqual(self.shown()[0], "working")
                self.now += 301
                self.assertEqual(self.shown()[0], "quiet")

    def test_stays_working_while_helpers_run_but_not_for_a_server(self):
        self.tell("UserPromptSubmit", prompt="Go")
        self.tell("Stop", last_assistant_message="Helper started", background_tasks=[{"type": "subagent"}])
        self.assertEqual(self.shown()[0], "working")
        self.tell("UserPromptSubmit", prompt="<task-notification> <task-id>1</task-id> </task-notification>")
        self.assertEqual(self.shown(), ("working", []))
        self.tell("Stop", last_assistant_message="All done", background_tasks=[{"type": "shell"}])
        self.assertEqual(self.shown(), ("landed", [("reply", "All done")]))

    def test_message_sent_during_work_does_not_leave_work_open(self):
        self.tell("UserPromptSubmit", prompt="Go", prompt_id="a")
        self.tell("UserPromptSubmit", prompt="Also this", prompt_id="b")
        self.tell("Stop", last_assistant_message="Both done")
        self.assertEqual(self.shown()[0], "landed")

    def test_client_opened_halfway_catches_up(self):
        closed = free_port()
        self.tell("UserPromptSubmit", port=closed, prompt="Go")
        self.tell("PostToolUse", port=closed, tool_name="Bash")
        self.assertEqual(self.shown()[0], "quiet")
        self.now += hook.CLOSED_PAUSE_SECONDS + 1
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "working")

    def test_late_tool_event_does_not_restart_finished_work(self):
        self.tell("UserPromptSubmit", prompt="Go")
        self.tell("Stop", last_assistant_message="Done")
        self.now += 1
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "landed")
        self.now += hook.LATE_SECONDS
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "working")

    def test_activity_is_not_sent_for_every_tool(self):
        self.tell("UserPromptSubmit", prompt="Go")
        for _ in range(5):
            self.tell("PostToolUse", tool_name="Read")
        self.assertEqual([kind for kind, _ in self.shown()[1]], ["input", "activity"])

    def test_text_is_cleaned_and_shortened(self):
        self.assertEqual(hook.excerpt('Look <pasted_content id="1">\nå\n</pasted_content id="1"> \ud83d'), "Look å")
        self.assertEqual(len(hook.excerpt("å" * 5000)), hook.TEXT_LIMIT)
        self.tell("UserPromptSubmit", prompt="<system-reminder>private</system-reminder>\nHello")
        self.assertEqual(self.shown()[1], [("input", "Hello")])

    def test_a_client_without_logos_still_gets_the_event(self):
        def old_client(event):
            sent.append(event)
            return 400 if event["version"] == 2 else 202
        sent = []
        with patch.object(hook.Client, "post", side_effect=old_client):
            self.tell("UserPromptSubmit", prompt="Fix the lamp")
        self.assertEqual([event["version"] for event in sent], [2, 1, 2, 1])
        self.assertEqual(sent[2]["event_id"], sent[3]["event_id"])
        self.assertFalse({"name", "logo"} & sent[3].keys())

    def test_never_fails_or_speaks_and_is_quick_when_the_client_is_closed(self):
        for body in (b"", b"[]", b"{}", b'{"session_id":"../x"}',
                     b'{"session_id":"closed-client-test","hook_event_name":"SessionEnd"}'):
            with self.subTest(body=body):
                started = time.perf_counter()
                done = subprocess.run([sys.executable, "-I", "-S", "-B", HOOK, str(free_port())], input=body, capture_output=True, timeout=20)
                self.assertEqual((done.returncode, done.stdout, done.stderr), (0, b"", b""))
                self.assertLess(time.perf_counter() - started, 3)

    def test_install_keeps_other_settings_and_can_be_undone(self):
        spec = importlib.util.spec_from_file_location("claude_install", HOOK.with_name("install.py"))
        install = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(install)
        mine = {"model": "opus", "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "beep"}]}]}}
        once = install.with_ours(json.loads(json.dumps(mine)), 8788)
        self.assertEqual(once["hooks"]["Stop"][0], mine["hooks"]["Stop"][0])
        self.assertEqual(install.with_ours(once, 8788), once)
        self.assertEqual(install.without_ours(once), mine)
        with patch.object(install, "HOOK", Path("missing.py")):
            hook = install.command(8788, False)
        self.assertEqual(subprocess.run([hook["command"], *hook["args"]], input=b"{}", capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
