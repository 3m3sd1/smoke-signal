"""Run with python -B art/hush/body_checks/test_screen.py."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from body_checks import screen


class ScreenTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.source = self.root/"take.blend"
        self.source.write_bytes(b"saved scene fixture")
        self.capture = self.root/"candidate.json"
        self.out = self.root/"checks"/"screen.json"
        self.names = sorted(screen.PROFILE)
        self.data = dict(start=1, end=5, fps=30, loop=False, names=self.names, rules=screen.PROFILE,
                         frames=[[0.]*len(self.names) for _ in range(5)], source=self.source.name,
                         sha256=screen.digest(self.source))
        for side in "LR":
            for field in ("width","depth"):
                self.set_metric(f"arm.{side}.cuff_{field}", [.56]*5)

    def set_metric(self, name, values):
        for row,value in zip(self.data["frames"],values):
            row[self.names.index(name)] = value

    def run_cli(self):
        self.capture.write_text(json.dumps(self.data))
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return screen.main([str(self.capture),"--candidate",str(self.source),"--out",str(self.out)])

    def test_first_frame_both_findings(self):
        self.set_metric("arm.L.wrist_angle_deg", [49.302])
        self.set_metric("arm.L.cuff_glove_radial_offset", [.09021])
        self.set_metric("arm.R.wrist_angle_deg", [19.79])
        self.set_metric("arm.R.cuff_glove_radial_offset", [.0106])
        self.assertEqual(self.run_cli(),1)
        with self.assertRaisesRegex(ValueError, "frame 1.*wrist.*cuff"):
            screen.validate_screen(self.out,self.source)
        blocked = screen.validate_screen(self.out,self.source,diagnostic=True)
        self.assertEqual(blocked["status"],"blocked")
        self.assertEqual([r["metric"] for r in blocked["findings"]],
                         ["arm.L.wrist_angle_deg","arm.L.cuff_glove_radial_offset"])

    def test_both_sides_independent_and_size_normalized(self):
        for side in "LR":
            for field,value in (("wrist_angle_deg",46),("cuff_glove_radial_offset",.08)):
                metric = f"arm.{side}.{field}"
                self.set_metric(metric,[value])
                row, = screen.screen_frames(self.data)
                self.assertEqual((row["frame"],row["metric"]),(1,metric))
                self.set_metric(metric,[0])
        self.set_metric("arm.R.cuff_depth",[.4])
        self.set_metric("arm.R.cuff_glove_radial_offset",[.06])
        row, = screen.screen_frames(self.data)
        self.assertAlmostEqual(row["limit"],.05)

    def test_valid_limits_and_no_overwrite(self):
        self.set_metric("arm.R.wrist_angle_deg",[45])
        self.set_metric("arm.R.cuff_glove_radial_offset",[.07])
        self.assertEqual(self.run_cli(),0)
        self.assertEqual(screen.validate_screen(self.out,self.source)["status"],"pass")
        self.assertEqual(self.run_cli(),2)

    def test_missing_measurement_and_invalid_sample(self):
        for value in (None, float("nan"), -1, 181, True):
            self.set_metric("arm.R.wrist_angle_deg",[value])
            with self.assertRaises(ValueError):
                screen.screen_frames(self.data)
        self.data["frames"].pop()
        self.assertEqual(self.run_cli(),2)
        with self.assertRaises(ValueError):
            screen.validate_screen(self.out,self.source,diagnostic=True)

    def test_reject_edits_and_missing_capture_even_for_diagnostic(self):
        self.assertEqual(self.run_cli(),0)
        report = self.out.read_bytes()
        self.out.write_text(json.dumps(dict(json.loads(report),start=0)))
        with self.assertRaises(ValueError):
            screen.validate_screen(self.out,self.source,diagnostic=True)
        self.out.write_bytes(report)
        original = self.capture.read_bytes()
        self.capture.write_bytes(original+b" ")
        with self.assertRaises(ValueError):
            screen.validate_screen(self.out,self.source,diagnostic=True)
        self.capture.write_bytes(original)
        self.source.write_bytes(b"revised")
        with self.assertRaisesRegex(ValueError,"candidate changed"):
            screen.validate_screen(self.out,self.source)
        self.capture.unlink()
        with self.assertRaises(ValueError):
            screen.validate_screen(self.out,self.source)

    def test_stale_companion(self):
        (self.root/"report.json").write_text(json.dumps(dict(captures=dict(candidate="old"))))
        self.assertEqual(self.run_cli(),2)
        self.assertEqual(json.loads(self.out.read_bytes())["status"],"invalid")

    def test_abrupt_braking_and_signed_reversal(self):
        self.set_metric("rig.Head.turn_deg",[0,11,0,0,0])
        self.set_metric("arm.R.elbow_angle_deg",[90,96,90,90,90])
        rows = screen.screen_frames(self.data)
        self.assertEqual([(r["kind"],r["frame"],r["value"]) for r in rows],
                         [("angular acceleration",3,10800.),("angular acceleration",3,9900.)])

    def test_speed_loop_seam_and_rate(self):
        self.data["fps"] = 60/1.001
        self.set_metric("arm.L.elbow_angle_deg",[0,2,4,6,8])
        self.assertFalse(screen.screen_frames(self.data))
        self.data["loop"] = True
        rows = [r for r in screen.screen_frames(self.data) if r["kind"]=="angular speed"]
        self.assertEqual([(r["previous"],r["frame"]) for r in rows],[(5,1)])

    def test_delayed_catch(self):
        self.set_metric("arm.R.elbow_z",[2,1.97,1.95,1.96,2.02])
        self.set_metric("arm.R.wrist_z",[1,1.05,1.12,1.15,1.18])
        row, = screen.screen_frames(self.data)
        self.assertEqual((row["kind"],row["frame"]),("delayed elbow catch",5))


if __name__ == "__main__":
    unittest.main()
