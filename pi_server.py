"""Serve the Nobi display and receive LAN updates from its desktop client."""

import argparse
from base64 import b64decode
from collections import OrderedDict, deque
from datetime import datetime, timezone
from email.utils import formatdate
from functools import lru_cache
from hashlib import sha256
from hmac import compare_digest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from ipaddress import ip_address
import json
import os
from pathlib import Path
import re
import secrets
from shutil import copyfileobj
from threading import Lock
from time import monotonic

from display_profile import EMPTY_PROFILE, PROFILE_HEADER_LIMIT, validate_profile
from windows_apps import app_icon, windows_snapshot


STATES = {"quiet", "working", "attention", "landed"}
KINDS = {"input", "activity", "reply"}
LEASE_SECONDS = 5 * 60
TELEMETRY_MAX_AGE_SECONDS = 30
LOCAL_APPS_MAX_AGE_SECONDS = 30
LOCAL_APPS_BODY_LIMIT = 200 * 1024
LOCAL_APPS_LIMIT = 32
LOCAL_APP_ICON_LIMIT = 6144
APP_LOGOS_KEPT = 32
APP_LOGOS_BODY_LIMIT = 110 * 1024
APP_KEY = re.compile(r"[0-9a-f]{16}")
APP_LOGO_PATH = re.compile(r"/api/app-logos/([0-9a-f]{16})\.png")
LOCAL_APP_PNG_HEADER = b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR\x00\x00\x00\x20\x00\x00\x00\x20"
SUMMARY_HEADER_LIMIT = 32 * 1024
SUMMARY_LENGTH_LIMIT = 120
MARKERS_HEADER_LIMIT = 1024
DISPLAY = Path(__file__).with_name("display.html")
REVISION_META = b'<meta name="display-revision" content="%s">'
HUSH_PATH = re.compile(r"/hush/((?:(?:packs|stills)/)?[a-z0-9][a-z0-9-]*\.(js|json|pack|webp))")
HUSH_TYPES = {
    "js": "text/javascript; charset=utf-8",
    "json": "application/json",
    "pack": "application/octet-stream",
    "webp": "image/webp",
}


@lru_cache(maxsize=128)
def local_app_icon(path):
    icon = app_icon(path)
    return icon.decode("ascii") if icon else None


def local_app_snapshot():
    focused, apps = windows_snapshot(include_paths=True)
    return {"apps": [
        {"name": name, "icon": local_app_icon(path), "focused": name == focused}
        for name, path in apps
    ]}


def valid_signal_summary(summary):
    return (
        isinstance(summary, str)
        and 0 < len(summary) <= SUMMARY_LENGTH_LIMIT
        and bool(summary.strip())
        and not re.search(r"[\ud800-\udfff]", summary)
    )


def read_signal_summaries(headers):
    values = headers.get_all("X-Signal-Summaries", [])
    if len(values) != 1:
        return {}
    encoded = values[0]
    if len(encoded) > SUMMARY_HEADER_LIMIT or not re.fullmatch(r"[A-Za-z0-9_-]+={0,2}", encoded):
        return {}
    try:
        summaries = json.loads(b64decode(encoded, altchars=b"-_", validate=True).decode("utf-8"))
    except (ValueError, RecursionError):
        return {}
    if not isinstance(summaries, dict) or len(summaries) > 16:
        return {}
    return {
        signal_id: summary
        for signal_id, summary in summaries.items()
        if valid_signal_summary(summary)
    }


def read_signal_markers(headers, name):
    values = headers.get_all(name, [])
    if len(values) != 1 or len(values[0]) > MARKERS_HEADER_LIMIT:
        return {}
    try:
        markers = json.loads(values[0])
    except (ValueError, RecursionError):
        return {}
    return markers if isinstance(markers, dict) and len(markers) <= 16 else {}


def read_client_telemetry(headers):
    values = headers.get_all("X-Client-Telemetry", [])
    if len(values) != 1 or len(values[0]) > 80:
        return None
    try:
        fields = json.loads(values[0])
    except (ValueError, RecursionError):
        return None
    if not isinstance(fields, dict):
        return None
    readings = {}
    for name in ("cpu", "memory"):
        value = fields.get(name)
        if type(value) is int and 0 <= value <= 100:
            readings[name] = value
    return readings or None


def unique_json_fields(pairs):
    fields = dict(pairs)
    if len(pairs) != len(fields):
        raise ValueError("Duplicate JSON field.")
    return fields


def read_icon(icon):
    if not isinstance(icon, str) or len(icon) > LOCAL_APP_ICON_LIMIT:
        raise ValueError
    png = b64decode(icon, validate=True)
    if len(png) < 33 or not png.startswith(LOCAL_APP_PNG_HEADER):
        raise ValueError
    return png


