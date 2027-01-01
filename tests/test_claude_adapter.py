import json
import os
from pathlib import Path
from secrets import token_urlsafe
import socket
import subprocess
from tempfile import TemporaryDirectory
import time
import unittest
from unittest.mock import patch

from activity_adapters import AdapterListener
from adapter_state import AdapterState
import claude_code_installer as installer


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


@unittest.skipUnless(os.name == "nt", "the hook is a Windows program")
class ClaudeAdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hook = Path(cls.enterClassContext(TemporaryDirectory())) / "hook.exe"
        installer.build_hook(cls.hook)

    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory()))
        token = token_urlsafe(32)
        self.token_file = self.root / "adapter.token"
        self.token_file.write_text(token + "\n", encoding="ascii")
        self.listener = self.enterContext(AdapterListener(token, 0))
        self.port = self.listener.port
        self.state = AdapterState()
        self.now = time.time()

    def run_hook(self, body, port=None):
        done = subprocess.run([self.hook, str(port or self.port), self.token_file], input=body, capture_output=True,
                              timeout=20, env=os.environ | {"TMP": str(self.root), "TEMP": str(self.root)})
        self.assertEqual((done.returncode, done.stdout, done.stderr), (0, b"", b""))

    def tell(self, event, session="chat-1", port=None, **details):
        self.run_hook(json.dumps({"session_id": session, "hook_event_name": event, **details}).encode(), port)

    def later(self, seconds):
        """Let time pass by moving what the hook remembers into the past."""
        self.now += seconds
        for path in (self.root / "smoke-signal-claude").iterdir():
            notes = json.loads(path.read_bytes())
            path.write_text(json.dumps({key: value - seconds if key in ("next", "ended") else value
                                        for key, value in notes.items()}), encoding="ascii")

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
        self.later(21)
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "working")

    def test_late_tool_event_does_not_restart_finished_work(self):
        self.tell("UserPromptSubmit", prompt="Go")
        self.tell("Stop", last_assistant_message="Done")
        self.later(1)
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "landed")
        self.later(5)
        self.tell("PostToolUse", tool_name="Bash")
        self.assertEqual(self.shown()[0], "working")

    def test_activity_is_not_sent_for_every_tool(self):
        self.tell("UserPromptSubmit", prompt="Go")
        for _ in range(5):
            self.tell("PostToolUse", tool_name="Read")
        self.assertEqual([kind for kind, _ in self.shown()[1]], ["input", "activity"])

    def test_text_is_cleaned_and_shortened(self):
        for prompt, expected in (
            ('Look <pasted_content id="1">\n\u00e5\n</pasted_content id="1"> \ud83d', "Look \u00e5"),
            ("<system-reminder>private</system-reminder>\nHello", "Hello"),
            ("\u00e5" * 5000, "\u00e5" * 400),
            ("x" * 399 + "\U0001f600", "x" * 399),
            ("   ", None),
        ):
            with self.subTest(expected=expected and expected[:20]):
                self.tell("UserPromptSubmit", prompt=prompt)
                events = self.listener.drain()
                self.assertEqual([event.text for event in events if event.kind == "input"], [expected] if expected else [])

    def test_large_and_odd_tool_results_do_not_lose_the_event(self):
        deep = {}
        for _ in range(200):
            deep = {"__type": "x", "next": [deep]}
        self.tell("PostToolUse", tool_name="Read", tool_response={"text": "x" * 5_000_000, "deep": deep})
        self.assertEqual(self.shown(), ("working", [("activity", "Claude used Read")]))

    def test_events_carry_the_name_and_logo(self):
        self.tell("UserPromptSubmit", prompt="Go")
        app = self.listener.drain()[0].app
        self.assertEqual(app.name, "Claude")

    def test_never_fails_or_speaks_and_is_quick_when_the_client_is_closed(self):
        for body in (b"", b"[]", b"{}", b'{"session_id":"../x"}',
                     b'{"session_id":"closed-client-test","hook_event_name":"PermissionRequest"}'):
            with self.subTest(body=body):
                started = time.perf_counter()
                self.run_hook(body, free_port())
                self.assertLess(time.perf_counter() - started, 2)


