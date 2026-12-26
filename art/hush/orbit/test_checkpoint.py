"""Exercise the capture CLI with synthetic body samples. Never start Blender."""
from contextlib import redirect_stderr
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from PIL import Image

if __package__:
    from . import capture, checkpoint
else:
    import capture, checkpoint

from body_checks.gate import PROFILE, digest, revision
from body_checks.report import publish
from body_checks.screen import build_screen


def save(path, data):
    path.write_text(json.dumps(data), encoding="utf8")


class Checkpoint(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.blend, self.proof, self.side, self.detail = (
            root / p for p in ("take.blend", "take.mp4", "side.mp4", "detail.png"))
        self.raw, self.screen, self.form, self.out = (
            root / p for p in ("candidate.json", "screen.json", "checkpoint.json", "orbit"))
        for file in self.blend, self.proof, self.side:
            file.write_text(file.name)
        Image.new("L", (8, 8)).save(self.detail)
        names = sorted(PROFILE)
        row = [float(n.endswith(("cuff_width", "cuff_depth"))) for n in names]
        self.data = dict(names=names, rules=PROFILE, source=self.blend.name, sha256=digest(self.blend),
                         frames=[row.copy() for _ in range(3)], start=1, end=3, fps=25, loop=False,
                         mode="matched", blender="fixture")
        self.scan()
        self.ref = root / "reference.blend"
        self.ref.write_text("fixture ref")
        self.baseline = self.data | dict(source=self.ref.name, sha256=digest(self.ref),
                                         frames=[r.copy() for r in self.data["frames"]])
        self.compare()
        self.base = [self.blend, "--proof", self.proof, "--route", "Test", "--version", "v1", "--out", self.out]
        self.full = ["--screen", self.screen, "--checkpoint", self.form]
        self.prepare = ["--prepare", "--side", self.side, "--detail", self.detail]
        self.worker = self.enterContext(patch.object(capture, "subprocess"))
        self.worker.run.side_effect = self.launch
        self.probe = self.enterContext(patch.object(checkpoint.subprocess, "run"))
        self.timestamps([0, .04, .08])

    def timestamps(self, times):
        frames = [dict(best_effort_timestamp_time=t) for t in times]
        self.probe.return_value = SimpleNamespace(stdout=json.dumps(dict(frames=frames)), returncode=0, stderr="")

    def scan(self):
        save(self.raw, self.data)
        if self.raw.with_name("report.json").exists():
            self.compare()
        save(self.screen, build_screen(self.raw, self.blend, self.screen))

    def compare(self):
        save(self.ref.with_suffix(".json"), self.baseline)
        publish(self.ref.parent, self.baseline, self.data, False, revision(),
                dict(version="v1", proof_sha256=digest(self.proof)))

    def launch(self, cmd, **kwargs):
        self.assertEqual(cmd[-1], str(self.out.resolve()))
        save(self.out/"pending.json", dict(start=1, end=3, fps=25))
        return SimpleNamespace(returncode=0)

    def invoke(self, *options, error=None):
        args = ["capture.py", *map(str, self.base + list(options))]
        with patch("sys.argv", args), redirect_stderr(StringIO()) as err:
            if error is None:
                capture.main()
                return
            calls = self.worker.run.call_count
            with self.assertRaises(SystemExit):
                capture.main()
            self.assertIn(error, err.getvalue())
            self.assertEqual(calls, self.worker.run.call_count)

    def prepare_form(self):
        self.invoke(*self.full, *self.prepare)
        self.assertFalse(self.out.exists())
        form = json.loads(self.form.read_bytes())
        form.update(reviewer="fixture", authorization="fixture", decision="proceed")
        form["body"]["baseline_reason"] = "synthetic"
        for check in form["checks"].values():
            check.update(verdict="pass", notes="synthetic fixture")
        return form

    def test_first_pose_stops_before_proof_or_checkpoint(self):
        for metric, value in (("wrist_angle_deg", 55), ("cuff_glove_radial_offset", .2)):
            self.data["frames"][0][self.data["names"].index("arm.L."+metric)] = value
        self.scan()
        self.proof.unlink()
        self.invoke("--screen", self.screen, error="frame 1: wrist deflection (arm.L.wrist_angle_deg), cuff eccentricity")
        self.probe.assert_not_called()
        self.assertFalse(self.out.exists())

    def test_diagnostics(self):
        self.invoke(error="--screen")
        self.invoke("--frames", 1, 2, error="--screen")
        self.invoke("--frames", 1, 2, 3, "--screen", self.screen, error="proper subset")
        self.invoke("--frames", 165)
        self.assertTrue(json.loads((self.out/"job.json").read_bytes())["diagnostic"])

    def test_blocked_subset_only(self):
        self.data["frames"][0][self.data["names"].index("arm.L.wrist_angle_deg")] = 80
        self.scan()
        self.invoke("--frames", 1, 2, "--screen", self.screen)
        self.invoke(*self.full, error="frame 1")

    def test_checklist(self):
        self.invoke("--screen", self.screen, error="--checkpoint")
        form = self.prepare_form()
        self.invoke(*self.full, error="awaiting")
        for change in (dict(decision="rejected"), dict(authorization=""), dict(open_findings=["wrist"])):
            save(self.form, form | change)
            self.invoke(*self.full, error="BLOCKED")
        form["checks"]["side_slow"]["verdict"] = "fail"
        save(self.form, form)
        self.invoke(*self.full, error="side_slow")
        self.assertFalse(self.out.exists())

    def test_wrong_playback(self):
        for times in ([0, .04], [0, .08, .16]):
            self.timestamps(times)
            self.invoke(*self.full, *self.prepare, error="saved speed")
        self.assertFalse(self.form.exists())

    def test_body_resolution(self):
        self.baseline["frames"][0][self.data["names"].index("arm.L.wrist_angle_deg")] = 75
        self.compare()
        form = self.prepare_form()
        save(self.form, form)
        self.invoke(*self.full, error="unresolved body finding")
        for answer in form["body"]["resolutions"].values():
            answer.update(decision="intended", evidence="fixture")
        save(self.form, form)
        self.invoke(*self.full)

    def test_only_contacts_can_await_orbit(self):
        metric = next(k for k in self.data["names"] if ".intersects." in k)
        self.data["frames"][0][self.data["names"].index(metric)] = 10
        self.scan()
        self.compare()
        form = self.prepare_form()
        row = form["body"]["resolutions"]["1"]
        row.update(decision="verified-safe", evidence="synthetic")
        save(self.form, form)
        self.invoke(*self.full, error="unresolved body finding")
        for answer in form["body"]["resolutions"].values():
            answer.update(decision="orbit-only", evidence="fixture")
        save(self.form, form)
        self.invoke(*self.full)

    def test_missing_body_report(self):
        self.raw.with_name("report.json").unlink()
        self.invoke(*self.full, *self.prepare, error="report.json")

    def test_resume_and_changed_inputs(self):
        save(self.form, self.prepare_form())
        self.invoke(*self.full)
        self.invoke(*self.full)
        self.assertEqual(self.worker.run.call_count, 2)
        for file in (self.side, self.proof, self.blend, self.raw, self.detail):
            original = file.read_bytes()
            file.write_bytes(original + b" ")
            self.invoke(*self.full, error="BLOCKED")
            file.write_bytes(original)
        self.invoke(*self.full, "--loop", error="Loop")
        self.invoke(*self.full, "--route", "Other", error="Stale")
        (self.out/"reviews.pending").touch()
        self.invoke(*self.full, error="review already started")


if __name__ == "__main__":
    unittest.main()
