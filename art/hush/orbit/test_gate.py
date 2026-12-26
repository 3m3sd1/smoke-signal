"""Synthetic evidence only. Run python -B art/hush/orbit/test_gate.py."""

from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import tempfile
import unittest

from PIL import Image

if __package__:
    from .gate import validate_orbit
else:
    from gate import validate_orbit


def save(path, obj):
    data = json.dumps(obj).encode()
    path.write_bytes(data)
    return sha256(data).hexdigest()


def make_orbit(directory, *, route, version, proof, candidate, start, end, fps, loop, reviewer):
    folder = Path(tempfile.mkdtemp(dir=directory))
    manifest = dict(schema=1, route=route, version=version, candidate_sha256=candidate,
                    proof_sha256=proof, start=start, end=end, fps=fps, loop=loop,
                    diagnostic=False, images=[])
    reviews = dict(schema=1, reviewer=reviewer, images=[], motion=[])
    # Shared synthetic stills simulate a hold. Every sample has a separate file.
    for frame in range(start, end + 1):
        (folder / f"f{frame:05d}").mkdir()
    for el in (-30, 0, 30):
        for az in range(0, 360, 15):
            sample = Image.new("1", (1024, 1024))
            sample.putpixel((az, el + 30), 1)
            stream = BytesIO()
            sample.save(stream, format="PNG")
            data = stream.getvalue()
            digest = sha256(data).hexdigest()
            reviews["motion"].append(dict(elevation=el, azimuth=az, continuous=True,
                                          verdict="pass", note="fixture"))
            for frame in range(start, end + 1):
                name = f"f{frame:05d}/a{az:03d}_e{el:+03d}.png"
                (folder / name).write_bytes(data)
                cell = dict(frame=frame, elevation=el, azimuth=az, sha256=digest)
                manifest["images"].append(dict(cell, path=name))
                reviews["images"].append(dict(cell, whole="pass", detail="pass", note=""))
    reviews["manifest_sha256"] = save(folder / "manifest.json", manifest)
    return dict(manifest=str(folder.relative_to(directory) / "manifest.json"),
                manifest_sha256=reviews["manifest_sha256"],
                reviews=str(folder.relative_to(directory) / "reviews.json"),
                reviews_sha256=save(folder / "reviews.json", reviews))


class OrbitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        cls.args = dict(route="enter", version="v1", proof="a"*64, candidate="b"*64,
                        start=7, end=8, fps=29.97, loop=True, reviewer="C")
        cls.record = make_orbit(cls.root, **cls.args)
        cls.manifest_path = cls.root / cls.record["manifest"]
        cls.reviews_path = cls.root / cls.record["reviews"]
        cls.original = (json.loads(cls.manifest_path.read_bytes()), json.loads(cls.reviews_path.read_bytes()))

    def setUp(self):
        self.manifest, self.reviews = deepcopy(self.original)

    def check(self, **overrides):
        digest = save(self.manifest_path, self.manifest)
        self.reviews["manifest_sha256"] = digest
        record = dict(self.record, manifest_sha256=digest, reviews_sha256=save(self.reviews_path, self.reviews))
        validate_orbit(record | overrides, self.root, **self.args)

    def test_complete(self):
        self.check()

    def test_binding(self):
        for field in ("route", "version", "candidate_sha256", "proof_sha256", "start", "end",
                      "loop", "fps", "diagnostic"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.manifest = dict(self.original[0], **{field: None})
                self.check()
        self.manifest = self.original[0]
        self.reviews["reviewer"] = "another"
        with self.assertRaisesRegex(ValueError, "reviewer"):
            self.check()

    def test_document_hashes(self):
        for field in ("reviews_sha256", "manifest_sha256"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "changed"):
                self.check(**{field: "0"*64})
        stale = dict(self.reviews, manifest_sha256="0"*64)
        record = dict(self.record, reviews_sha256=save(self.reviews_path, stale))
        with self.assertRaisesRegex(ValueError, "stale reviews"):
            validate_orbit(record, self.root, **self.args)

    def test_conflicting_duplicate_verdict_in_json(self):
        digest = save(self.manifest_path, self.manifest)
        self.reviews["manifest_sha256"] = digest
        data = json.dumps(self.reviews).replace('"whole": "pass"', '"whole": "fail", "whole": "pass"', 1)
        self.reviews_path.write_bytes(data.encode())
        record = dict(self.record, reviews_sha256=sha256(data.encode()).hexdigest())
        with self.assertRaisesRegex(ValueError, "duplicate JSON field"):
            validate_orbit(record, self.root, **self.args)

    def test_missing_duplicate_and_invalid_coordinates(self):
        for rows in (self.manifest["images"], self.reviews["images"], self.reviews["motion"]):
            last = rows.pop()
            with self.assertRaisesRegex(ValueError, "entries"):
                self.check()
            rows.append(rows[0])
            with self.assertRaisesRegex(ValueError, "duplicate"):
                self.check()
            for field, bad in (("azimuth", 360), ("elevation", False), ("frame", 9)):
                if field in last:
                    rows[-1] = dict(last, **{field: bad})
                    with self.assertRaisesRegex(ValueError, "invalid"):
                        self.check()
            rows[-1] = last

    def test_verdicts(self):
        for group, field in (("motion", "continuous"), ("motion", "verdict"),
                             ("images", "whole"), ("images", "detail"), ("images", "sha256")):
            rows = self.reviews[group]
            last = rows[-1]
            for verdict in ("fail", "unverified", 1, None):
                rows[-1] = dict(last, **{field: verdict})
                with self.subTest(field=field, verdict=verdict), self.assertRaises(ValueError):
                    self.check()
            rows[-1] = last

    def test_mislabeled_or_copied_angle(self):
        first = self.manifest["images"][0]
        other = self.manifest["images"][2]
        first["path"], other["path"] = other["path"], first["path"]
        with self.assertRaisesRegex(ValueError, "image path"):
            self.check()
        first["path"], other["path"] = other["path"], first["path"]
        first["sha256"] = self.reviews["images"][0]["sha256"] = other["sha256"]
        with self.assertRaisesRegex(ValueError, "identical image"):
            self.check()

    def test_image_evidence(self):
        first = self.manifest["images"][0]
        path = self.manifest_path.parent / first["path"]
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.unlink()
        with self.assertRaisesRegex(ValueError, "missing evidence"):
            self.check()
        path.write_bytes(b"broken")
        with self.assertRaisesRegex(ValueError, "image changed"):
            self.check()
        for size in (None, (1023, 1024), (1024, 1023)):
            if size:
                Image.new("1", size).save(path)
            first["sha256"] = self.reviews["images"][0]["sha256"] = sha256(path.read_bytes()).hexdigest()
            with self.assertRaisesRegex(ValueError, "PNG"):
                self.check()


if __name__ == "__main__":
    unittest.main()
