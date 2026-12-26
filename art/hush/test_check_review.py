"""Run with python -B -m unittest discover -s art/hush -p test_check_review.py."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import check_review
from body_checks import gate, report, speed
from orbit.test_gate import make_orbit


class ReviewTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.proof = self.root / "01.mp4"
        self.proof.write_bytes(b"synthetic proof fixture")
        digest = hashlib.sha256(self.proof.read_bytes()).hexdigest()
        self.record = check_review.example()
        self.record.update(version="v3", intent="greet", confirmed_criteria=["wave"],
                           proposed_criteria=["blink"])
        self.route = r = self.record["routes"][0]
        r.update(name="entry", proof=self.proof.name, sha256=digest)
        names = sorted(gate.PROFILE)
        data = dict(start=1, end=12, fps=30, mode="matched", blender="fixture",
                    names=names, loop=False, rules=gate.PROFILE,
                    frames=[[0.]*len(names) for _ in range(12)])
        pair = []
        for name in ("reference","candidate"):
            source = self.root/(name+".blend")
            source.write_text(name,encoding="utf8")
            capture = dict(data,source=source.name,sha256=gate.digest(source))
            (self.root/(name+".json")).write_text(json.dumps(capture),encoding="utf8")
            pair.append(capture)
        self.pair = pair
        self.publish()
        r["body"].update(version="v3",proof_sha256=digest,candidate_sha256=pair[1]["sha256"],
                         baseline_reason="matched fixture",loop=False)
        for i, event in enumerate([*r["reads"], r["informed"], r["approval"]]):
            event.update(at=f"2026-01-01T00:00:0{i}Z", sha256=digest, version="v3")
        for name, read in zip(["A", "B"], r["reads"]):
            read.update(reviewer=name, independent=True, blind=True, unprompted=True,
                        continuous=True, actual_size=True, normal_speed=True,
                        observation="waving hello", verdict="correct")
        r["informed"].update(reviewer="C", independent=True, all_frames=True,
                             whole_character=True, frames="1-12", views="front and side",
                             joins_and_seams="clean entry and exit", awkward_shapes="none",
                             verdict="pass")
        r["informed"]["temporal"].update(
            continuous_normal_speed=True, slow_playback=True, ordered_frames=True,
            joint_paths="Elbow leads wrist into wave", delayed_catches="No late elbow lift",
            reversals="Wrist reverses at apex", twist="Steady forearm roll",
            braking="Wrist eases into hold", verdict="pass")
        r["traits"][0].update(name="wave", reference="v0.mp4 1-12", phase="peak",
                              view="front", evidence="hand above head f6", verdict="pass")
        r["approval"].update(human="owner", evidence="message 42", decision="approved")
        # Exercise real coverage on the CLI and integration tests. Isolate the
        # unrelated checks from rendering thousands of redundant PNG fixtures.
        if self._testMethodName in {"test_cli_and_changed_proof","test_orbit_both_stages"}:
            for key,data in zip(("reference","candidate"),self.pair):
                data["end"]=1
                data["frames"]=data["frames"][:1]
                (self.root/(key+".json")).write_text(json.dumps(data),encoding="utf8")
            self.publish()
            r["informed"]["frames"]="1"
            r["orbit"]=make_orbit(self.root,route=r["name"],version="v3",proof=digest,
                                  candidate=self.pair[1]["sha256"],start=1,end=1,
                                  loop=False,fps=30,reviewer="C")
        else:
            mock=patch.object(check_review,"validate_orbit")
            mock.start()
            self.addCleanup(mock.stop)

    def test_orbit_both_stages(self):
        r=self.route
        for stage in ("review","approval"):
            self.check(stage)
            for obj,key,value in [(r,"orbit",None),(r,"name","other"),
                                  (r["informed"],"reviewer","D"),
                                  (r["orbit"],"reviews_sha256","0"*64)]:
                old=obj[key]
                obj[key]=value
                try:
                    with self.assertRaises(ValueError):
                        self.check(stage)
                finally:
                    obj[key]=old
        # A complete-looking orbit for a shorter range cannot clear the route.
        for key,data in zip(("reference","candidate"),self.pair):
            data["end"]=2
            data["frames"]*=2
            (self.root/(key+".json")).write_text(json.dumps(data),encoding="utf8")
        self.publish()
        with self.assertRaises(ValueError):
            self.check("review")

    def check(self, stage="approval"):
        check_review.validate(self.record, self.root, stage)

    def publish(self):
        report.publish(self.root,*self.pair,False,gate.revision(),
                       dict(version="v3",proof_sha256=self.route["sha256"]))
        self.route["body"].update(report="report.json",sha256=gate.digest(self.root/"report.json"))

    def test_body_required_for_both_stages(self):
        body = self.route.pop("body")
        for stage in ("review","approval"):
            with self.assertRaisesRegex(ValueError,"missing whole-body"):
                self.check(stage)
        self.route["body"] = body
        (self.root/"candidate.blend").write_bytes(b"new edit")
        with self.assertRaisesRegex(ValueError,"candidate blend changed"):
            self.check()

    def test_unresolved_body_change(self):
        cur=deepcopy(self.pair[1])
        cur["frames"][3][cur["names"].index("arm.L.cuff_depth")]=.7
        self.pair[1]=cur
        (self.root/"candidate.json").write_text(json.dumps(cur),encoding="utf8")
        self.publish()
        with self.assertRaisesRegex(ValueError,"unresolved body"):
            self.check()
        findings=json.loads((self.root/"report.json").read_text())["findings"]
        self.assertEqual(findings[0]["peak"],4)
        for i in range(1,len(findings)+1):
            self.route["body"]["resolutions"][str(i)]=dict(decision="intended",evidence="fixture pose comparison")
        self.check()

    def contact_findings(self, metric, value, reference=0):
        self.pair = [deepcopy(data) for data in self.pair]
        for stem, data, sample in zip(("reference", "candidate"), self.pair, (reference, value)):
            data["frames"] = [[0.] * len(data["names"]) for _ in data["frames"]]
            for frame in data["frames"]:
                frame[data["names"].index(metric)] = sample
            (self.root / (stem + ".json")).write_text(json.dumps(data), encoding="utf8")
        self.publish()
        rows = json.loads((self.root / "report.json").read_text())["findings"]
        self.assertTrue(rows)
        return rows

    garment = dict(classification="concealed-garment", decision="intended",
                   evidence="fixture at f1-12", intent="tucked seam",
                   concealment="covered in delivered and all orbit views")
    investigated = dict(classification="structural-risk", decision="verified-safe",
                        evidence="fixture at f1-12", investigation="verified stable spacing")

    def test_shared_garment_contact_both_stages(self):
        rows = self.contact_findings("upper.collar.intersects.tunic", 1, 1)
        self.assertEqual([row["kind"] for row in rows], ["shared risk"])
        resolutions = self.route["body"]["resolutions"]
        for stage in ("review", "approval"):
            resolutions["1"] = self.garment
            self.check(stage)
            for invalid in [dict(decision="intended", evidence="generic"),
                            dict(self.investigated, bounds_only="excuse"),
                            dict(self.garment, decision="verified-safe"),
                            dict(self.garment, intent=" "), dict(self.garment, concealment=None),
                            *(dict(self.garment, classification=c) for c in
                              ("unknown", "visible-clipping", "unnatural-deformation"))]:
                resolutions["1"] = invalid
                with self.subTest(stage=stage, invalid=invalid), self.assertRaises(ValueError):
                    self.check(stage)

    def test_bounds_require_evidence_to_rule_out_actual_overlap(self):
        self.contact_findings("arm.L.cuff_glove_axial_overlap", .7)
        resolutions = self.route["body"]["resolutions"]
        resolutions["1"] = self.garment
        self.check()
        resolutions["1"] = self.investigated
        with self.assertRaisesRegex(ValueError, "bounds_only"):
            self.check()
        resolutions["1"] = dict(self.investigated, bounds_only="mesh sections disjoint")
        self.check()

    def test_separation_and_props_require_investigation(self):
        for metric, value, baseline in [("upper.guard.intersects.hood", 1, 1),
                                        ("boot.L.sole.ground_z", -.2, -.2),
                                        ("leg.R.cuff_overlap", -.2, -.2),
                                        ("upper.collar.intersects.tunic", 0, 1)]:
            with self.subTest(metric=metric):
                self.contact_findings(metric, value, baseline)
                resolutions = self.route["body"]["resolutions"]
                resolutions["1"] = self.investigated
                self.check()
                for invalid in (self.garment, dict(self.investigated, investigation=" "),
                                dict(self.investigated, decision="intended")):
                    resolutions["1"] = invalid
                    with self.assertRaises(ValueError):
                        self.check("review")

    def test_contact_at_previous_seam_endpoint(self):
        row = dict(metric="upper.collar.intersects.tunic", ranges="1", kind="seam")
        capture = dict(start=1, frames=[[0], [1]], names=[row["metric"]])
        self.assertTrue(check_review.garment_overlap(row, capture))

    def test_temporal_review_mandatory(self):
        motion = self.route["informed"]["temporal"]
        for key in list(motion):
            value = motion.pop(key)
            for stage in ("review","approval"):
                with self.subTest(field=key,stage=stage), self.assertRaises(ValueError):
                    self.check(stage)
            motion[key] = value

    def test_soft_catch_and_coordinated_lift(self):
        # Rounded Soft left elbow and wrist heights, frames 159-167 at 30 fps.
        heights = [(2.009,1.846),(1.999,1.868),(1.994,1.914),(1.990,1.968),
                   (1.976,2.026),(1.953,2.084),(1.955,2.141),(1.994,2.193),(2.046,2.239)]
        data = dict(start=159, fps=30, names=["arm.L.elbow_z","arm.L.wrist_z"], frames=heights)
        catch, = report.delayed_catches(data,False)
        self.assertEqual((catch["turn"],catch["peak"]),(164,166))
        self.assertAlmostEqual(catch["elbow_drop"],.056)
        self.assertAlmostEqual(catch["wrist_lift"],.238)
        data["frames"] = [(2.009+i*.005,w) for i,(_,w) in enumerate(heights)]
        self.assertFalse(list(report.delayed_catches(data,False)))

    def test_delayed_catch_bilateral_and_seam(self):
        a,b = self.pair
        for side in "LR":
            e,w = (b["names"].index(f"arm.{side}.{part}_z") for part in ("elbow","wrist"))
            for idx,elbow,wrist in [(10,0,0),(11,-.02,.05),(0,-.05,.1),(1,.01,.12)]:
                b["frames"][idx][e] = elbow
                b["frames"][idx][w] = wrist
        self.assertFalse(list(report.delayed_catches(b,False)))
        a["loop"] = b["loop"] = True
        rows = report.compare(a,b,True)
        self.assertEqual([r["metric"] for r in rows],["arm.L.elbow_z","arm.R.elbow_z"])
        self.assertTrue(all(r["turn"]==1 and r["peak"]==2 for r in rows))
        for idx in (1,2,3):
            b["frames"][idx][e] = -.04
        self.assertEqual(len(list(report.delayed_catches(b,True))),1)

    def test_rotation_sign_and_normalization(self):
        self.assertAlmostEqual(speed.turn_degrees((1,0,0,0), (-2,0,0,0)), 0)
        self.assertAlmostEqual(speed.turn_degrees((1,0,0,0), (-1,1,0,0)), 90)

    def test_shared_elbow_snap_blocks_review(self):
        for stem, data in zip(("reference","candidate"), self.pair):
            for side in "LR":
                col = data["names"].index(f"arm.{side}.elbow_angle_deg")
                for row, bend in zip(data["frames"], [18.9, .3] + [22.8]*10):
                    row[col] = 180 - bend
            (self.root/(stem+".json")).write_text(json.dumps(data),encoding="utf8")
        self.publish()
        findings=json.loads((self.root/"report.json").read_text())["findings"]
        self.assertEqual([row["metric"] for row in findings],["arm.L.elbow_angle_deg","arm.R.elbow_angle_deg"])
        for row in findings:
            self.assertEqual(row["kind"], "angular speed (deg/s)")
            self.assertEqual(row["peak"], 3)
            self.assertAlmostEqual(row["pairs"][0]["candidate"], 558)
            self.assertAlmostEqual(row["pairs"][1]["candidate"], 675)
        for stage in ("review", "approval"):
            with self.assertRaisesRegex(ValueError,"unresolved body"):
                self.check(stage)

    def test_angular_speed_seam_and_fps(self):
        a,b = self.pair
        for data in (a,b):
            data["loop"] = True
            data["frames"][0][data["names"].index("rig.Neck.turn_deg")] = 15
        self.assertEqual(report.compare(a,b,True), [])
        a["fps"] = b["fps"] = 60/1.001
        row, = report.compare(a,b,True)
        pair, = row["pairs"]
        self.assertEqual((pair["start"],pair["end"]), (12,1))
        self.assertAlmostEqual(pair["candidate"], 900/1.001)

    def test_missing_sample_and_seam(self):
        cur=deepcopy(self.pair[1])
        cur["frames"][0][0]=.8
        cur["frames"][4][1]=None
        with self.assertRaisesRegex(ValueError,"loop capture"):
            report.compare(self.pair[0],cur,True)
        cur["loop"]=self.pair[0]["loop"]=True
        result=report.compare(self.pair[0],cur,True)
        self.assertIn(("seam",1),[(f["kind"],f["peak"]) for f in result])
        self.assertIn(("unverified",5),[(f["kind"],f["peak"]) for f in result])
        cur["frames"].pop()
        with self.assertRaisesRegex(ValueError,"Incomplete"):
            report.compare(self.pair[0],cur,True)

    def test_partial_profile(self):
        for stem,data in zip(("reference","candidate"),deepcopy(self.pair)):
            data["rules"].pop(data["names"].pop())
            for row in data["frames"]:
                row.pop()
            (self.root/(stem+".json")).write_text(json.dumps(data))
        self.publish()
        with self.assertRaisesRegex(ValueError,"metric profile"):
            self.check()

    def test_binding_and_recomputation(self):
        path=self.root/"report.json"
        result=json.loads(path.read_text())
        for key,value,error in [("binding",None,"diagnostic"),("findings",[{}],"inconsistent")]:
            path.write_text(json.dumps(dict(result,**{key:value})))
            self.route["body"]["sha256"]=gate.digest(path)
            with self.assertRaisesRegex(ValueError,error):
                self.check()

    def test_reversal_and_shared_risk(self):
        a,b=deepcopy(self.pair[0]),deepcopy(self.pair[1])
        for sample,sign in [(a,1),(b,-1)]:
            sample["frames"][2][0]=sign*.2
            sample["frames"][2][sample["names"].index("upper.cuff.R.intersects.strap.rear")]=1
        kinds={row["kind"] for row in report.compare(a,b,False)}
        self.assertTrue({"shared risk","reversal"}<=kinds)

    def test_cli_and_changed_proof(self):
        path = self.root / "record.json"
        path.write_text(json.dumps(self.record), encoding="utf-8")

        def run(*args):
            return subprocess.run([sys.executable, "-B", check_review.__file__, *args],
                                  capture_output=True, text=True)

        template = json.loads(run("--example").stdout)
        with self.assertRaises(ValueError):
            check_review.validate(template, self.root)
        self.assertEqual(run(path).returncode, 0)
        self.proof.write_bytes(b"revised proof")
        result = run(path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("SHA256 mismatch", result.stderr)

    def test_review_allows_only_pending_or_valid_approval(self):
        self.route["approval"] = {"decision": "pending"}
        self.check("review")
        with self.assertRaises(ValueError):
            self.check()
        self.route["approval"]["decision"] = "rejected"
        for stage in ("review", "approval"):
            with self.assertRaises(ValueError):
                self.check(stage)

    def test_no_failed_route_or_read_can_be_outvoted(self):
        other = deepcopy(self.route)
        other["name"] = "return"
        self.record["routes"].append(other)
        with self.assertRaisesRegex(ValueError, "fresh blind viewers"):
            self.check()
        for i, read in enumerate(other["reads"]):
            read["reviewer"] = f"fresh-{i}"
        self.check()
        other["informed"]["reviewer"]="A"
        with self.assertRaisesRegex(ValueError,"across routes"):
            self.check()
        other["informed"]["reviewer"]="C"
        other["reads"].append(dict(other["reads"][0], reviewer="D", verdict="ambiguous"))
        with self.assertRaisesRegex(ValueError, "route 2"):
            self.check("review")

    def test_missing_or_stale_evidence(self):
        r = self.route
        read = r["reads"][0]
        informed = r["informed"]
        approval = r["approval"]
        trait = r["traits"][0]
        for item, key, bad in [
            (self.record, "intent", ""), (self.record, "proposed_criteria", ["Wave"]),
            (r, "reads", [read]), (read, "reviewer", " b "), (read, "at", informed["at"]),
            (read, "sha256", "old"), (informed, "version", "old"),
            (informed, "awkward_shapes", ""), (informed, "all_frames", False),
            (informed, "whole_character", False), (trait, "verdict", "unverified"),
            (trait, "verdict", "fail"), (approval, "evidence", ""),
            (approval, "version", "v2"), (approval, "sha256", "old"),
            (approval, "at", informed["at"]),
            *((trait, k, "") for k in ("reference", "phase", "view", "evidence")),
            *((read, k, False) for k in ("independent", "blind", "unprompted",
                                         "normal_speed", "continuous", "actual_size")),
        ]:
            with self.subTest(key=key, bad=bad):
                old = item[key]
                item[key] = bad
                try:
                    with self.assertRaises(ValueError):
                        self.check()
                finally:
                    item[key] = old

    def test_repeat_failure_requires_diagnosis_before_review(self):
        self.route["prior_failures"] = [dict(version="v1", issue="wave"),
                                        dict(version="v2", issue="Wave")]
        retry = self.route["retry"]
        with self.assertRaisesRegex(ValueError, "changed_hypothesis"):
            self.check("review")
        retry["changed_hypothesis"] = "fixture hypothesis"
        with self.assertRaisesRegex(ValueError, "root_cause or assisted_evidence"):
            self.check("review")
        for key in ("root_cause", "assisted_evidence"):
            retry[key] = "fixture evidence"
            self.check()
            retry[key] = ""


if __name__ == "__main__":
    unittest.main()
