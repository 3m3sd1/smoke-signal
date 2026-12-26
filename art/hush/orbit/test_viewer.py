"""Synthetic viewer checks. Tk stays withdrawn. No review evidence is retained."""
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

if __package__:
    from .viewer import Image, Review, Viewer, digest, sequence, tk
else:
    from viewer import Image, Review, Viewer, digest, sequence, tk


class TestViewer(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "manifest.json"
        images = []
        for frame in [3, 4]:
            file = self.path.with_name(f"{frame}.png")
            Image.new("RGBA", (64, 64), (frame, 0, 0, 255)).save(file)
            for a in range(0, 360, 15):
                for e in (-30, 0, 30):
                    images.append(dict(frame=frame, azimuth=a, elevation=e, path=file.name,
                                       sha256=digest(file.read_bytes())))
        self.path.write_text(json.dumps(dict(schema=1, route="fixture", version="1", loop=True,
                                             start=3, end=4, fps=20, diagnostic=True, images=images)))
        self.review = Review(self.path, "fixture")

    def window(self):
        root = tk.Tk()
        root.withdraw()
        self.addCleanup(root.destroy)
        return Viewer(root, self.review)

    def test_explicit_inspection_and_recovery(self):
        app = self.window()
        self.assertEqual(len(app.angles), 72)
        self.assertEqual(app.key, (0, -30, 3))
        app.choices["whole"].set("pass")
        app.save_frame.invoke()
        self.assertFalse(self.review.records["images"])
        app.inspect(SimpleNamespace(x=10, y=20, delta=120))
        app.choices["detail"].set("fail")
        with patch(f"{Viewer.__module__}.messagebox.showwarning") as warn:
            app.save_frame.invoke()
            warn.assert_called_once()
        app.note.insert(0, "fixture finding")
        app.save_frame.invoke()
        self.assertEqual(app.key, (0, -30, 4))
        self.assertFalse(app.inspected)
        self.assertFalse(app.choices["whole"].get())
        resumed = Review(self.path, "fixture")
        row = resumed.records["images"][(0, -30, 3)]
        self.assertEqual(row["detail"], "fail")
        with self.assertRaises(ValueError):
            resumed.save("images", dict(row, detail="pass"))
        with self.assertRaises(ValueError):
            Review(self.path, "someone else")
        self.path.write_bytes(self.path.read_bytes() + b" ")
        with self.assertRaises(ValueError):
            Review(self.path, "fixture")

    def test_next_open_prioritizes_missing_then_retries_gaps(self):
        app = self.window()
        images, motion = self.review.records["images"], self.review.records["motion"]
        for key in app.keys:
            images[key] = dict(whole="pass", detail="pass")
        images[app.keys[2]]["detail"] = "unverified"
        for angle in app.angles[:-1]:
            motion[angle] = dict(verdict="pass")
        motion[app.angles[3]]["verdict"] = "unverified"
        app.resume()
        self.assertEqual(app.key[:2], app.angles[-1])
        motion[app.angles[-1]] = dict(verdict="pass")
        app.resume()
        self.assertEqual(app.key, app.keys[2])
        images[app.keys[2]]["detail"] = "fail"
        app.resume()
        self.assertEqual(app.key[:2], app.angles[3])

    def test_hash_and_complete_range(self):
        self.path.with_name("3.png").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.review.read((0, -30, 3))
        self.assertEqual(sequence(self.review, (0, -30)), [3, 4, 3])
        self.review.manifest["loop"] = False
        self.assertEqual(sequence(self.review, (0, -30)), [3, 4])
        self.review.frames[(0, -30)].pop()
        with self.assertRaises(ValueError):
            sequence(self.review, (0, -30))

    def test_playback_cancel_late_and_complete(self):
        app = self.window()
        app.play()
        app.stop()
        self.assertFalse(app.continuous)
        with patch.object(app.root, "focus_displayof", return_value=app.root), patch(
                f"{Viewer.__module__}.time.perf_counter", side_effect=[0, .1]):
            app.play()
            while app.playing:
                app.root.update()
        self.assertFalse(app.continuous)
        with patch.object(app.root, "focus_displayof", return_value=app.root), patch(
                f"{Viewer.__module__}.time.perf_counter", side_effect=[0, 0, 0, .05, .05, .1, .1, .15]), patch.object(
                app.whole, "itemconfig", wraps=app.whole.itemconfig) as display:
            app.play()
            while app.playing:
                app.root.update()
        self.assertEqual(display.call_count, 3)
        self.assertTrue(app.continuous)
        self.assertFalse(self.review.records["motion"])
        app.choices["verdict"].set("pass")
        app.save_motion.invoke()
        self.review.snapshot()
        saved = json.loads(self.review.destination.read_bytes())
        self.assertEqual(len(saved["motion"]), 1)
        self.assertTrue(saved["motion"][0]["continuous"])


if __name__ == "__main__":
    unittest.main()
