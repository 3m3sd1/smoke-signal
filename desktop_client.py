"""Windows publisher for the Nobi Raspberry Pi display."""

import argparse
from base64 import b64decode, b64encode, urlsafe_b64encode
from collections import deque
from contextlib import ExitStack
from datetime import datetime, timezone
from functools import lru_cache
import json
import os
from pathlib import Path
from queue import Empty, SimpleQueue
from secrets import token_urlsafe
import sys
from tempfile import NamedTemporaryFile
from threading import Event, Thread
from time import monotonic
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener
from uuid import uuid4

from activity_adapters import DEFAULT_PORT, AdapterEvent, AdapterListener, clean_signal_text, read_event
from adapter_state import AdapterState
from adapters.codex.adapter import CodexAdapter
from celebrate_skill_installer import CelebrateInstallError, install_celebrate_skill
from claude_code_installer import ClaudeInstallError, claude_status, connect_claude, disconnect_claude
from display_profile import validate_profile
from profile_avatar import encode_avatar
from windows_apps import WindowsTelemetry, app_icon, windows_snapshot
from windows_tray import WindowsTray


QUIET_SECONDS = 5 * 60
SUMMARY_LIMIT = 120
ADAPTER_TOKEN_LIMIT = 1024
PROFILE_FILE_LIMIT = 32 * 1024
CLIENT_SETTINGS_LIMIT = 32 * 1024
DEFAULT_PI_ADDRESS = "http://localhost:8787"
APP_STRIP_LIMIT = 32
APP_STRIP_ICON_LIMIT = 6144
APP_STRIP_HEARTBEAT = 15
APP_STRIP_RETRY = 10
APP_STRIP_UNAVAILABLE_RETRY = 60
MANUAL_SIGNALS = {
    "input": "Marked an input.",
    "activity": "Marked activity.",
    "reply": "Marked a reply.",
    "celebrate": "Hush, hush, baby!",
}
DISPLAY_STATES = {
    "Follow Codex": None,
    "Quiet": "quiet",
    "Brewing": "working",
    "Needs a nudge": "attention",
    "Something landed": "landed",
}
# What the window says about the Claude Code adapter, and its button.
CLAUDE_STATES = {
    "on": ("Connected", "Disconnect"),
    "off": ("Not connected", "Connect"),
    "outdated": ("Needs a repair", "Repair"),
    "blocked": ("Hooks are turned off in your Claude Code settings", "Disconnect"),
    "missing": ("Not found on this PC", "Connect"),
    "unreadable": ("Your Claude Code settings file has a mistake in it", "Connect"),
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def update_endpoint(address):
    address = address.strip()
    if "://" not in address:
        address = "http://" + address
    parts = urlsplit(address)
    if (
        parts.scheme not in {"http", "https"} or not parts.hostname
        or parts.username or parts.password or parts.query or parts.fragment
        or parts.path not in {"", "/"} or any(char.isspace() for char in address)
    ):
        raise ValueError("Enter a Pi address such as http://raspberrypi.local:8787.")
    return address.rstrip("/") + "/api/update"


def workspace_root():
    if getattr(sys, "frozen", False):
        folder = Path(sys.executable).absolute().parent
        return folder.parent if folder.name.lower() == "dist" else folder
    return Path(__file__).absolute().parent


def profile_json(profile):
    return json.dumps(profile, ensure_ascii=False, separators=(",", ":"))


def read_profile(path):
    try:
        with path.open("rb") as profile_file:
            data = profile_file.read(PROFILE_FILE_LIMIT + 1)
    except FileNotFoundError:
        return None
    if len(data) > PROFILE_FILE_LIMIT:
        raise ValueError("Profile file is too large.")
    return validate_profile(json.loads(data))


def write_workspace_file(path, text, prefix):
    temporary_path = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                prefix=prefix, delete=False) as staging:
            temporary_path = Path(staging.name)
            staging.write(text + "\n")
        temporary_path.replace(path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def save_profile(path, profile):
    profile = validate_profile(profile)
    write_workspace_file(path, profile_json(profile), ".profile-")
    return profile


def protect_client_token(data, *, decrypt=False):
    if os.name != "nt":
        raise OSError("Windows data protection is unavailable.")
    import ctypes as c
    from ctypes import wintypes as w

    class DataBlob(c.Structure):
        _fields_ = [("size", w.DWORD), ("data", c.c_void_p)]

    crypt = c.WinDLL("crypt32", use_last_error=True)
    transform = crypt.CryptUnprotectData if decrypt else crypt.CryptProtectData
    transform.argtypes = [c.POINTER(DataBlob), c.c_void_p, c.c_void_p, c.c_void_p,
                          c.c_void_p, w.DWORD, c.POINTER(DataBlob)]
    transform.restype = w.BOOL
    free = c.WinDLL("kernel32").LocalFree
    free.argtypes = [c.c_void_p]
    free.restype = c.c_void_p

    source = DataBlob(len(data), c.cast(data, c.c_void_p))
    result = DataBlob()
    # Forbid UI and retain DPAPI's default Windows user scope.
    if not transform(c.byref(source), None, None, None, None, 0x01, c.byref(result)):
        raise c.WinError(c.get_last_error())
    try:
        return c.string_at(result.data, result.size)
    finally:
        if decrypt:
            c.memset(result.data, 0, result.size)
        free(result.data)


def read_client_settings(path):
    try:
        with path.open("rb") as stream:
            data = stream.read(CLIENT_SETTINGS_LIMIT + 1)
        if len(data) > CLIENT_SETTINGS_LIMIT:
            raise ValueError
        settings = json.loads(data)
        if not isinstance(settings, dict) or not isinstance(settings.get("address"), str):
            raise ValueError
        address = settings["address"]
        address.encode("utf-8")  # Ensure the saved value can be passed to Tk.
    except FileNotFoundError:
        return DEFAULT_PI_ADDRESS, "", None
    except (OSError, ValueError, RecursionError):
        return DEFAULT_PI_ADDRESS, "", "Could not load the saved connection settings."

    try:
        encrypted = settings["display_token_dpapi"]
        if encrypted is None:
            token = ""
        elif isinstance(encrypted, str) and encrypted:
            token = protect_client_token(b64decode(encrypted, validate=True), decrypt=True).decode("utf-8")
        else:
            raise ValueError
    except (AttributeError, KeyError, OSError, ValueError):
        return address, "", "Could not load the saved display token. Enter it again to connect."
    return address, token, None


def save_client_settings(path, address, token):
    encrypted = b64encode(protect_client_token(token.encode("utf-8"))).decode("ascii") if token else None
    text = json.dumps({"address": address, "display_token_dpapi": encrypted})
    if len(text) + 2 > CLIENT_SETTINGS_LIMIT:  # Allow for the Windows line ending.
        raise ValueError
    write_workspace_file(path, text, ".client-")


def create_adapter_token_file(path):
    temporary_path = None
    try:
        with NamedTemporaryFile(mode="w", encoding="ascii", dir=path.parent,
                                prefix=".adapter-token-", delete=False) as staging:
            temporary_path = Path(staging.name)
            staging.write(token_urlsafe(32) + "\n")
        try:
            # Windows rename fails if the destination exists. A hard link offers
            # the same no-replace guarantee on systems where rename overwrites.
            if os.name == "nt":
                temporary_path.rename(path)
            else:
                os.link(temporary_path, path)
        except FileExistsError:
            pass
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def read_adapter_token(path):
    # Allow a UTF-8 BOM and CRLF in addition to the maximum ASCII token length.
    byte_limit = ADAPTER_TOKEN_LIMIT + 5
    with path.open("rb") as token_file:
        data = token_file.read(byte_limit + 1)
    if len(data) > byte_limit:
        raise ValueError
    token = data.decode("utf-8-sig").strip()
    if len(token) > ADAPTER_TOKEN_LIMIT:
        raise ValueError
    AdapterListener(token)  # Reuse the listener's bearer-token validation.
    return token


def adapter_token_path(args, workspace):
    return args.adapter_token_file or workspace / "adapter.token"


def prepare_adapter(args, workspace):
    if args.no_adapters:
        return None, None
    path = adapter_token_path(args, workspace)
    try:
        try:
            return read_adapter_token(path), None
        except FileNotFoundError:
            if args.adapter_token_file is not None:
                raise
            create_adapter_token_file(path)
            return read_adapter_token(path), None
    except OSError:
        return None, "Adapters unavailable. Could not read or create the adapter token file."
    except ValueError:
        return None, "Adapters unavailable. The adapter token file contains an invalid bearer token."


@lru_cache(maxsize=128)
def app_strip_icon(path):
    try:
        icon = app_icon(path)
    except OSError:
        return None
    return icon.decode("ascii") if icon and len(icon) <= APP_STRIP_ICON_LIMIT else None


class Publisher:
    def __init__(self, endpoint, token, workspace=None, adapter_token=None):
        self.endpoint = endpoint
        self.app_strip_endpoint = endpoint.removesuffix("/update") + "/local-apps"
        self.app_logos_endpoint = endpoint.removesuffix("/update") + "/app-logos"
        self.next_app_logos_attempt = 0
        self.token = token
        self.opener = build_opener(ProxyHandler({}), NoRedirect())
        self.pending = deque(maxlen=48)
        self.last_state = None
        self.profile_header = None
        self.last_profile_header = None
        self.next_attempt = 0
        self.last_app_strip = None
        self.last_app_strip_at = float("-inf")
        self.next_app_strip_attempt = 0
        self.dropped_signals_log = (workspace or workspace_root()) / "dropped-signals.log"
        self.private_tokens = tuple(secret for secret in (token, adapter_token) if secret)

    def set_profile(self, profile):
        self.profile_header = urlsafe_b64encode(profile_json(profile).encode("utf-8")).decode("ascii")

    def pulse(self, kind, summary=None, app=None):
        summary = clean_signal_text(summary)
        if kind == "celebrate" and not summary:
            summary = MANUAL_SIGNALS[kind]
        for secret in self.private_tokens:
            if summary and secret in summary:
                replacement = " " if secret in "[redacted]" else "[redacted]"
                summary = clean_signal_text(summary.replace(secret, replacement))
        if summary and len(summary) > SUMMARY_LIMIT:
            summary = clean_signal_text(summary[:SUMMARY_LIMIT])
        if not summary or any(secret in summary for secret in self.private_tokens):
            self.log_dropped_signal(kind)
            return
        if app is not None and any(secret in app.name for secret in self.private_tokens):
            app = None
        self.pending.append((uuid4().hex, kind, summary, app))

    def log_dropped_signal(self, kind):
        stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        kind = kind if kind in MANUAL_SIGNALS else "unknown"
        try:
            self.dropped_signals_log.parent.mkdir(parents=True, exist_ok=True)
            with self.dropped_signals_log.open("a", encoding="utf-8") as log:
                log.write(f"{stamp} {kind} no_text\n")
        except OSError:
            pass

    def send_app_logos(self, apps, now):
        """Give the receiver each logo before the signals that use it. Older receivers do without."""
        if not apps or now < self.next_app_logos_attempt:
            return
        payload = {"apps": {app.key: {"name": app.name, "logo": app.logo} for app in apps}}
        headers = {"Authorization": "Bearer " + self.token, "Content-Type": "application/json"}
        request = Request(self.app_logos_endpoint, json.dumps(payload, separators=(",", ":")).encode(), headers)
        try:
            with self.opener.open(request, timeout=0.75):
                pass
        except HTTPError as error:
            error.close()
            self.next_app_logos_attempt = now + (APP_STRIP_UNAVAILABLE_RETRY if error.code == 404 else APP_STRIP_RETRY)
        except (OSError, ValueError):
            pass  # The update itself reports a lost connection and keeps the signals.

    def send(self, state, now, telemetry=None):
        if now < self.next_attempt:
            return None
        if not self.pending and state == self.last_state and self.profile_header == self.last_profile_header:
            return None

        batch = list(self.pending)[:16]
        # Older receivers can still accept the batch and display an activity pulse.
        signals = [
            {"id": signal_id, "kind": "activity" if kind == "celebrate" else kind}
            for signal_id, kind, _, _ in batch
        ]
        summaries = {signal_id: summary for signal_id, _, summary, _ in batch}
        apps = {signal_id: app for signal_id, _, _, app in batch if app}
        self.send_app_logos(set(apps.values()), now)
        apps = {signal_id: app.key for signal_id, app in apps.items()}
        effects = {signal_id: kind for signal_id, kind, _, _ in batch if kind == "celebrate"}
        headers = {"Authorization": "Bearer " + self.token, "Content-Type": "application/json"}
        if self.profile_header is not None:
            headers["X-Display-Profile"] = self.profile_header
        if telemetry:
            headers["X-Client-Telemetry"] = json.dumps(telemetry, separators=(",", ":"))
        if summaries:
            content = json.dumps(summaries, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            headers["X-Signal-Summaries"] = urlsafe_b64encode(content).decode("ascii")
        if apps:
            headers["X-Signal-Apps"] = json.dumps(apps, separators=(",", ":"))
        if effects:
            headers["X-Signal-Effects"] = json.dumps(effects, separators=(",", ":"))
        request = Request(
            self.endpoint, json.dumps({"state": state, "signals": signals}).encode(), headers,
        )
        try:
            with self.opener.open(request, timeout=2):
                pass
        except HTTPError as error:
            self.next_attempt = now + 4
            if error.code == 401:
                return "Token rejected. Check the token from the Pi."
            return f"Pi returned HTTP {error.code}. Retrying."
        except (OSError, URLError, ValueError):
            self.next_attempt = now + 4
            return "Pi unreachable. Retrying."
        for _ in batch:
            self.pending.popleft()
        self.last_state = state
        self.last_profile_header = self.profile_header
        return "Connected"

    def send_app_strip(self, focused, apps, now):
        if now < self.next_app_strip_attempt:
            return

        visible = apps[:APP_STRIP_LIMIT]
        for app in apps[APP_STRIP_LIMIT:]:
            if app[0] == focused:
                visible = visible[:-1] + (app,)
                break
        strip = tuple((path, name == focused) for name, path in visible)
        if strip == self.last_app_strip and now - self.last_app_strip_at < APP_STRIP_HEARTBEAT:
            return

        payload = {"apps": [{"icon": app_strip_icon(path), "focused": active} for path, active in strip]}
        headers = {"Authorization": "Bearer " + self.token, "Content-Type": "application/json"}
        # At most 32 base64 icons of 6144 characters plus compact JSON fit within 200 KiB.
        request = Request(self.app_strip_endpoint, json.dumps(payload, separators=(",", ":")).encode(), headers)
        try:
            with self.opener.open(request, timeout=0.75):
                pass
        except HTTPError as error:
            error.close()
            delay = APP_STRIP_UNAVAILABLE_RETRY if error.code == 404 else APP_STRIP_RETRY
            self.next_app_strip_attempt = now + delay
        except (OSError, ValueError):
            self.next_app_strip_attempt = now + APP_STRIP_RETRY
        else:
            self.last_app_strip = strip
            self.last_app_strip_at = now


def monitor(endpoint, token, folder, stop, commands, updates, adapter_token=None,
            adapter_port=DEFAULT_PORT, *, workspace=None, adapter_warning=None):
    codex = CodexAdapter(folder)
    adapter_state = AdapterState(quiet_seconds=QUIET_SECONDS)
    publisher = Publisher(endpoint, token, workspace, adapter_token)
    last_heartbeat = float("-inf")
    override = None
    previous_focus = stable_focus = ""
    focus_ticks = 0
    status = "Connecting"
    with ExitStack() as resources:
        listener = None
        if adapter_token is not None and adapter_token == token:
            adapter_warning = "Adapters unavailable. Use a separate adapter token."
        elif adapter_token is not None:
            try:
                listener = resources.enter_context(AdapterListener(adapter_token, adapter_port))
            except OSError:
                adapter_warning = f"Could not listen for adapters on 127.0.0.1:{adapter_port}."
            except ValueError:
                adapter_warning = "Adapters unavailable. The adapter token file contains an invalid bearer token."
        telemetry = resources.enter_context(WindowsTelemetry())
        sampled = {}
        while not stop.is_set():
            try:
                while True:
                    action, value = commands.get_nowait()
                    if action == "state":
                        override = value
                    elif action == "profile":
                        publisher.set_profile(value)
                    else:
                        publisher.pulse(value, MANUAL_SIGNALS[value])
            except Empty:
                pass
            events = listener.drain() if listener is not None else []
            observed_at = datetime.now(timezone.utc)
            active_app, apps = windows_snapshot(include_paths=True)
            if active_app == previous_focus:
                focus_ticks += 1
            else:
                previous_focus, focus_ticks = active_app, 1
            if focus_ticks == 2 and active_app and active_app != "Nobi Desktop":
                if stable_focus and active_app != stable_focus:
                    events.append(AdapterEvent("windows-focus", uuid4().hex, "activity",
                                               observed_at, "Switched apps."))
                stable_focus = active_app
            now = monotonic()
            codex_state, active_turns, codex_events = codex.poll(now)
            events.extend(read_event(event, built_in=True) for event in codex_events)
            state, adapter_operations, pulses = adapter_state.poll(now, codex_state, active_turns, events)
            for kind, text, app in pulses:
                publisher.pulse(kind, text, app)
            state = override or state
            if now - last_heartbeat >= 10:
                sampled = telemetry.sample()
                publisher.last_state = None
                last_heartbeat = now
            status = publisher.send(state, now, sampled) or status
            connection = f"{status} · {adapter_warning}" if adapter_warning else status
            app_names = tuple(name for name, _ in apps)
            updates.put((connection, state, active_turns, active_app, app_names, folder.is_dir(),
                         adapter_operations if listener is not None else None))
            if status == "Connected":
                publisher.send_app_strip(active_app, apps, now)
            stop.wait(1)


def parse_options(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    default_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    parser.add_argument("--sessions", type=Path, default=default_home / "sessions")
    adapters = parser.add_mutually_exclusive_group()
    adapters.add_argument("--adapter-token-file", type=Path,
                          help="read this bearer token file instead of workspace adapter.token")
    adapters.add_argument("--no-adapters", action="store_true", help="skip adapter token setup and listening")
    parser.add_argument("--adapter-port", type=int, default=DEFAULT_PORT,
                        help="local adapter listener port (default: %(default)s)")
    args = parser.parse_args(argv)
    if not 1 <= args.adapter_port <= 65535:
        parser.error("--adapter-port must be between 1 and 65535")
    return args


def main():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    args = parse_options()
    workspace = workspace_root()
    adapter_token, adapter_warning = prepare_adapter(args, workspace)
    disconnected_status = f"Disconnected · {adapter_warning}" if adapter_warning else "Disconnected"
    client_settings_path = workspace / "client.json"
    saved_address, saved_token, client_settings_warning = read_client_settings(client_settings_path)
    last_saved_connection = (saved_address, saved_token)
    profile_path = workspace / "profile.json"
    profile_warning = None
    try:
        saved_profile = read_profile(profile_path)
    except (OSError, ValueError):
        saved_profile = None
        profile_warning = "Could not load the saved profile."
    draft_avatar = saved_profile["avatar"] if saved_profile is not None else None

    root = tk.Tk()
    root.title("Smoke Signal · Nobi Desktop")
    icon_path = Path(__file__).with_name("assets") / "smoke-signal.ico"
    if os.name == "nt":
        root.iconbitmap(default=str(icon_path))
    root.minsize(480, 450)
    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    frame.columnconfigure(1, weight=1)

    address = tk.StringVar(value=saved_address)
    token = tk.StringVar(value=saved_token)
    username = tk.StringVar(value=saved_profile["username"] if saved_profile is not None else "")
    profile_status = tk.StringVar(value=profile_warning or ("Avatar saved" if draft_avatar else "No avatar"))
    mode = tk.StringVar(value="Follow Codex")
    status = tk.StringVar(value=disconnected_status)
    state_text = tk.StringVar(value="—")
    active_text = tk.StringVar(value="—")

    fields = []
    for row, (label, variable, masked) in enumerate([
        ("Pi address", address, False), ("Display token", token, True),
    ]):
        ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", pady=4)
        field = ttk.Entry(frame, textvariable=variable, show="•" if masked else "")
        field.grid(row=row, column=1, sticky="ew", padx=(12, 0), pady=4)
        fields.append(field)

    ttk.Label(frame, text="Public username").grid(row=3, column=0, sticky="w", pady=4)
    ttk.Entry(frame, textvariable=username).grid(row=3, column=1, sticky="ew", padx=(12, 0), pady=4)
    ttk.Label(frame, text="Public avatar").grid(row=4, column=0, sticky="w", pady=4)
    profile_buttons = ttk.Frame(frame)
    profile_buttons.grid(row=4, column=1, sticky="w", padx=(12, 0), pady=4)
    ttk.Label(frame, textvariable=profile_status).grid(row=5, column=1, sticky="w", padx=(12, 0))

    ttk.Label(frame, text="Public state").grid(row=6, column=0, sticky="w", pady=4)
    mode_box = ttk.Combobox(frame, textvariable=mode, values=list(DISPLAY_STATES), state="readonly")
    mode_box.grid(row=6, column=1, sticky="ew", padx=(12, 0), pady=4)
    ttk.Label(frame, textvariable=state_text).grid(row=7, column=1, sticky="w", padx=(12, 0))
    ttk.Label(frame, text="Active app (local)").grid(row=9, column=0, sticky="w", pady=4)
    ttk.Label(frame, textvariable=active_text).grid(row=9, column=1, sticky="w", padx=(12, 0))
    ttk.Label(frame, text="Open apps (local)").grid(row=10, column=0, sticky="nw", pady=4)
    app_list = tk.Listbox(frame, height=5, exportselection=False)
    app_list.grid(row=10, column=1, sticky="nsew", padx=(12, 0), pady=4)
    frame.rowconfigure(10, weight=1)
    ttk.Label(frame, text="Claude Code").grid(row=11, column=0, sticky="w", pady=4)
    claude_row = ttk.Frame(frame)
    claude_row.grid(row=11, column=1, sticky="w", padx=(12, 0), pady=4)
    ttk.Label(frame, textvariable=status, wraplength=450).grid(row=12, columnspan=2, sticky="w", pady=(8, 0))
    settings_notice = ttk.Label(frame, wraplength=450)

    def show_settings_notice(warning):
        if warning:
            settings_notice.config(text=warning)
            settings_notice.grid(row=13, columnspan=2, sticky="w", pady=(4, 0))
        else:
            settings_notice.grid_remove()

    show_settings_notice(client_settings_warning)

    buttons = ttk.Frame(frame)
    buttons.grid(row=8, column=1, sticky="w", padx=(12, 0), pady=4)
    commands, updates = SimpleQueue(), SimpleQueue()
    worker = stop = None
    listed_apps = ()

    def remember_connection():
        nonlocal last_saved_connection, client_settings_warning
        current = (address.get(), token.get())
        if current == last_saved_connection:
            show_settings_notice(client_settings_warning)
            return None
        try:
            save_client_settings(client_settings_path, *current)
        except (AttributeError, OSError, ValueError):
            warning = "Could not save the connection settings in the Smoke Signal folder."
            show_settings_notice(warning)
            return warning
        last_saved_connection = current
        client_settings_warning = None
        show_settings_notice(None)
        return None

    def connect():
        nonlocal worker, stop, commands, updates
        if worker and worker.is_alive():
            stop.set()
            status.set("Disconnecting")
            return
        remember_connection()
        try:
            endpoint = update_endpoint(address.get())
            display_token = token.get().strip()
            if not display_token:
                raise ValueError("Enter the display token from the Pi.")
        except ValueError as error:
            messagebox.showerror("Nobi Desktop", str(error), parent=root)
            return
        commands, updates = SimpleQueue(), SimpleQueue()
        commands.put(("state", DISPLAY_STATES[mode.get()]))
        if saved_profile is not None:
            commands.put(("profile", saved_profile))
        stop = Event()
        worker = Thread(
            target=monitor,
            args=(endpoint, display_token, args.sessions, stop, commands, updates,
                  adapter_token, args.adapter_port),
            kwargs={"workspace": workspace, "adapter_warning": adapter_warning},
            daemon=True,
        )
        worker.start()
        status.set("Connecting")
        connect_button.config(text="Disconnect")
        for field in fields:
            field.config(state="disabled")
        for button in pulse_buttons:
            button.config(state="normal")

    def install_celebrate():
        try:
            if args.no_adapters:
                raise CelebrateInstallError("Start Smoke Signal with adapters enabled to install the Celebrate skill.")
            if adapter_warning:
                raise CelebrateInstallError(adapter_warning + " Fix the adapter token file and restart Smoke Signal.")
            result = install_celebrate_skill(adapter_token_path(args, workspace), args.adapter_port)
        except CelebrateInstallError as error:
            messagebox.showerror("Celebrate skill", str(error), parent=root)
            return
        message = {
            "installed": "Installed Celebrate in your shared skills library.",
            "up-to-date": "Celebrate is already installed with these adapter settings.",
            "updated": "Updated the installed Celebrate skill’s adapter settings.",
        }[result]
        messagebox.showinfo("Celebrate skill", message, parent=root)

    def show_claude():
        """Look again now and then, because Claude Code or another program can change the settings too."""
        nonlocal claude_state
        claude_state = claude_status(adapter_token_path(args, workspace), args.adapter_port)
        text, action = CLAUDE_STATES[claude_state]
        claude_text.set(text)
        claude_button.config(text=action)

    def watch_claude():
        show_claude()
        root.after(3000, watch_claude)

    def change_claude():
        show_claude()
        try:
            if claude_state in ("on", "blocked"):
                disconnect_claude()
            elif args.no_adapters:
                raise ClaudeInstallError("Start Smoke Signal with adapters enabled to connect Claude Code.")
            elif adapter_warning:
                raise ClaudeInstallError(adapter_warning + " Fix the adapter token file and restart Smoke Signal.")
            else:
                connect_claude(adapter_token_path(args, workspace), args.adapter_port)
        except ClaudeInstallError as error:
            messagebox.showerror("Claude Code", str(error), parent=root)
        show_claude()

    def choose_avatar():
        nonlocal draft_avatar
        selected = filedialog.askopenfilename(
            parent=root, title="Choose a public avatar",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.gif"), ("All files", "*")],
        )
        if not selected:
            return
        try:
            draft_avatar = encode_avatar(Path(selected))
        except ValueError as error:
            messagebox.showerror("Public avatar", str(error), parent=root)
            return
        remove_avatar_button.config(state="normal")
        profile_status.set("Avatar selected. Save profile to apply.")

    def remove_avatar():
        nonlocal draft_avatar
        draft_avatar = None
        remove_avatar_button.config(state="disabled")
        profile_status.set("Avatar removed. Save profile to apply.")

    def apply_profile():
        nonlocal saved_profile
        try:
            saved_profile = save_profile(profile_path, {"username": username.get(), "avatar": draft_avatar})
        except ValueError as error:
            messagebox.showerror("Public profile", str(error), parent=root)
            return
        except OSError:
            messagebox.showerror("Public profile", "Could not save the profile in the Smoke Signal folder.",
                                 parent=root)
            return
        username.set(saved_profile["username"])
        profile_status.set("Profile saved with avatar" if draft_avatar else "Profile saved")
        if worker and worker.is_alive():
            commands.put(("profile", saved_profile))

    ttk.Button(profile_buttons, text="Choose avatar…", command=choose_avatar).pack(side="left", padx=(0, 4))
    remove_avatar_button = ttk.Button(profile_buttons, text="Remove", command=remove_avatar)
    remove_avatar_button.pack(side="left", padx=(0, 4))
    remove_avatar_button.config(state="normal" if draft_avatar else "disabled")
    ttk.Button(profile_buttons, text="Save profile", command=apply_profile).pack(side="left")

    connection_buttons = ttk.Frame(frame)
    connection_buttons.grid(row=2, column=1, sticky="w", padx=(12, 0), pady=(4, 9))
    connect_button = ttk.Button(connection_buttons, text="Connect", command=connect)
    connect_button.pack(side="left", padx=(0, 8))
    ttk.Button(connection_buttons, text="Install Celebrate skill", command=install_celebrate).pack(side="left")
    claude_state = None
    claude_text = tk.StringVar()
    claude_button = ttk.Button(claude_row, command=change_claude)
    claude_button.pack(side="left", padx=(0, 8))
    ttk.Label(claude_row, textvariable=claude_text).pack(side="left")
    pulse_buttons = []
    for kind in MANUAL_SIGNALS:
        button = ttk.Button(buttons, text=kind.title(), command=lambda value=kind: commands.put(("signal", value)))
        button.pack(side="left", padx=(0, 4))
        button.config(state="disabled")
        pulse_buttons.append(button)
    mode_box.bind("<<ComboboxSelected>>", lambda _: commands.put(("state", DISPLAY_STATES[mode.get()])))

    def refresh():
        nonlocal worker, listed_apps
        snapshot = None
        try:
            while True:
                snapshot = updates.get_nowait()
        except Empty:
            pass
        if snapshot:
            connection, state, turns, active_app, apps, folder_found, adapter_operations = snapshot
            state_label = next(label for label, value in DISPLAY_STATES.items() if value == state)
            active_label = (f"{turns} Codex · {adapter_operations} adapter active"
                            if adapter_operations is not None else f"{turns} active Codex turn(s)")
            state_text.set(f"{state_label} · {active_label}")
            active_text.set(active_app or "—")
            status.set(connection + ("" if folder_found else " · Codex session folder unavailable"))
            if apps != listed_apps:
                app_list.delete(0, tk.END)
                if apps:
                    app_list.insert(tk.END, *apps)
                listed_apps = apps
        if worker and not worker.is_alive():
            status.set(disconnected_status if stop.is_set() else "Publisher stopped")
            connect_button.config(text="Connect")
            for field in fields:
                field.config(state="normal")
            for button in pulse_buttons:
                button.config(state="disabled")
            worker = None
        root.after(250, refresh)

    tray = None

    def exit_app():
        warning = remember_connection()
        if stop:
            stop.set()
        if tray:
            tray.close()
        if warning:
            if root.state() == "withdrawn":
                root.deiconify()
            messagebox.showwarning("Nobi Desktop", warning, parent=root)
        root.destroy()

    def close_to_tray():
        remember_connection()
        def explain_tray():
            messagebox.showinfo("Smoke Signal", "Smoke Signal will keep running in the tray. Use Exit to quit.",
                                parent=root)

        if tray is None or not tray.hide(before_hide=explain_tray):
            messagebox.showinfo("Smoke Signal", "Smoke Signal will keep running in the taskbar. Use Exit to quit.",
                                parent=root)
            root.iconify()

    ttk.Button(connection_buttons, text="Exit", command=exit_app).pack(side="left", padx=(8, 0))
    root.protocol("WM_DELETE_WINDOW", close_to_tray)
    if os.name == "nt":
        try:
            tray = WindowsTray(root, icon_path, exit_app)
        except (AttributeError, OSError, tk.TclError):
            pass  # Keep ordinary taskbar minimization if the tray is unavailable.
    refresh()
    watch_claude()
    try:
        root.mainloop()
    finally:
        if tray:
            tray.close()


if __name__ == "__main__":
    main()