def read_app_logos(payload):
    """The name and logo of adapters whose signals follow."""
    if not isinstance(payload, dict) or set(payload) != {"apps"} or not isinstance(payload["apps"], dict):
        raise ValueError
    if not 0 < len(payload["apps"]) <= 16:
        raise ValueError
    logos = {}
    for key, app in payload["apps"].items():
        if not APP_KEY.fullmatch(key) or not isinstance(app, dict) or set(app) != {"name", "logo"}:
            raise ValueError
        name = app["name"]
        if not isinstance(name, str) or not 0 < len(name) <= 40 or not name.isprintable():
            raise ValueError
        logos[key] = name, read_icon(app["logo"])
    return logos


def read_local_apps(payload):
    if (
        not isinstance(payload, dict)
        or set(payload) != {"apps"}
        or not isinstance(payload["apps"], list)
        or len(payload["apps"]) > LOCAL_APPS_LIMIT
    ):
        raise ValueError

    apps = []
    focused_count = 0
    for index, app in enumerate(payload["apps"], start=1):
        if (
            not isinstance(app, dict)
            or set(app) != {"icon", "focused"}
            or not isinstance(app["focused"], bool)
        ):
            raise ValueError
        focused_count += app["focused"]
        if focused_count > 1:
            raise ValueError

        icon = app["icon"]
        if icon is not None:
            read_icon(icon)
        apps.append({"name": f"App {index}", "icon": icon, "focused": app["focused"]})
    return apps


def read_display_profile(headers):
    values = headers.get_all("X-Display-Profile", [])
    if len(values) != 1:
        return None
    encoded = values[0]
    if len(encoded) > PROFILE_HEADER_LIMIT or not re.fullmatch(r"[A-Za-z0-9_-]+={0,2}", encoded):
        return None
    try:
        content = b64decode(encoded, altchars=b"-_", validate=True).decode("utf-8")
        return validate_profile(json.loads(content, object_pairs_hook=unique_json_fields))
    except (ValueError, RecursionError):
        return None


class DisplayState:
    def __init__(self):
        self.lock = Lock()
        self.state = "quiet"
        self.deadline = 0
        self.telemetry = None
        self.telemetry_deadline = 0
        self.local_apps = []
        self.local_apps_deadline = 0
        self.profile = None
        self.app_logos = OrderedDict()
        self.signals = deque(maxlen=12)
        self.signal_log = deque(maxlen=12)
        self.seen = deque(maxlen=512)
        self.stream = secrets.token_hex(8)
        self.sequence = 0

    def replace_local_apps(self, apps):
        with self.lock:
            self.local_apps = apps
            self.local_apps_deadline = monotonic() + LOCAL_APPS_MAX_AGE_SECONDS

    def add_app_logos(self, logos):
        with self.lock:
            for key, app in logos.items():
                self.app_logos[key] = app
                self.app_logos.move_to_end(key)
            while len(self.app_logos) > APP_LOGOS_KEPT:
                self.app_logos.popitem(last=False)

    def app_logo(self, key):
        with self.lock:
            return self.app_logos[key][1] if key in self.app_logos else None

    def local_apps_snapshot(self):
        with self.lock:
            if monotonic() >= self.local_apps_deadline:
                self.local_apps = []
            return {"apps": self.local_apps}

    def snapshot(self, *, include_summaries=False):
        with self.lock:
            now = monotonic()
            state = self.state if now < self.deadline else "quiet"
            telemetry = self.telemetry if now < self.telemetry_deadline else None
            profile = self.profile.copy() if self.profile else None
            signals = list(self.signals)
            signal_log = list(self.signal_log)

        def format_signals(entries):
            return [
                {
                    **signal,
                    "local_time": datetime.fromisoformat(signal["at"]).astimezone().strftime("%H:%M:%S"),
                    **({"summary": summary} if include_summaries else {}),
                }
                for signal, summary in entries
                if valid_signal_summary(summary)
            ]

        return {
            "stream": self.stream,
            "state": state,
            "server_time": datetime.now().astimezone().isoformat(timespec="milliseconds"),
            "signals_have_summaries": True,
            "signals": format_signals(signals),
            "signal_log": format_signals(signal_log),
            **({"telemetry": telemetry} if telemetry else {}),
            **({"profile": profile} if profile else {}),
        }

    def update(self, payload, summaries=None, telemetry=None, *, apps=None, effects=None, profile=None):
        if (
            not isinstance(payload, dict)
            or set(payload) != {"state", "signals"}
            or not isinstance(payload["state"], str)
            or payload["state"] not in STATES
            or not isinstance(payload["signals"], list)
            or len(payload["signals"]) > 16
        ):
            raise ValueError
        for signal in payload["signals"]:
            if (
                not isinstance(signal, dict)
                or set(signal) != {"id", "kind"}
                or not isinstance(signal["kind"], str)
                or signal["kind"] not in KINDS
                or not isinstance(signal["id"], str)
                or not re.fullmatch(r"[0-9a-f]{32}", signal["id"])
            ):
                raise ValueError

        summaries = summaries or {}
        apps = apps or {}
        effects = effects or {}
        with self.lock:
            now = monotonic()
            self.state = payload["state"]
            self.deadline = now + LEASE_SECONDS
            if telemetry:
                self.telemetry = telemetry
                self.telemetry_deadline = now + TELEMETRY_MAX_AGE_SECONDS
            if profile is not None:
                self.profile = None if profile == EMPTY_PROFILE else profile
            for signal in payload["signals"]:
                signal_id = signal["id"]
                summary = summaries.get(signal_id)
                if not valid_signal_summary(summary) or signal_id in self.seen:
                    continue
                self.seen.append(signal_id)
                self.sequence += 1
                kind = signal["kind"]
                if kind == "activity" and effects.get(signal_id) == "celebrate":
                    kind = "celebrate"
                signal_entry = {
                    "sequence": self.sequence,
                    "kind": kind,
                    "at": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                }
                app = apps.get(signal_id)
                if isinstance(app, str) and app in self.app_logos:
                    signal_entry.update(app=app, app_name=self.app_logos[app][0], app_logo=f"/api/app-logos/{app}.png")
                entry = (signal_entry, summary)
                self.signals.append(entry)
                if kind in ("input", "reply"):
                    self.signal_log.append(entry)


