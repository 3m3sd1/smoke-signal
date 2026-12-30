"""Validated local input for optional Smoke Signal integrations."""

from base64 import b64decode
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
import hmac
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from queue import Empty, Full, Queue
import re
import socket
from threading import Lock, Thread
from time import monotonic


DEFAULT_PORT = 8788
MAX_BODY_BYTES = 16384
MAX_TEXT_LENGTH = 1024
MAX_NAME_LENGTH = 40
MAX_LOGO_LENGTH = 6144
QUEUE_CAPACITY = 128
MAX_CONNECTIONS = 4
IDLE_TIMEOUT = 2
REQUEST_DEADLINE = 5

_SOURCE = re.compile(r"[a-z0-9][a-z0-9._-]{0,63}")
_IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/-]{0,127}")
_TOKEN = re.compile(r"[A-Za-z0-9._~+/-]+=*")
_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
    r"(?:\.[0-9]{1,9})?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])"
)
_REQUIRED_FIELDS = {"version", "source", "event_id", "kind", "occurred_at"}
_OPTIONAL_FIELDS = {"text", "operation_id"}
_APP_FIELDS = {"name", "logo"}  # Required from version 2.
_LOGO_START = b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR\x00\x00\x00\x20\x00\x00\x00\x20"  # 32 x 32
INVALID_TEXT_CHARACTERS = re.compile(r"[\x00-\x1f\x7f-\x9f\ud800-\udfff]")
_INTERNAL_SOURCES = {"codex", "windows-focus"}
_OPERATION_KINDS = {"started", "attention", "finished", "cancelled"}
_KINDS = {"input", "activity", "reply", "celebrate"} | _OPERATION_KINDS


@dataclass(frozen=True)
class AdapterApp:
    """The name and logo an adapter gives its signals."""

    name: str
    logo: str

    @property
    def key(self):
        return sha256(f"{self.name}\n{self.logo}".encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True)
class AdapterEvent:
    source: str
    event_id: str
    kind: str
    occurred_at: datetime
    text: str | None = None
    operation_id: str | None = None
    app: AdapterApp | None = None


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError
        result[key] = value
    return result


def clean_signal_text(text):
    if not isinstance(text, str):
        return None
    text = " ".join(INVALID_TEXT_CHARACTERS.sub(" ", text).split())
    return text if any(character.isprintable() and not character.isspace() for character in text) else None


def _matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _parse_app(payload):
    name, logo = payload["name"], payload["logo"]
    if not isinstance(name, str) or not 0 < len(name) <= MAX_NAME_LENGTH or not name.isprintable() or name != name.strip():
        raise ValueError
    if not isinstance(logo, str) or len(logo) > MAX_LOGO_LENGTH:
        raise ValueError
    if not b64decode(logo, validate=True).startswith(_LOGO_START):
        raise ValueError
    return AdapterApp(name, logo)


def read_event(payload, *, built_in=False):
    """Check one event against the adapter contract. Every adapter's events pass through here."""
    if not isinstance(payload, dict) or not _REQUIRED_FIELDS <= payload.keys():
        raise ValueError
    if type(payload["version"]) is not int or payload["version"] not in (1, 2):
        raise ValueError
    app_fields = _APP_FIELDS if payload["version"] == 2 else set()
    if not app_fields <= payload.keys() or payload.keys() - (_REQUIRED_FIELDS | _OPTIONAL_FIELDS | app_fields):
        raise ValueError

    source = payload["source"]
    event_id = payload["event_id"]
    kind = payload["kind"]
    occurred_at = payload["occurred_at"]
    text = payload.get("text")
    operation_id = payload.get("operation_id")

    if not _matches(_SOURCE, source) or (source in _INTERNAL_SOURCES and not built_in):
        raise ValueError
    if not _matches(_IDENTIFIER, event_id) or not isinstance(kind, str) or kind not in _KINDS:
        raise ValueError
    if operation_id is not None or kind in _OPERATION_KINDS:
        if not _matches(_IDENTIFIER, operation_id):
            raise ValueError
    if text is not None:
        if not isinstance(text, str) or len(text) > MAX_TEXT_LENGTH:
            raise ValueError
        text.encode("utf-8")  # JSON escapes can produce unpaired surrogates.
    if not _matches(_TIMESTAMP, occurred_at):
        raise ValueError
    timestamp = datetime.fromisoformat(occurred_at.replace("Z", "+00:00"))
    timestamp.astimezone(timezone.utc)  # Reject dates outside the representable UTC range.
    app = _parse_app(payload) if app_fields else None
    return AdapterEvent(source, event_id, kind, timestamp, text, operation_id, app)


