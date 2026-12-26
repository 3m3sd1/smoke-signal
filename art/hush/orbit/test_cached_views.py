import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import cached_views as views
else:
    import cached_views as views


class CachedViewsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.output = self.root / "index.html"
        self.args = ["cached_views.py", str(self.root / "one"), "--candidate",
                     str(self.root / "one.blend"), "--frames", "1", "--azimuths", "0",
                     "--elevations", "0", "--out", str(self.output)]
        self.before = self.fixture("one")

    def fixture(self, name, scale=10):
        folder = self.root / name
        source = self.root / (name + ".blend")
        source.write_text(name)
        job = dict(candidate_sha256=views.digest(source), frames=[])
        camera = dict(job, center=[0,0,0], ortho_scale=scale, fps=30,
                      render_subdivision_limit=0, simplify=True, blender="4.3.2", worker_sha256="test")
        frame = folder / "f00001"
        frame.mkdir(parents=True)
        for file, obj in [("camera",camera),("job",job)]:
            (folder / (file+".json")).write_text(json.dumps(obj))
        image = frame / "a000_e+00.png"
        image.write_bytes(b"sample")
        (frame / "hashes.json").write_text(json.dumps({image.name:views.digest(image)}))
        return image

    def compare(self):
        with patch("sys.argv", self.args+["--after",str(self.root/"two"),"--revised",
                                          str(self.root/"two.blend")]):
            views.main()

    def test_matched_partial_captures(self):
        self.fixture("two")
        self.compare()
        self.assertEqual(self.output.read_text(encoding="utf8").count("<img "),2)

    def test_mismatched_camera(self):
        self.fixture("two",scale=15)
        with patch("sys.stderr"), self.assertRaises(SystemExit):
            self.compare()
        self.assertFalse(self.output.exists())

    def test_stale_candidate_and_changed_view(self):
        self.fixture("two")
        self.before.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError,"changed view"):
            self.compare()
        (self.root/"one.blend").write_text("revised")
        with self.assertRaisesRegex(ValueError,"does not belong"):
            self.compare()
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
