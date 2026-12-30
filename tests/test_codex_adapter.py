"""Codex events use the same contract, name and logo rules as every other adapter."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from activity_adapters import read_event
from adapters.codex.adapter import CodexAdapter


class CodexAdapterTests(unittest.TestCase):
    def test_a_message_becomes_a_contract_event_with_the_codex_logo(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "rollout-test.jsonl"
            path.write_text("", encoding="utf-8")
            codex = CodexAdapter(Path(folder))
            self.assertEqual(codex.poll(0), ("quiet", 0, []))
            stamp = (datetime.now(timezone.utc) + timedelta(seconds=1)).isoformat().replace("+00:00", "Z")
            with path.open("a", encoding="utf-8") as log:
                for payload in ({"type": "task_started", "turn_id": "t"},
                                {"type": "user_message", "message": "Fix the lamp " + "x" * 2000}):
                    log.write(json.dumps({"timestamp": stamp, "type": "event_msg", "payload": payload}) + "\n")
            events = []
            for now in (1, 2, 3):
                state, active, new = codex.poll(now)
                events += new
        self.assertEqual((state, active), ("working", 1))
        event, = (read_event(event, built_in=True) for event in events if event["kind"] == "input")
        self.assertEqual((event.source, event.app.name), ("codex", "Codex"))
        self.assertTrue(event.text.startswith("Fix the lamp"))
        with self.assertRaises(ValueError):  # Other programs cannot pose as Codex.
            read_event(events[0])


if __name__ == "__main__":
    unittest.main()
