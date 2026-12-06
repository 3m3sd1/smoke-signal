from base64 import b64decode, urlsafe_b64decode
from io import BytesIO
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from urllib.error import URLError
import unittest
from unittest.mock import MagicMock, patch

from PIL import Image
from PIL.PngImagePlugin import PngInfo

from desktop_client import Publisher, read_profile, save_profile
from profile_avatar import encode_avatar


class DesktopProfileTests(unittest.TestCase):
    def setUp(self):
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.workspace = Path(workspace.name)

    def test_avatar_fits_with_transparency_and_strips_source_metadata(self):
        source = self.workspace / "wide-logo.png"
        metadata = PngInfo()
        metadata.add_text("Owner", "source metadata")
        Image.new("RGBA", (180, 90), (72, 110, 160, 80)).save(source, pnginfo=metadata)

        with Image.open(BytesIO(b64decode(encode_avatar(source)))) as avatar:
            self.assertEqual(avatar.size, (96, 48))
            self.assertEqual(avatar.convert("RGBA").getpixel((0, 0))[3], 80)
            self.assertNotIn("Owner", avatar.info)

    def test_avatar_applies_exif_rotation_and_uses_first_gif_frame(self):
        jpeg = self.workspace / "rotated.jpg"
        exif = Image.Exif()
        exif[274] = 6
        Image.new("RGB", (180, 90), "red").save(jpeg, exif=exif)
        with Image.open(BytesIO(b64decode(encode_avatar(jpeg)))) as avatar:
            self.assertEqual(avatar.size, (48, 96))
            self.assertFalse(avatar.getexif())

        gif = self.workspace / "animated.gif"
        Image.new("RGB", (24, 24), "red").save(
            gif, save_all=True, append_images=[Image.new("RGB", (24, 24), "blue")],
        )
        with Image.open(BytesIO(b64decode(encode_avatar(gif)))) as avatar:
            self.assertEqual(avatar.n_frames, 1)
            self.assertEqual(avatar.convert("RGB").getpixel((0, 0)), (255, 0, 0))

    def test_avatar_fits_public_byte_limit_for_detailed_images(self):
        source = self.workspace / "detailed.png"
        Image.frombytes("RGB", (96, 96), Random(1).randbytes(96 * 96 * 3)).save(source)
        png = b64decode(encode_avatar(source))
        self.assertLessEqual(len(png), 12 * 1024)
        with Image.open(BytesIO(png)) as avatar:
            self.assertEqual(avatar.size, (96, 96))
            avatar.verify()

    def test_avatar_rejects_oversized_and_unreadable_input(self):
        source = self.workspace / "oversized.png"
        with source.open("wb") as stream:
            stream.truncate(16 * 1024 * 1024 + 1)
        with self.assertRaisesRegex(ValueError, "16 MB"):
            encode_avatar(source)
        Image.new("1", (4001, 4000)).save(source)
        with self.assertRaisesRegex(ValueError, "16 million pixels"):
            encode_avatar(source)
        source.write_bytes(b"not an image")
        with self.assertRaisesRegex(ValueError, "Could not open"):
            encode_avatar(source)

    def test_save_is_normalized_and_failed_edits_keep_prior_profile(self):
        path = self.workspace / "profile.json"
        self.assertIsNone(read_profile(path))
        save_profile(path, {"username": "  Zoë  ", "avatar": None})
        previous = {"username": "Zoë", "avatar": None}
        self.assertEqual(read_profile(path), previous)

        with self.assertRaises(ValueError):
            save_profile(path, {"username": "x" * 41, "avatar": None})
        with patch.object(Path, "replace", side_effect=OSError("replace failed")), self.assertRaises(OSError):
            save_profile(path, {"username": "", "avatar": None})
        self.assertEqual(read_profile(path), previous)
        self.assertEqual(list(self.workspace.iterdir()), [path])

    def test_publisher_retries_latest_profile_and_sends_explicit_clear(self):
        publisher = Publisher("http://example.invalid/api/update", "demo", self.workspace)
        publisher.opener = MagicMock()
        publisher.opener.open.side_effect = [MagicMock(), URLError("unreachable"), MagicMock(), MagicMock()]

        def sent_profile():
            request = publisher.opener.open.call_args.args[0]
            header = request.get_header("X-display-profile")
            return json.loads(urlsafe_b64decode(header)) if header else None

        self.assertEqual(publisher.send("quiet", 0), "Connected")
        self.assertIsNone(sent_profile())
        publisher.set_profile({"username": "Zoë", "avatar": None})
        self.assertIn("Retrying", publisher.send("quiet", 1))
        self.assertEqual(sent_profile(), {"username": "Zoë", "avatar": None})

        cleared = {"username": "", "avatar": None}
        publisher.set_profile(cleared)
        self.assertIsNone(publisher.send("quiet", 4))
        self.assertEqual(publisher.send("quiet", 5), "Connected")
        self.assertEqual(sent_profile(), cleared)
        self.assertIsNone(publisher.send("quiet", 6))
        self.assertEqual(publisher.send("working", 7), "Connected")
        self.assertEqual(sent_profile(), cleared)
