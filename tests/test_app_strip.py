from base64 import b64encode
from contextlib import closing
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
import json
from secrets import token_urlsafe
from struct import pack
from threading import Thread
import unittest
from unittest.mock import patch
from zlib import compress, crc32

from desktop_client import Publisher
from pi_server import DISPLAY, handler_for


def png_icon(width=32, height=32):
    def chunk(kind, data):
        return pack(">I", len(data)) + kind + data + pack(">I", crc32(kind + data))

    return b64encode(b"".join((
        b"\x89PNG\r\n\x1a\n",
        chunk(b"IHDR", pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)),
        chunk(b"IDAT", compress((b"\x00" + b"\x80\x80\x80\xff" * width) * height)),
        chunk(b"IEND", b""),
    ))).decode("ascii")


class PiAppStripTests(unittest.TestCase):
    def setUp(self):
        self.token = token_urlsafe(32)
        handler = handler_for(self.token, DISPLAY)
        # The Windows test host does not have the Pi's app source.
        handler.is_windows_loopback = lambda self: False
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 1)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def request(self, method, route="/api/local-apps", *, payload=None, headers=None):
        with closing(HTTPConnection(*self.server.server_address, timeout=2)) as connection:
            body = None if payload is None else json.dumps(payload).encode("ascii")
            connection.request(method, route, body=body, headers=headers or {})
            response = connection.getresponse()
            return response.status, json.load(response)

    def write(self, apps, *, authorized=True):
        return self.request("POST", payload={"apps": apps}, headers={
            "Authorization": "Bearer " + (self.token if authorized else "wrong"),
            "Content-Type": "application/json",
            "Host": "display.home.arpa",
        })

    def test_strip_is_local_and_expires_without_affecting_public_state(self):
        icon = png_icon()
        cards = [{"icon": icon, "focused": False}, {"icon": None, "focused": True}]
        self.assertEqual(self.request("GET"), (200, {"apps": []}))
        with patch("pi_server.monotonic", return_value=100) as clock:
            publisher = Publisher(f"http://127.0.0.1:{self.server.server_port}/api/update", self.token)
            apps = (("Private app", r"C:\Example\one.exe"), ("Focused app", r"C:\Example\two.exe"))
            with patch("desktop_client.app_strip_icon", side_effect=(icon, None)):
                publisher.send_app_strip("Focused app", apps, now=100)
            self.assertEqual(self.request("GET"), (200, {"apps": [
                {"name": "App 1", **cards[0]}, {"name": "App 2", **cards[1]},
            ]}))
            self.assertEqual(self.request("GET", headers={"Host": "display.home.arpa"})[0], 404)
            self.assertEqual(self.request("GET", headers={"Sec-Fetch-Site": "cross-site"})[0], 404)
            status, state = self.request("GET", "/api/state", headers={"Host": "display.home.arpa"})
            self.assertEqual(status, 200)
            self.assertNotIn(icon, json.dumps(state))
            clock.return_value = 131
            self.assertEqual(self.request("GET"), (200, {"apps": []}))

    def test_rejected_snapshot_leaves_the_previous_strip_available(self):
        cards = [{"icon": png_icon(), "focused": True}]
        self.assertEqual(self.write(cards)[0], 200)
        self.assertEqual(self.write([], authorized=False)[0], 401)
        for invalid in (
            [{"name": "Private app", **cards[0]}],
            [{"icon": png_icon(96, 96), "focused": True}],
            [{"icon": "not base64", "focused": False}],
            cards * 2,
            [{"icon": None, "focused": False}] * 33,
        ):
            with self.subTest(cards=len(invalid)):
                self.assertEqual(self.write(invalid)[0], 400)
        self.assertEqual(self.request("GET"), (200, {"apps": [{"name": "App 1", **cards[0]}]}))
        self.assertEqual(self.write([])[0], 200)
        self.assertEqual(self.request("GET"), (200, {"apps": []}))
