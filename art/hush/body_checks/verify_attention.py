"""Regression fixture from the saved scenes, independent of an open Blender session."""
import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from body_checks import gate, report


class Attention(unittest.TestCase):
    def test_known_take(self):
        folder=HERE/"results"/"attention"
        def read(name):
            return json.loads((folder/(name+".json")).read_text(encoding="utf8"))
        result=read("report")
        # Pin the historical report, including original checker and capture hashes.
        # This is an offline regression fixture, never current approval evidence.
        self.assertEqual(gate.digest(folder/"report.json"),
                         "b7d64f71d37423ac1c045504dd8e24e532e021b7c1c753eaea90858270aa5e00")
        ref,cur=read("reference"),read("candidate")
        for label,data in zip(("reference","candidate"),(ref,cur)):
            self.assertEqual(gate.digest(folder/data["source"]),data["sha256"])
            self.assertEqual(gate.digest(folder/(label+".json")),result["captures"][label])
            self.assertEqual((data["start"],data["end"],len(data["names"])),(1,298,538))
            # This historical fixture predates the elbow/wrist path probes.
            profile = {k:v for k,v in gate.PROFILE.items() if not k.endswith((".elbow_z",".wrist_z"))}
            self.assertEqual(data["rules"],profile)
            self.assertEqual(data["names"],sorted(profile))
        findings=report.compare(ref,cur,True)
        angular, = [r for r in findings if r["kind"]=="angular speed (deg/s)"]
        self.assertEqual((angular["metric"],angular["peak"]),("rig.Elbow.L.turn_deg",167))
        self.assertAlmostEqual(angular["candidate"],461.873347,places=5)
        self.assertEqual([r for r in findings if r is not angular],result["findings"])
        self.assertFalse(any(row["kind"]=="unverified" for row in findings))
        flagged={(row["metric"],row["kind"]) for row in findings}
        width="arm.L.sleeve_80_width"
        self.assertIn((width,"change"),flagged)
        self.assertIn(("rig.Hand.L.length_ratio","step"),flagged)
        self.assertIn(("upper.collar.intersects.tunic","new risk"),flagged)
        self.assertIn(("upper.grip.intersects.hood","shared risk"),flagged)
        def value(data,key,frame):
            return data["frames"][frame-1][data["names"].index(key)]
        for frame in range(164,167):
            self.assertLess(value(cur,width,frame),.81*value(ref,width,frame))
        for frame in range(163,168):
            self.assertAlmostEqual(value(cur,"rig.Elbow.L.length_ratio",frame),1,places=4)
        self.assertAlmostEqual(value(cur,"rig.Hand.L.length_ratio",176),.895,places=3)
        self.assertAlmostEqual(value(cur,"rig.Hand.L.length_ratio",177),1,places=3)


if __name__=="__main__":
    unittest.main()