def handler_for(token, display_path, hush_path=None):
    # Nobi's clips and player live in a folder beside the display.
    hush_folder = Path(hush_path or Path(display_path).with_name("hush")).resolve()
    state = DisplayState()
    authorization = ("Bearer " + token).encode()

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(5)
            super().setup()

        def respond(self, body, content_type, status=200, *, revision=None):
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            if revision:
                self.send_header("X-Display-Revision", revision)
            self.end_headers()
            self.wfile.write(body)

        def reply(self, data, status=200, *, revision=None):
            self.respond(json.dumps(data).encode(), "application/json", status, revision=revision)

        def is_windows_loopback(self):
            address, port = self.server.server_address
            host_suffix = "" if port == 80 else f":{port}"
            hosts = ([f"127.0.0.1{host_suffix}"], [f"localhost{host_suffix}"])
            return (
                os.name == "nt"
                and address == "127.0.0.1"
                and self.client_address[0] == "127.0.0.1"
                and self.headers.get_all("Host") in hosts
                and self.headers.get("Sec-Fetch-Site", "none") in ("same-origin", "none")
            )

        def is_receiver_loopback(self):
            peer = ip_address(self.client_address[0])
            port = self.server.server_port
            hosts = ([f"127.0.0.1:{port}"], [f"localhost:{port}"])
            if port == 80:
                hosts += (["127.0.0.1"], ["localhost"])
            return (
                peer.version == 4
                and peer.is_loopback
                and self.headers.get_all("Host") in hosts
                and self.headers.get_all("Sec-Fetch-Site") in (None, ["same-origin"], ["none"])
            )

        def do_GET(self):
            if self.path == "/":
                try:
                    screen = display_path.read_bytes()
                except OSError:
                    self.respond(b"Display file temporarily unavailable.", "text/plain; charset=utf-8", 503)
                    return
                revision = sha256(screen).hexdigest()
                screen = screen.replace(REVISION_META % b"", REVISION_META % revision.encode("ascii"), 1)
                self.respond(screen, "text/html; charset=utf-8")
            elif self.path == "/api/state":
                try:
                    revision = sha256(display_path.read_bytes()).hexdigest()
                except OSError:
                    revision = None
                self.reply(state.snapshot(include_summaries=self.is_receiver_loopback()), revision=revision)
            elif self.path == "/api/local-apps" and self.is_windows_loopback():
                self.reply(local_app_snapshot())
            elif self.path == "/api/local-apps" and self.is_receiver_loopback():
                self.reply(state.local_apps_snapshot())
            elif match := APP_LOGO_PATH.fullmatch(self.path):
                logo = state.app_logo(match[1])
                if logo is None:
                    self.reply({"error": "Not found"}, 404)
                else:
                    self.respond(logo, "image/png")
            elif match := HUSH_PATH.fullmatch(self.path):
                self.send_hush_file(*match.groups())
            else:
                self.reply({"error": "Not found"}, 404)

        def send_hush_file(self, name, extension):
            try:
                path = (hush_folder / name).resolve(strict=True)
                if not path.is_relative_to(hush_folder):
                    raise FileNotFoundError
                stream = path.open("rb")
            except OSError:
                self.reply({"error": "Not found"}, 404)
                return
            with stream:
                details = os.fstat(stream.fileno())
                # The browser keeps the clips and asks only whether they changed.
                tag = f'"{details.st_size:x}-{details.st_mtime_ns:x}"'
                # Chromium ignores tags from HTTP/1.0 servers such as this one, and uses the date.
                changed_at = formatdate(details.st_mtime, usegmt=True)
                asked_tag = self.headers.get("If-None-Match")
                unchanged = asked_tag == tag if asked_tag else self.headers.get("If-Modified-Since") == changed_at
                self.send_response(304 if unchanged else 200)
                self.send_header("ETag", tag)
                self.send_header("Last-Modified", changed_at)
                self.send_header("Cache-Control", "no-cache")
                self.send_header("X-Content-Type-Options", "nosniff")
                if not unchanged:
                    self.send_header("Content-Type", HUSH_TYPES[extension])
                    self.send_header("Content-Length", str(details.st_size))
                self.end_headers()
                if not unchanged:
                    try:
                        copyfileobj(stream, self.wfile, 64 * 1024)
                    except (ConnectionError, TimeoutError):
                        # The page was closed or reloaded while a clip was on its way.
                        self.close_connection = True

        def do_POST(self):
            if self.path not in ("/api/update", "/api/local-apps", "/api/app-logos"):
                self.reply({"error": "Not found"}, 404)
                return
            if not compare_digest(self.headers.get("Authorization", "").encode(), authorization):
                self.reply({"error": "Invalid display token"}, 401)
                return
            if self.headers.get_content_type() != "application/json":
                self.reply({"error": "Expected application/json"}, 415)
                return
            if self.path == "/api/local-apps":
                self.receive(read_local_apps, LOCAL_APPS_BODY_LIMIT, state.replace_local_apps, "Invalid local apps")
                return
            if self.path == "/api/app-logos":
                self.receive(read_app_logos, APP_LOGOS_BODY_LIMIT, state.add_app_logos, "Invalid app logos")
                return
            try:
                size = int(self.headers.get("Content-Length", ""))
                if not 0 < size <= 4096:
                    raise ValueError
                state.update(
                    json.loads(self.rfile.read(size)),
                    read_signal_summaries(self.headers),
                    read_client_telemetry(self.headers),
                    apps=read_signal_markers(self.headers, "X-Signal-Apps"),
                    effects=read_signal_markers(self.headers, "X-Signal-Effects"),
                    profile=read_display_profile(self.headers),
                )
            except (ValueError, TimeoutError, RecursionError):
                self.reply({"error": "Invalid update"}, 400)
                return
            self.reply({"ok": True})

        def receive(self, read, limit, keep, problem):
            try:
                lengths = self.headers.get_all("Content-Length", [])
                if (
                    self.headers.get_all("Transfer-Encoding") is not None
                    or len(lengths) != 1
                    or not re.fullmatch(r"[0-9]+", lengths[0])
                ):
                    raise ValueError
                size = int(lengths[0])
                if not 0 < size <= limit:
                    raise ValueError
                body = self.rfile.read(size)
                if len(body) != size:
                    raise ValueError
                apps = read(json.loads(body, object_pairs_hook=unique_json_fields))
            except (ValueError, TimeoutError, RecursionError):
                self.reply({"error": problem}, 400)
                return

            keep(apps)
            self.reply({"ok": True})

        def log_message(self, fmt, *args):
            # The screen polls often. Keep regular request logs out of the console.
            pass

    return Handler


def load_token(path):
    try:
        with path.open(encoding="ascii") as stream:
            token = stream.read().strip()
    except FileNotFoundError:
        token = secrets.token_urlsafe(32)
        with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as stream:
            stream.write(token + "\n")
    if not re.fullmatch(r"[A-Za-z0-9_-]{24,128}", token):
        raise ValueError("The token file must contain 24–128 letters, digits, underscores, or dashes.")
    return token


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="0.0.0.0", help="listen address (default: all IPv4 interfaces)")
    parser.add_argument("--port", type=int, default=8787)
    parser.add_argument("--token-file", type=Path, default=Path(__file__).with_name("hush.token"))
    args = parser.parse_args()
    try:
        DISPLAY.read_bytes()
        token = load_token(args.token_file)
        with ThreadingHTTPServer((args.host, args.port), handler_for(token, DISPLAY)) as server:
            print(f"Nobi is listening on {args.host}:{server.server_port}", flush=True)
            print(f"Desktop token file: {args.token_file.resolve()}", flush=True)
            server.serve_forever()
    except (OSError, ValueError) as error:
        parser.exit(1, f"Nobi could not start: {error}\n")
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
