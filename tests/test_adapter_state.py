from datetime import datetime, timedelta, timezone
from contextlib import ExitStack
from http.server import ThreadingHTTPServer
from pathlib import Path
from secrets import token_urlsafe
from threading import Thread
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from uuid import uuid4
from base64 import urlsafe_b64encode
import json

from activity_adapters import AdapterApp, AdapterEvent, AdapterListener
from adapter_state import AdapterState
from desktop_client import MANUAL_SIGNALS, Publisher
from pi_server import handler_for
from tests.test_app_strip import png_icon


EPOCH = datetime(2026, 12, 5, tzinfo=timezone.utc)
BROWSER_INSTALLATION = "01234567-89ab-4cde-8fab-0123456789ab"


CODEX, EDGE, CHROME = (AdapterApp(name, png_icon()) for name in ("Codex", "Microsoft Edge", "Google Chrome"))


def event(kind, at, *, source="runner", operation="job", text=None, event_id=None, app=None):
    return AdapterEvent(source, event_id or f"{kind}-{at}", kind,
                        EPOCH + timedelta(seconds=at), text, operation, app)


class AdapterStateTests(unittest.TestCase):
    def setUp(self):
        self.state = AdapterState()

    def test_attention_overrides_other_work_and_success_waits_for_codex(self):
        self.assertEqual(self.state.poll(0, "working", 1, [
            event("started", 0),
            event("started", 0, source="editor"),
            event("attention", 1),
        ]), ("attention", 2, []))
        self.assertEqual(self.state.poll(2, "working", 1, [
            event("started", 2),
            event("finished", 2, source="editor", text="Review finished."),
        ]), ("working", 1, [("reply", "Review finished.", None)]))
        self.assertEqual(self.state.poll(4, "working", 1, [
            event("cancelled", 4),
        ]), ("working", 0, []))
        self.assertEqual(self.state.poll(310, "quiet", 0, []), ("landed", 0, []))
        self.assertEqual(self.state.poll(609, "quiet", 0, []), ("landed", 0, []))
        self.assertEqual(self.state.poll(610, "quiet", 0, []), ("quiet", 0, []))

    def test_remembers_new_codex_result_hidden_by_external_activity(self):
        self.assertEqual(self.state.poll(0, "working", 1, [
            event("started", 0),
        ]), ("working", 1, []))
        self.assertEqual(self.state.poll(5, "landed", 0, []), ("working", 1, []))
        self.assertEqual(self.state.poll(306, "quiet", 0, []), ("working", 1, []))
        self.assertEqual(self.state.poll(320, "quiet", 0, [
            event("cancelled", 320),
        ]), ("landed", 0, []))
        self.assertEqual(self.state.poll(620, "quiet", 0, []), ("quiet", 0, []))

    def test_codex_pose_already_visible_is_not_recaptured(self):
        self.assertEqual(self.state.poll(0, "landed", 0, []), ("landed", 0, []))
        self.assertEqual(self.state.poll(1, "landed", 0, [
            event("started", 1),
        ]), ("working", 1, []))
        self.assertEqual(self.state.poll(2, "landed", 0, [
            event("cancelled", 2),
        ]), ("landed", 0, []))
        self.assertEqual(self.state.poll(301, "quiet", 0, []), ("working", 0, []))
        self.assertEqual(self.state.poll(302, "quiet", 0, []), ("quiet", 0, []))

    def test_event_ids_are_deduped_per_source_and_late_lifecycle_is_ignored(self):
        finish = event("finished", 4, text="Done.")
        self.assertEqual(self.state.poll(5, "quiet", 0, [
            finish, finish,
            event("started", 1),
            event("cancelled", 3),
            event("input", 4, source="editor", text="Synthetic input.", event_id=finish.event_id),
        ]), ("landed", 0, [("reply", "Done.", None), ("input", "Synthetic input.", None)]))
        self.assertEqual(self.state.poll(6, "quiet", 0, [
            event("started", 4),
            event("finished", 4, text="Repeated.", event_id="same-operation-second-finish"),
        ]), ("landed", 0, []))

    def test_operation_reply_and_finish_text_are_emitted_once_in_either_order(self):
        self.assertEqual(self.state.poll(3, "quiet", 0, [
            event("reply", 1, text="Done."),
            event("finished", 2, text="Done."),
            event("finished", 2, source="editor", text="Saved."),
            event("reply", 3, source="editor", text="Saved."),
            event("reply", 3, text="Separate follow-up."),
        ]), ("landed", 0, [
            ("reply", "Done.", None), ("reply", "Saved.", None), ("reply", "Separate follow-up.", None),
        ]))

    def test_operation_expires_after_last_valid_event_receipt(self):
        self.assertEqual(self.state.poll(30, "quiet", 0, [
            event("started", 0),
        ]), ("working", 1, []))
        self.assertEqual(self.state.poll(1829, "quiet", 0, [
            event("activity", 1),
        ]), ("working", 1, [("activity", None, None)]))
        self.assertEqual(self.state.poll(3628, "quiet", 0, []), ("working", 1, []))
        self.assertEqual(self.state.poll(3629, "quiet", 0, []), ("quiet", 0, []))
        self.assertEqual(self.state.poll(3630, "quiet", 0, [
            event("started", 0, event_id="replayed-start"),
        ]), ("quiet", 0, []))

    def test_old_finish_cannot_close_newer_attention(self):
        self.assertEqual(self.state.poll(5, "quiet", 0, [
            event("attention", 5),
            event("finished", 4, text="Old completion."),
        ]), ("attention", 1, []))
        self.assertEqual(self.state.poll(6, "quiet", 0, [
            event("finished", 6),
        ]), ("landed", 0, []))

    def test_external_activity_is_coalesced_without_affecting_other_signals(self):
        self.assertEqual(self.state.poll(0, "attention", 0, [
            event("activity", 0, text="First external activity."),
            event("activity", 0, source="codex", text="Codex activity.", app=CODEX),
        ]), ("attention", 0, [
            ("activity", "First external activity.", None), ("activity", "Codex activity.", CODEX),
        ]))
        self.assertEqual(self.state.poll(4, "working", 0, [
            event("activity", 4, text="First intervening activity."),
            event("activity", 5, source=f"edge-{BROWSER_INSTALLATION}", text="Latest intervening activity.", app=EDGE),
            event("activity", 6),
            event("input", 6),
            event("reply", 6),
            event("activity", 6, source="windows-focus", text="Switched apps."),
        ]), ("working", 0, [
            ("activity", None, None), ("input", None, None), ("reply", None, None),
            ("activity", "Switched apps.", None),
        ]))
        self.assertEqual(self.state.poll(12, "quiet", 0, [
            event("input", 12, text="Next input."),
        ]), ("quiet", 0, [
            ("activity", "Latest intervening activity.", EDGE), ("input", "Next input.", None),
        ]))

    def test_celebration_skips_activity_interval_and_operation_lifecycle(self):
        self.state.poll(0, "quiet", 0, [
            event("attention", 0),
            event("activity", 0, text="First activity."),
        ])
        linked = event("celebrate", 1)
        standalone = event("celebrate", 2, operation=None)
        self.assertEqual(self.state.poll(10, "quiet", 0, [
            event("activity", 1, text="Deferred activity.", operation=None),
            linked, standalone, standalone,
        ]), ("attention", 1, [("celebrate", None, None), ("celebrate", None, None)]))
        self.assertEqual(self.state.poll(12, "quiet", 0, []), (
            "attention", 1, [("activity", "Deferred activity.", None)],
        ))
        self.assertEqual(self.state.poll(1800, "quiet", 0, []), ("quiet", 0, []))

    def test_celebration_round_trip_and_legacy_activity_wire_kind(self):
        token = token_urlsafe(32)
        adapter_token = token_urlsafe(32)
        display_path = Path(__file__).resolve().parents[1] / "display.html"
        handler = handler_for(token, display_path)
        class Receiver(handler):
            def do_POST(self):
                if self.headers.get("Ignore-Effects"):
                    del self.headers["X-Signal-Effects"]
                super().do_POST()

        def read_state(headers=None):
            with urlopen(Request(endpoint + "/api/state", headers=headers or {}), timeout=2) as response:
                return json.load(response)

        def post(request):
            with urlopen(request, timeout=2) as response:
                return response.status

        with ExitStack() as resources:
            listener = resources.enter_context(AdapterListener(adapter_token, port=0))
            server = resources.enter_context(ThreadingHTTPServer(("127.0.0.1", 0), Receiver))
            serving = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
            serving.start()
            resources.callback(serving.join)
            resources.callback(server.shutdown)
            endpoint = f"http://127.0.0.1:{server.server_port}"
            adapter_data = {"version": 1, "source": "runner", "event_id": "done",
                            "kind": "celebrate", "occurred_at": "2026-12-05T00:00:00Z"}
            headers = {"Content-Type": "application/json", "Authorization": "Bearer " + adapter_token}
            self.assertEqual(post(Request(f"http://127.0.0.1:{listener.port}/events",
                                          json.dumps(adapter_data).encode(), headers)), 202)
            publisher = Publisher(endpoint + "/api/update", token, adapter_token=adapter_token)
            requests = []
            open_request = publisher.opener.open

            def capture_request(request, **kwargs):
                requests.append(request)
                return open_request(request, **kwargs)

            publisher.opener.open = capture_request
            pose, _, pulses = self.state.poll(0, "attention", 0, listener.drain())
            for pulse in pulses:
                publisher.pulse(*pulse)
            publisher.pulse("celebrate", MANUAL_SIGNALS["celebrate"])
            publisher.pulse("reply", "Test reply.")
            self.assertEqual(publisher.send(pose, 0), "Connected")
            original = requests[0]
            wire = json.loads(original.data)["signals"]
            self.assertEqual([signal["kind"] for signal in wire], ["activity", "activity", "reply"])
            self.assertEqual(post(original), 200)
            local = read_state()
            self.assertEqual(local["state"], "attention")
            self.assertEqual([(signal["sequence"], signal["kind"], signal["summary"])
                              for signal in local["signals"]], [
                (1, "celebrate", "Hush, hush, baby!"), (2, "celebrate", "Hush, hush, baby!"),
                (3, "reply", "Test reply."),
            ])
            self.assertEqual([signal["sequence"] for signal in local["signal_log"]], [3])
            public = read_state({"Host": f"display.test:{server.server_port}"})
            self.assertEqual([signal["kind"] for signal in public["signals"]], ["celebrate", "celebrate", "reply"])
            self.assertTrue(all("summary" not in signal for signal in public["signals"]))

            def post_new_signals(effect, *, authenticated=True, ignore=False, kind="activity", with_summary=True):
                signal_id = uuid4().hex
                payload = {"state": "attention", "signals": [{"id": signal_id, "kind": kind}]}
                headers = {"Content-Type": "application/json"}
                if with_summary:
                    content = json.dumps({signal_id: "Test signal."}).encode()
                    headers["X-Signal-Summaries"] = urlsafe_b64encode(content).decode()
                if effect is not None:
                    headers["X-Signal-Effects"] = effect.replace("$id", signal_id)
                if authenticated:
                    headers["Authorization"] = "Bearer " + token
                if ignore:
                    headers["Ignore-Effects"] = "yes"
                return post(Request(endpoint + "/api/update", json.dumps(payload).encode(), headers))

            valid_effect = '{"$id":"celebrate"}'
            with self.assertRaises(HTTPError) as error:
                post_new_signals(valid_effect, authenticated=False)
            self.assertEqual(error.exception.code, 401)
            error.exception.close()
            self.assertEqual(post_new_signals(valid_effect, with_summary=False), 200)
            self.assertEqual(post_new_signals(valid_effect, ignore=True), 200)
            self.assertEqual(post_new_signals(None), 200)
            self.assertEqual(post_new_signals('{"$id":"unknown"}'), 200)
            self.assertEqual(post_new_signals('not json'), 200)
            self.assertEqual(post_new_signals(valid_effect, kind="input"), 200)
            self.assertEqual([signal["kind"] for signal in read_state()["signals"]], [
                "celebrate", "celebrate", "reply", "activity", "activity", "activity", "activity", "input",
            ])

    def test_signals_publish_only_apps_with_a_logo_and_keep_summaries_local(self):
        token = token_urlsafe(32)
        display_path = Path(__file__).resolve().parents[1] / "display.html"
        with ExitStack() as resources:
            server = resources.enter_context(ThreadingHTTPServer(("127.0.0.1", 0), handler_for(token, display_path)))
            serving = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
            serving.start()
            resources.callback(serving.join)
            resources.callback(server.shutdown)
            endpoint = f"http://127.0.0.1:{server.server_port}"
            publisher = Publisher(endpoint + "/api/update", token)
            state, _, pulses = self.state.poll(0, "quiet", 0, [
                event("input", 0, source="codex", text="Local Codex input.", app=CODEX),
                event("reply", 0, source="codex", text="Local Codex reply.", app=CODEX),
                event("input", 0, source=f"edge-{BROWSER_INSTALLATION}", text="Local Edge input.", app=EDGE),
                event("finished", 0, source=f"chrome-{BROWSER_INSTALLATION}", text="Local Chrome reply.", app=CHROME),
                event("input", 0, source="edge-custom", text="Local custom adapter input."),
            ])
            for pulse in pulses:
                publisher.pulse(*pulse)
            self.assertEqual(publisher.send(state, 0), "Connected")

            def post_signal(signal_id, *, authenticated, app=None):
                payload = {"state": "quiet", "signals": [{"id": signal_id, "kind": "input"}]}
                summaries = urlsafe_b64encode(json.dumps({signal_id: "Local older signal."}).encode()).decode()
                headers = {"Content-Type": "application/json", "X-Signal-Summaries": summaries}
                if authenticated:
                    headers["Authorization"] = "Bearer " + token
                if app is not None:
                    headers["X-Signal-Apps"] = json.dumps({signal_id: app})
                with urlopen(Request(endpoint + "/api/update", json.dumps(payload).encode(), headers), timeout=2):
                    pass

            post_signal("a" * 32, authenticated=True)
            post_signal("b" * 32, authenticated=True, app=f"edge-{BROWSER_INSTALLATION}")
            with self.assertRaises(HTTPError) as error:
                post_signal("c" * 32, authenticated=False, app="edge")
            self.assertEqual(error.exception.code, 401)
            error.exception.close()

            def read_state(headers=None):
                with urlopen(Request(endpoint + "/api/state", headers=headers or {}), timeout=2) as response:
                    return json.load(response)

            local_state = read_state()
            public_state = read_state({"Host": f"display.test:{server.server_port}"})
            expected_markers = [CODEX.key, CODEX.key, EDGE.key, CHROME.key, None, None, None]
            for stream in ("signals", "signal_log"):
                self.assertEqual([signal.get("app") for signal in public_state[stream]], expected_markers)
                for signal, local_signal, app in zip(public_state[stream], local_state[stream], expected_markers):
                    with self.subTest(stream=stream, sequence=signal["sequence"]):
                        self.assertEqual("app" in signal, app is not None)
                        self.assertEqual(set(signal), {"at", "kind", "local_time", "sequence"} |
                                         ({"app", "app_name", "app_logo"} if app else set()))
                        self.assertTrue(local_signal["summary"].startswith("Local "))
                        self.assertEqual({key: value for key, value in local_signal.items() if key != "summary"},
                                         signal)
            self.assertNotIn(BROWSER_INSTALLATION, json.dumps(local_state))


if __name__ == "__main__":
    unittest.main()
