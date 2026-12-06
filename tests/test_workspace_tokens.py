from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from secrets import token_urlsafe
import sys
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest
from unittest.mock import patch

import desktop_client


class WorkspaceTokenTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        self.token_file = self.workspace / "adapter.token"

    def prepare(self, *argv):
        return desktop_client.prepare_adapter(desktop_client.parse_options(argv), self.workspace)

    def test_source_and_frozen_workspace_paths(self):
        self.assertEqual(desktop_client.workspace_root(), Path(desktop_client.__file__).parent)
        for folder in (self.workspace / "dist", self.workspace):
            with self.subTest(folder=folder), patch.object(sys, "frozen", True, create=True), \
                    patch.object(sys, "executable", str(folder / "Smoke Signal.exe")):
                self.assertEqual(desktop_client.workspace_root(), self.workspace)

    def test_existing_token_is_reused_without_rewriting_bom_or_line_ending(self):
        existing = b"\xef\xbb\xbfsynthetic-existing-token\r\n"
        self.token_file.write_bytes(existing)
        token, warning = self.prepare()
        self.assertIsNone(warning)
        self.assertTrue(token == "synthetic-existing-token")
        self.assertTrue(self.token_file.read_bytes() == existing)

    def test_simultaneous_first_launches_use_the_same_complete_token(self):
        ready_to_create = Barrier(4)

        def generate(size):
            ready_to_create.wait(timeout=5)
            return token_urlsafe(size)

        with patch.object(desktop_client, "token_urlsafe", side_effect=generate), \
                ThreadPoolExecutor(max_workers=4) as launches:
            pending_launches = [launches.submit(self.prepare) for _ in range(4)]
            first, *other_launches = [pending.result() for pending in pending_launches]
        token, warning = first
        self.assertIsNone(warning)
        self.assertIsNotNone(token)
        self.assertTrue(all(result == first for result in other_launches))
        self.assertTrue(self.token_file.read_text(encoding="ascii").strip() == token)
        self.assertEqual(list(self.workspace.iterdir()), [self.token_file])

    def test_explicit_opt_out_and_missing_override_do_not_create_tokens(self):
        self.assertEqual(self.prepare("--no-adapters"), (None, None))
        override = self.workspace / "override.token"
        token, warning = self.prepare("--adapter-token-file", str(override))
        self.assertIsNone(token)
        self.assertIn("adapter token file", warning)
        self.assertEqual(list(self.workspace.iterdir()), [])

    def test_invalid_token_does_not_leak_or_get_overwritten(self):
        for invalid in (b"private invalid token", b"p" * 1100, b"\xff"):
            self.token_file.write_bytes(invalid)
            token, warning = self.prepare()
            self.assertIsNone(token)
            self.assertIn("invalid bearer token", warning)
            self.assertTrue(invalid not in warning.encode())
            self.assertTrue(self.token_file.read_bytes() == invalid)

    def test_publisher_keeps_diagnostic_in_workspace_and_removes_private_tokens(self):
        publisher = desktop_client.Publisher("http://example.invalid", "display-fixture",
                                             self.workspace, "adapter-fixture")
        publisher.pulse("input")
        publisher.pulse("reply", "Tokens were display-fixture and adapter-fixture.")
        _, _, summary, _ = publisher.pending[0]
        self.assertNotIn("display-fixture", summary)
        self.assertNotIn("adapter-fixture", summary)
        self.assertTrue((self.workspace / "dropped-signals.log").read_text().endswith("input no_text\n"))
