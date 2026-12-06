from base64 import b64encode, urlsafe_b64encode
from contextlib import closing
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
import json
from secrets import token_urlsafe
from struct import pack
from threading import Thread
import unittest
from zlib import compress, crc32

from pi_server import DISPLAY, handler_for


def png_avatar(width=1, height=1, padding=0):
    def chunk(kind, data):
        return pack(">I", len(data)) + kind + data + pack(">I", crc32(kind + data))

    return b64encode(b"".join((
        b"\x89PNG\r\n\x1a\n",
        chunk(b"IHDR", pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)),
        chunk(b"IDAT", compress((b"\x00" + b"\xff\x00\x00\xff" * width) * height)),
        chunk(b"tEXt", b"Comment\x00" + b"a" * padding) if padding else b"",
        chunk(b"IEND", b""),
    ))).decode("ascii")


def encode_profile(username="", avatar=None, **extra):
    content = json.dumps({"username": username, "avatar": avatar, **extra}, ensure_ascii=False)
    return urlsafe_b64encode(content.encode("utf-8")).decode("ascii")


class ReceiverProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.token = token_urlsafe(32)
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler_for(cls.token, DISPLAY))
        thread = Thread(target=cls.server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
        thread.start()
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(cls.server.shutdown)

    def setUp(self):
        self.assertEqual(self.update(encode_profile()), 200)

    def update(self, profile=None, *, token=None, body=None, telemetry=None):
        token = self.token if token is None else token
        content = json.dumps({"state": "working", "signals": []} if body is None else body)
        with closing(HTTPConnection(*self.server.server_address, timeout=5)) as connection:
            connection.putrequest("POST", "/api/update")
            connection.putheader("Authorization", "Bearer " + token)
            connection.putheader("Content-Type", "application/json")
            connection.putheader("Content-Length", str(len(content)))
            if profile is not None:
                for value in profile if isinstance(profile, tuple) else (profile,):
                    connection.putheader("X-Display-Profile", value)
            if telemetry is not None:
                connection.putheader("X-Client-Telemetry", json.dumps(telemetry))
            connection.endheaders(content.encode("ascii"))
            response = connection.getresponse()
            response.read()
            return response.status

    def snapshot(self, *, public=False):
        headers = {"Host": "office-display"} if public else {}
        with closing(HTTPConnection(*self.server.server_address, timeout=5)) as connection:
            connection.request("GET", "/api/state", headers=headers)
            response = connection.getresponse()
            self.assertEqual(response.status, 200)
            return json.load(response)

    def test_profile_is_public_when_configured_and_can_be_cleared(self):
        self.assertNotIn("profile", self.snapshot())
        avatar = png_avatar(width=96, height=96)
        self.assertEqual(self.update(encode_profile("  Åda  ", avatar)), 200)
        for public in (False, True):
            with self.subTest(public=public):
                self.assertEqual(self.snapshot(public=public)["profile"], {"username": "Åda", "avatar": avatar})
        self.assertEqual(self.update(encode_profile("x" * 40)), 200)
        self.assertEqual(self.snapshot()["profile"], {"username": "x" * 40, "avatar": None})
        self.assertEqual(self.update(encode_profile(avatar=avatar)), 200)
        self.assertEqual(self.snapshot()["profile"], {"username": "", "avatar": avatar})
        self.assertEqual(self.update(encode_profile()), 200)
        self.assertNotIn("profile", self.snapshot(public=True))

    def test_legacy_and_malformed_headers_preserve_profile_and_accept_regular_updates(self):
        self.assertEqual(self.update(encode_profile("Ada")), 200)
        malformed_values = {
            "missing header": None,
            "duplicate headers": (encode_profile(), encode_profile()),
            "duplicate fields": urlsafe_b64encode(b'{"username":"Ada","username":"","avatar":null}').decode("ascii"),
            "non-base64": "!",
            "header size": "a" * 24577,
            "extra field": encode_profile(path="avatar.png"),
            "wrong type": encode_profile(username=3),
            "control character": encode_profile(username="Ad\na"),
            "long username": encode_profile(username="x" * 41),
            "wrong avatar type": encode_profile(avatar=[]),
            "URL": encode_profile(avatar="https://example.test/a.png"),
            "SVG": encode_profile(avatar=b64encode(b"<svg/>").decode("ascii")),
            "large avatar": encode_profile(avatar=png_avatar(padding=12288)),
            "large dimensions": encode_profile(avatar=png_avatar(height=97)),
        }
        for label, header in malformed_values.items():
            with self.subTest(label=label):
                self.assertEqual(self.update(header, telemetry={"cpu": 25}), 200)
                state = self.snapshot(public=True)
                self.assertEqual(state["profile"], {"username": "Ada", "avatar": None})
                self.assertEqual(state["state"], "working")
                self.assertEqual(state["telemetry"], {"cpu": 25})

    def test_rejected_update_cannot_change_profile(self):
        self.assertEqual(self.update(encode_profile("Ada")), 200)
        self.assertEqual(self.update(encode_profile(), token="wrong-token"), 401)
        self.assertEqual(self.update(encode_profile(), body={"state": "unknown", "signals": []}), 400)
        self.assertEqual(self.snapshot(public=True)["profile"], {"username": "Ada", "avatar": None})


if __name__ == "__main__":
    unittest.main()
