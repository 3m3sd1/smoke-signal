from contextlib import closing
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
import os
from pathlib import Path
from secrets import token_urlsafe
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

from pi_server import handler_for


class HushFileTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        self.display = root / "display.html"
        self.display.write_text("<title>Test</title>", encoding="utf-8")
        (root / "hush.token").write_text("secret", encoding="utf-8")
        self.clips = root / "hush"
        (self.clips / "packs").mkdir(parents=True)
        (self.clips / "stills").mkdir()
        self.pack = bytes(range(256)) * 1024
        (self.clips / "packs" / "quiet-working-060.pack").write_bytes(self.pack)
        (self.clips / "stills" / "day.webp").write_bytes(b"picture")
        (self.clips / "hush.js").write_text("'use strict';", encoding="utf-8")
        (self.clips / "clips.json").write_text("{}", encoding="utf-8")
        (self.clips / "notes.md").write_text("private", encoding="utf-8")
        self.server = self.serve()

    def serve(self, **options):
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler_for(token_urlsafe(32), self.display, **options))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        Thread(target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()
        return server

    def get(self, path, headers=None, server=None):
        with closing(HTTPConnection(*(server or self.server).server_address, timeout=5)) as connection:
            connection.request("GET", path, headers=headers or {})
            response = connection.getresponse()
            return response.status, response.headers, response.read()

    def test_sends_clips_pictures_and_player_whole(self):
        for path, kind, content in (
            ("/hush/packs/quiet-working-060.pack", "application/octet-stream", self.pack),
            ("/hush/stills/day.webp", "image/webp", b"picture"),
            ("/hush/hush.js", "text/javascript; charset=utf-8", b"'use strict';"),
            ("/hush/clips.json", "application/json", b"{}"),
        ):
            with self.subTest(path=path):
                status, headers, body = self.get(path)
                self.assertEqual((status, headers["Content-Type"], body), (200, kind, content))

    def test_kept_clip_is_not_sent_again_until_it_changes(self):
        path = "/hush/packs/quiet-working-060.pack"
        clip = self.clips / "packs" / "quiet-working-060.pack"
        os.utime(clip, (1_700_000_000, 1_700_000_000))
        kept = self.get(path)[1]
        questions = ({"If-None-Match": kept["ETag"]}, {"If-Modified-Since": kept["Last-Modified"]})
        for question in questions:
            with self.subTest(question=question):
                status, _, body = self.get(path, question)
                self.assertEqual((status, body), (304, b""))
        clip.write_bytes(b"new clip")
        for question in questions:
            with self.subTest(question=question):
                status, _, body = self.get(path, question)
                self.assertEqual((status, body), (200, b"new clip"))

    def test_nothing_outside_the_clips_can_be_read(self):
        for path in (
            "/hush/", "/hush/packs", "/hush/packs/", "/hush/missing.js", "/hush/notes.md", "/hush/../hush.token",
            "/hush/..%2fhush.token", "/hush/packs/../../hush.token", "/hush/packs/..\\..\\hush.token", "/hush//hush.js",
            "/hush/C:/hush.js", "/hush/other/hush.js", "/hush.token", "/pi_server.py",
        ):
            with self.subTest(path=path):
                status, _, body = self.get(path)
                self.assertEqual(status, 404)
                self.assertNotIn(b"secret", body)

    def test_link_that_leaves_the_folder_is_refused(self):
        outside = self.display.with_name("outside.json")
        outside.write_text("secret", encoding="utf-8")
        try:
            (self.clips / "linked.json").symlink_to(outside)
        except OSError:
            self.skipTest("This account may not create links")
        self.assertEqual(self.get("/hush/linked.json")[0], 404)

    def test_display_still_works_without_a_clips_folder(self):
        server = self.serve(hush_path=self.display.with_name("absent"))
        self.assertEqual(self.get("/", server=server)[0], 200)
        self.assertEqual(self.get("/api/state", server=server)[0], 200)
        self.assertEqual(self.get("/hush/hush.js", server=server)[0], 404)


if __name__ == "__main__":
    unittest.main()
