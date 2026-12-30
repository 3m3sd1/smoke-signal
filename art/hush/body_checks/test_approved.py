"""An accepted motion keeps its own speeds and nothing more."""
import copy
import unittest

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from body_checks.approved import judge

RANGE = dict(start=1, end=9, fps=30, loop=False)
ENTRY = dict(RANGE, gaps={"hips.hem.width": [4, 5]}, limits=[["angular speed", "rig.Hand.L.turn_deg", 5, 700.]])


def found(**change):
    return [dict(dict(kind="angular speed", metric="rig.Hand.L.turn_deg", frame=5, value=700.), **change)]


class Approved(unittest.TestCase):
    def test_same_motion_passes(self):
        self.assertEqual(judge(ENTRY, RANGE, found(), {"hips.hem.width": [4]}), [])

    def test_anything_new_blocks(self):
        for change in (dict(value=720.), dict(frame=6), dict(metric="rig.Hand.R.turn_deg"),
                       dict(kind="angular acceleration"), dict(kind="wrist deflection", value=46.)):
            with self.subTest(change):
                self.assertEqual(len(judge(ENTRY, RANGE, found(**change), {})), 1)

    def test_new_gap_blocks(self):
        self.assertEqual(len(judge(ENTRY, RANGE, [], {"hips.hem.width": [4, 6]})), 1)
        self.assertEqual(len(judge(ENTRY, RANGE, [], {"arm.L.wrist_angle_deg": [4]})), 1)

    def test_other_range_is_refused(self):
        other = copy.deepcopy(RANGE) | dict(end=10)
        with self.assertRaises(ValueError):
            judge(ENTRY, other, [], {})


if __name__ == "__main__":
    unittest.main()