@unittest.skipUnless(os.name == "nt", "the hook is a Windows program")
class ClaudeInstallerTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory()))
        self.claude = self.root / "M\u00fcller, J" / ".claude"
        self.settings = self.claude / "settings.json"
        self.token_file = self.root / "My Apps" / "adapter.token"
        self.token_file.parent.mkdir()
        self.enterContext(patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.claude)}))

    def status(self, port=8788):
        return installer.claude_status(self.token_file, port)

    def test_connect_and_disconnect_leave_other_settings_as_they_were(self):
        self.claude.mkdir(parents=True)
        mine = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "beep"}]}], "Setup": []}, "model": "\u00e5"}
        self.settings.write_text(json.dumps(mine), encoding="utf-8")
        self.assertEqual(self.status(), "off")
        installer.connect_claude(self.token_file, 8788)
        connected = self.settings.read_bytes()
        self.assertEqual(self.status(), "on")
        self.assertEqual(json.loads(connected)["hooks"]["Stop"][0], mine["hooks"]["Stop"][0])
        installer.connect_claude(self.token_file, 8788)
        self.assertEqual(self.settings.read_bytes(), connected)
        installer.disconnect_claude()
        self.assertEqual(json.loads(self.settings.read_bytes()), mine)
        self.assertEqual([path.name for path in self.claude.iterdir()], ["settings.json"])

    def test_new_pc_without_settings_gets_a_working_hook(self):
        self.assertEqual(self.status(), "missing")
        with self.assertRaises(installer.ClaudeInstallError):
            installer.connect_claude(self.token_file, 8788)
        self.claude.mkdir(parents=True)
        token = token_urlsafe(32)
        self.token_file.write_text(token, encoding="ascii")
        with AdapterListener(token, 0) as listener:
            installer.connect_claude(self.token_file, listener.port)
            hook = json.loads(self.settings.read_bytes())["hooks"]["UserPromptSubmit"][0]["hooks"][0]
            subprocess.run([hook["command"], *hook["args"]], check=True, timeout=20,
                           input=b'{"session_id":"a","hook_event_name":"UserPromptSubmit","prompt":"Hi"}',
                           env=os.environ | {"TMP": str(self.root), "TEMP": str(self.root)})
            self.assertEqual([event.kind for event in listener.drain()], ["started", "input"])
        installer.disconnect_claude()
        self.assertEqual(json.loads(self.settings.read_bytes()), {})

    def test_moves_and_missing_files_are_noticed_and_repaired(self):
        self.claude.mkdir(parents=True)
        installer.connect_claude(self.token_file, 8788)
        self.assertEqual(self.status(port=9000), "outdated")
        self.token_file = self.root / "Moved" / "adapter.token"
        self.assertEqual(self.status(), "outdated")
        installer.connect_claude(self.token_file, 8788)
        self.assertEqual(self.status(), "on")
        next((self.claude / "smoke-signal").iterdir()).unlink()
        self.assertEqual(self.status(), "outdated")
        installer.connect_claude(self.token_file, 8788)
        self.assertEqual(self.status(), "on")
        settings = json.loads(self.settings.read_bytes())
        self.settings.write_text(json.dumps(settings | {"disableAllHooks": True}), encoding="utf-8")
        self.assertEqual(self.status(), "blocked")

    def test_replaces_the_older_python_hooks(self):
        self.claude.mkdir(parents=True)
        old = {"type": "command", "command": "python.exe", "args": ["-c", "# smoke-signal-claude-adapter", "8788"]}
        self.settings.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [old]}]}}), encoding="utf-8")
        self.assertEqual(self.status(), "outdated")
        installer.connect_claude(self.token_file, 8788)
        self.assertEqual(self.status(), "on")
        self.assertNotIn("python.exe", self.settings.read_text(encoding="utf-8"))

    def test_damaged_settings_stay_untouched(self):
        self.claude.mkdir(parents=True)
        for damaged in ('{"model": ', "[]", '{"hooks": []}', '{"hooks": {"Stop": [{}]}}'):
            with self.subTest(damaged=damaged):
                self.settings.write_text(damaged, encoding="utf-8")
                self.assertEqual(self.status(), "unreadable")
                for change in (lambda: installer.connect_claude(self.token_file, 8788), installer.disconnect_claude):
                    with self.assertRaises(installer.ClaudeInstallError):
                        change()
                self.assertEqual(self.settings.read_text(encoding="utf-8"), damaged)


if __name__ == "__main__":
    unittest.main()