class _EventHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/events":
            self._respond(HTTPStatus.NOT_FOUND)
            return

        authorization = self.headers.get_all("Authorization", [])
        header = authorization[0] if len(authorization) == 1 else ""
        scheme, _, token = header.partition(" ")
        if scheme.lower() != "bearer" or not hmac.compare_digest(
            token.encode("iso-8859-1"), self.server.token
        ):
            self._respond(HTTPStatus.UNAUTHORIZED)
            return

        content_length = self.headers.get_all("Content-Length", [])
        if self.headers.get_all("Transfer-Encoding"):
            self._respond(HTTPStatus.BAD_REQUEST)
            return
        if not content_length:
            self._respond(HTTPStatus.LENGTH_REQUIRED)
            return
        if len(content_length) != 1 or not re.fullmatch(r"[0-9]+", content_length[0]):
            self._respond(HTTPStatus.BAD_REQUEST)
            return
        digits = content_length[0].lstrip("0")
        if len(digits) > len(str(MAX_BODY_BYTES)):
            self._respond(HTTPStatus.REQUEST_ENTITY_TOO_LARGE)
            return
        length = int(digits or "0")
        if length > MAX_BODY_BYTES:
            self._respond(HTTPStatus.REQUEST_ENTITY_TOO_LARGE)
            return
        content_type = self.headers.get_all("Content-Type", [])
        if len(content_type) != 1 or self.headers.get_content_type() != "application/json":
            self._respond(HTTPStatus.UNSUPPORTED_MEDIA_TYPE)
            return

        try:
            body = self.rfile.read(length)
        except TimeoutError:
            self._respond(HTTPStatus.REQUEST_TIMEOUT)
            return
        try:
            if len(body) != length:
                raise ValueError
            event = read_event(json.loads(body.decode("utf-8"), object_pairs_hook=_unique_object))
        except (ValueError, OverflowError, RecursionError):
            self._respond(HTTPStatus.BAD_REQUEST)
            return
        try:
            self.server.events.put_nowait(event)
        except Full:
            self._respond(HTTPStatus.SERVICE_UNAVAILABLE)
            return
        self._respond(HTTPStatus.ACCEPTED)

    def send_error(self, code, message=None, explain=None):
        if code == HTTPStatus.NOT_IMPLEMENTED:
            code = HTTPStatus.METHOD_NOT_ALLOWED
        self._respond(code)

    def log_message(self, format, *args):
        pass

    def _respond(self, status):
        self.close_connection = True
        self.send_response_only(status)
        if status == HTTPStatus.METHOD_NOT_ALLOWED:
            self.send_header("Allow", "POST")
        if status == HTTPStatus.UNAUTHORIZED:
            self.send_header("WWW-Authenticate", "Bearer")
        self.send_header("Content-Length", "0")
        self.send_header("Connection", "close")
        self.end_headers()


class _EventServer(ThreadingHTTPServer):
    allow_reuse_address = False
    daemon_threads = False
    request_queue_size = MAX_CONNECTIONS

    def __init__(self, port, token, events):
        self.token = token
        self.events = events
        self._connections = {}
        self._connections_lock = Lock()
        super().__init__(("127.0.0.1", port), _EventHandler)

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()

    def process_request(self, request, client_address):
        with self._connections_lock:
            available = len(self._connections) < MAX_CONNECTIONS
            if available:
                self._connections[request] = monotonic() + REQUEST_DEADLINE
        if not available:
            request.setblocking(False)
            try:
                request.send(b"HTTP/1.0 503 Service Unavailable\r\n"
                             b"Content-Length: 0\r\nConnection: close\r\n\r\n")
            except OSError:
                pass
            self.shutdown_request(request)
            return
        try:
            request.settimeout(IDLE_TIMEOUT)
            super().process_request(request, client_address)
        except BaseException:
            with self._connections_lock:
                self._connections.pop(request, None)
            raise

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            with self._connections_lock:
                self._connections.pop(request, None)

    def service_actions(self):
        now = monotonic()
        with self._connections_lock:
            expired = [request for request, deadline in self._connections.items() if now >= deadline]
        for request in expired:
            self._interrupt(request)

    def server_close(self):
        with self._connections_lock:
            active = tuple(self._connections)
        for request in active:
            self._interrupt(request)
        super().server_close()

    def handle_error(self, request, client_address):
        pass

    @staticmethod
    def _interrupt(request):
        try:
            request.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass


class AdapterListener:
    """Receive authenticated events while the context manager is active."""

    def __init__(self, token, port=DEFAULT_PORT):
        if not _matches(_TOKEN, token):
            raise ValueError("Invalid adapter bearer token")
        self.port = port
        self._requested_port = port
        self._token = token.encode("ascii")
        self._events = Queue(maxsize=QUEUE_CAPACITY)
        self._server = None
        self._thread = None

    def __enter__(self):
        if self._server is not None:
            raise RuntimeError("Adapter listener is already active")
        server = _EventServer(self._requested_port, self._token, self._events)
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.1}, name="adapter-listener")
        try:
            thread.start()
        except BaseException:
            server.server_close()
            raise
        self._server = server
        self._thread = thread
        self.port = server.server_port
        return self

    def __exit__(self, *exc_info):
        self._server.shutdown()
        self._server.server_close()
        self._thread.join()
        self._server = None
        self._thread = None

    def drain(self):
        events = []
        for _ in range(self._events.qsize()):
            try:
                events.append(self._events.get_nowait())
            except Empty:
                break
        return events
