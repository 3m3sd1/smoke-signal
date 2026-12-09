import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from desktop_client import read_client_settings, save_client_settings


class DesktopConnectionTests(unittest.TestCase):
    def setUp(self):
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.path = Path(workspace.name) / "client.json"

    def test_first_run_and_unreadable_settings_use_defaults(self):
        self.assertEqual(read_client_settings(self.path), ("http://localhost:8787", "", None))
        self.path.mkdir()
        address, token, warning = read_client_settings(self.path)
        self.assertEqual((address, token), ("http://localhost:8787", ""))
        self.assertTrue(warning)

    def test_settings_reopen_and_cleared_values_stay_blank(self):
        address = "  http://display.local:8787/  "
        token = "synthetic-token"
        with patch("desktop_client.protect_client_token", return_value=b"encrypted") as protect:
            save_client_settings(self.path, address, token)
        protect.assert_called_once_with(token.encode("utf-8"))
        self.assertNotIn(token, self.path.read_text(encoding="utf-8"))

        with patch("desktop_client.protect_client_token", return_value=token.encode("utf-8")) as unprotect:
            self.assertEqual(read_client_settings(self.path), (address, token, None))
        unprotect.assert_called_once_with(b"encrypted", decrypt=True)

        save_client_settings(self.path, "", "")
        self.assertEqual(read_client_settings(self.path), ("", "", None))
        self.assertIsNone(json.loads(self.path.read_bytes())["display_token_dpapi"])

    def test_bad_saved_token_preserves_the_address_with_a_generic_warning(self):
        address = "display.local:8787"
        for invalid in ("invalid-token!", "ZW5jcnlwdGVk"):
            with self.subTest(invalid=invalid):
                data = json.dumps({"address": address, "display_token_dpapi": invalid})
                self.path.write_text(data, encoding="utf-8")
                with patch("desktop_client.protect_client_token", side_effect=OSError("private details")):
                    actual_address, token, warning = read_client_settings(self.path)
                self.assertEqual((actual_address, token), (address, ""))
                self.assertIn("display token", warning)
                self.assertNotIn(invalid, warning)
                self.assertNotIn("private details", warning)
                self.assertEqual(self.path.read_text(encoding="utf-8"), data)

    def test_atomic_write_failure_leaves_previous_settings_and_cleans_staging(self):
        save_client_settings(self.path, "display.local:8787", "")
        with patch.object(Path, "replace", side_effect=OSError("replace failed")), self.assertRaises(OSError):
            save_client_settings(self.path, "another-display.local", "")
        self.assertEqual(read_client_settings(self.path), ("display.local:8787", "", None))
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    @unittest.skipUnless(os.name == "nt", "Windows data protection required")
    def test_windows_data_protection_round_trip(self):
        saved = ("https://display.local", "synthetic-display-credential")
        save_client_settings(self.path, *saved)
        self.assertNotIn(saved[1], self.path.read_text(encoding="utf-8"))
        self.assertEqual(read_client_settings(self.path), (*saved, None))
