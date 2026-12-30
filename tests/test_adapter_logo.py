"""An adapter's name and logo travel from its event to the display's signals."""

from base64 import b64decode
from datetime import datetime, timezone
from http.server import ThreadingHTTPServer
import json
from secrets import token_urlsafe
from threading import Thread
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from activity_adapters import AdapterListener
from adapter_state import AdapterState
from desktop_client import Publisher
from pi_server import DISPLAY, handler_for
from tests.test_app_strip import png_icon


class AdapterLogoTests(unittest.TestCase):
    def setUp(self):
        self.adapter_token, self.token = token_urlsafe(32), token_urlsafe(32)
        self.listener = self.enterContext(AdapterListener(self.adapter_token, 0))
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler_for(self.token, DISPLAY))
        Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.address = f"http://127.0.0.1:{self.server.server_port}"
        self.publisher = Publisher(self.address + "/api/update", self.token, adapter_token=self.adapter_token)
        self.state = AdapterState()

    def event(self, number=1, **fields):
        return {"version": 2, "source": "lamp-shop", "name": "Lamp Shop", "logo": png_icon(), "event_id": f"e{number}",
                "kind": "input", "occurred_at": datetime.now(timezone.utc).isoformat(), "text": "New lamp", **fields}

    def post(self, event):
        try:
            with urlopen(Request(f"http://127.0.0.1:{self.listener.port}/events", json.dumps(event).encode(), {
                "Authorization": "Bearer " + self.adapter_token, "Content-Type": "application/json",
            }), timeout=2) as answer:
                return answer.status
        except HTTPError as error:
            error.close()
            return error.code

    def publish(self):
        state, _, pulses = self.state.poll(0, "quiet", 0, self.listener.drain())
        for pulse in pulses:
            self.publisher.pulse(*pulse)
        return self.publisher.send(state, 0)

    def signals(self):
        with urlopen(self.address + "/api/state", timeout=2) as answer:
            return json.load(answer)["signals"]

    def test_logo_reaches_the_display(self):
        self.assertEqual(self.post(self.event()), 202)
        self.assertEqual(self.publish(), "Connected")
        signal, = self.signals()
        self.assertEqual((signal["app_name"], signal["summary"]), ("Lamp Shop", "New lamp"))
        with urlopen(self.address + signal["app_logo"], timeout=2) as answer:
            self.assertEqual(answer.headers["Content-Type"], "image/png")
            self.assertEqual(answer.read(), b64decode(png_icon()))

    def test_version_2_needs_a_name_and_a_32_pixel_logo(self):
        for change in ({"logo": png_icon(64, 64)}, {"logo": "no"}, {"logo": None}, {"name": ""}, {"name": "a\nb"}, {"name": "x" * 41}):
            with self.subTest(change=str(change)[:40]):
                self.assertEqual(self.post(self.event(**change)), 400)
        for missing in ("name", "logo"):
            self.assertEqual(self.post({k: v for k, v in self.event().items() if k != missing}), 400)

    def test_version_1_still_works_without_a_logo(self):
        event = {k: v for k, v in self.event().items() if k not in ("name", "logo")} | {"version": 1}
        self.assertEqual(self.post(event), 202)
        self.assertEqual(self.publish(), "Connected")
        self.assertNotIn("app", self.signals()[0])

    def test_an_older_receiver_still_shows_the_signal(self):
        self.publisher.app_logos_endpoint = self.address + "/api/unknown"
        self.post(self.event())
        self.assertEqual(self.publish(), "Connected")
        self.assertEqual(self.signals()[0]["summary"], "New lamp")

    def test_logos_need_the_display_token(self):
        with self.assertRaises(HTTPError) as refused:
            urlopen(Request(self.address + "/api/app-logos", b"{}", {"Content-Type": "application/json"}), timeout=2)
        self.assertEqual(refused.exception.code, 401)
        refused.exception.close()


if __name__ == "__main__":
    unittest.main()
