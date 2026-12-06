from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest
from unittest.mock import patch

import celebrate_skill_installer


class CelebrateSkillInstallerTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.home = self.root / "home"
        library = self.home / ".agents" / "skills"
        self.destination = library / "celebrate"
        self.settings = self.destination / "settings.json"
        module = self.root / "unpacked app" / "celebrate_skill_installer.py"
        self.bundle = module.parent / "skills" / "celebrate"
        (self.bundle / "scripts").mkdir(parents=True)
        (self.bundle / "SKILL.md").write_bytes(b"bundled skill\n")
        (self.bundle / "scripts" / "send-celebrate.ps1").write_bytes(b"bundled script\r\n")
        overrides = ExitStack()
        self.addCleanup(overrides.close)
        overrides.enter_context(patch.object(celebrate_skill_installer, "__file__", str(module)))
        overrides.enter_context(patch.object(Path, "home", return_value=self.home))
        self.token = self.root / "adapter.token"
        self.token.write_bytes(b"synthetic-adapter-token\r\n")

    def install(self, token_file=None, port=8793):
        return celebrate_skill_installer.install_celebrate_skill(token_file or self.token, port)

    def read_settings(self):
        return json.loads(self.settings.read_text(encoding="utf-8"))

    def test_installs_bundle_and_records_only_adapter_location(self):
        self.assertEqual(self.install(), "installed")
        for relative in ("SKILL.md", "scripts/send-celebrate.ps1"):
            self.assertEqual((self.destination / relative).read_bytes(), (self.bundle / relative).read_bytes())
        self.assertEqual(self.read_settings(), {"token_file": str(self.token), "adapter_port": 8793})
        self.assertTrue(all(self.token.read_bytes().strip() not in path.read_bytes()
                            for path in self.destination.rglob("*") if path.is_file()))

    def test_repeat_keeps_files_and_changed_configuration_replaces_only_settings(self):
        self.install()
        resources = [self.destination / "SKILL.md", self.destination / "scripts/send-celebrate.ps1"]
        for path in [self.settings, *resources]:
            os.utime(path, (1000000000, 1000000000))
        before = [path.stat().st_mtime_ns for path in [self.settings, *resources]]

        self.assertEqual(self.install(), "up-to-date")
        self.assertEqual([path.stat().st_mtime_ns for path in [self.settings, *resources]], before)
        override = self.root / "other token ü.token"
        self.assertEqual(self.install(override, 9210), "updated")
        self.assertEqual(self.read_settings(), {"token_file": str(override), "adapter_port": 9210})
        self.assertEqual([path.stat().st_mtime_ns for path in resources], before[1:])

    def test_refuses_to_overwrite_edited_resource(self):
        self.install()
        script = self.destination / "scripts" / "send-celebrate.ps1"
        script.write_bytes(b"user edit")
        before = self.settings.read_bytes()
        with self.assertRaisesRegex(celebrate_skill_installer.CelebrateInstallError, "different or edited"):
            self.install(port=9210)
        self.assertEqual(script.read_bytes(), b"user edit")
        self.assertEqual(self.settings.read_bytes(), before)

    def test_refuses_an_existing_same_named_user_skill(self):
        self.destination.mkdir(parents=True)
        existing = self.destination / "SKILL.md"
        existing.write_bytes(b"existing user skill")
        with self.assertRaisesRegex(celebrate_skill_installer.CelebrateInstallError, "different or edited"):
            self.install()
        self.assertEqual(list(self.destination.iterdir()), [existing])
        self.assertEqual(existing.read_bytes(), b"existing user skill")

    def test_refuses_to_overwrite_edited_settings(self):
        self.install()
        edited = self.settings.read_bytes().replace(b"\n}", b',\n  "custom": 1\n}')
        self.settings.write_bytes(edited)
        with self.assertRaisesRegex(celebrate_skill_installer.CelebrateInstallError, "different or edited"):
            self.install(port=9210)
        self.assertEqual(self.settings.read_bytes(), edited)

    def test_missing_bundle_leaves_the_library_untouched(self):
        (self.bundle / "scripts" / "send-celebrate.ps1").unlink()
        with self.assertRaisesRegex(celebrate_skill_installer.CelebrateInstallError, "bundled Celebrate skill"):
            self.install()
        self.assertFalse(self.home.exists())

    def test_concurrent_launches_publish_only_one_complete_skill(self):
        ready = Barrier(4)

        def click_install():
            ready.wait(timeout=5)
            return self.install()

        with ThreadPoolExecutor(max_workers=4) as launches:
            results = list(launches.map(lambda _: click_install(), range(4)))
        self.assertCountEqual(results, ["installed", "up-to-date", "up-to-date", "up-to-date"])
        self.assertEqual(list(self.destination.parent.iterdir()), [self.destination])
        self.assertEqual(self.read_settings(), {"token_file": str(self.token), "adapter_port": 8793})
