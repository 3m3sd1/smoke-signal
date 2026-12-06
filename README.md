# Smoke Signal

Hush is the on-screen character for a public workstation display. A Raspberry Pi hosts the display and a Windows client publishes coarse activity over the local network. The Pi server uses Python 3.10 or newer and its standard library. The Windows executable bundles its Python and Tkinter runtime.

## Raspberry Pi

1. Copy this folder to the Pi. From inside it, run:

   ```sh
   python3 pi_server.py
   ```

2. The server creates a `hush.token` file on first launch. Copy the token to the Windows client. The default port is 8787. Use the Pi’s actual LAN IP address if its hostname does not resolve from Windows.
3. On the Pi desktop, open `http://127.0.0.1:8787/` in Chromium and press F11. For a dedicated display, use `chromium --kiosk http://127.0.0.1:8787/` from the Pi’s desktop session.

Run the server on a trusted LAN. HTTP sends the write token without encryption. The screen and its anonymous status endpoint are readable from that LAN. Keep port 8787 off the public internet.

## Windows

If you cloned the source, use the build command below to create the executable in `dist`.

1. Double-click **Smoke Signal.exe** in the `dist` folder. This build is for 64-bit Windows.
2. Enter the Pi’s LAN address and display token, then select **Connect**.
3. Leave the app running. **Follow Codex** is the default. The state picker and Input, Activity, and Reply buttons can also drive the display manually.

The app reads `%CODEX_HOME%\sessions` when configured, otherwise `%USERPROFILE%\.codex\sessions`. For a different log directory, run `& ".\dist\Smoke Signal.exe" --sessions "C:\path\to\sessions"` in PowerShell. The monitor follows appended records in Codex Desktop logs and compatible Codex CLI logs. At startup it uses record timestamps and searches backward in bounded batches for the latest turn boundary. This recovers active turns without replaying old signals.

| Local observation | Public result |
| --- | --- |
| A Codex turn starts | On a mission while the turn is active |
| A tracked turn contains a user message | Input pulse |
| A tracked Codex turn emits commentary or makes a tool call | Activity pulse, at most once every 12 seconds from Codex |
| A Codex turn completes with a reply | Reply pulse. Quest complete appears when the last active turn finishes and holds during the five-minute grace period |
| Focus settles on a different Windows app | Anonymous Activity pulse |
| Five minutes since Codex work ended | Quiet |
| Manual state selection | Selected state, including Needs a nudge |

The Windows client lists visible apps locally. Short excerpts from Codex turns travel to the configured receiver with their signals. Excerpts can contain names, paths, and other details from the conversation. The receiver’s own display can show excerpts when opened through `127.0.0.1` or `localhost`. Other browsers receive the anonymous signal categories.

When the receiver runs on the Windows PC with `python .\pi_server.py --host 127.0.0.1`, open `http://127.0.0.1:8787/` to view the live strip of monochrome app icons. A card highlights the focused app. The receiver reads visible top-level Windows apps directly on the PC, including while the desktop client is disconnected.

The live display reloads automatically when `display.html` changes. Press **R** in the display to reload it manually.

The live display uses a fixed 1920 × 1080 canvas. The 1920 × 768 Hush panel has a 5:2 aspect ratio and spans the canvas width. The matte cabinet fills the space above and below it. The browser scales the entire canvas to fit the available viewport. The Signals section shows as many complete Input and Reply entries as fit above the app icons. Activity flashes the bars next to the clock.

On the receiver’s own live display, the language button in the center of the top bar switches between Glyphy and English. Glyphy mode also briefly reveals English excerpts from time to time. Each displayed signal has text.

The Windows client records omitted signals in `%LOCALAPPDATA%\Smoke Signal\dropped-signals.log`. Each entry records when the signal was omitted, its kind, and the reason.

To rebuild the executable on Windows, install `pyinstaller==6.22.3` in a Python environment with Tkinter and run `./tools/build-desktop.ps1 -Python <path-to-python.exe>` in PowerShell. The script builds in staging, keeps the installed executable if the source changes during packaging, and skips packaging when the client inputs and verified executable match its last build.

## Network API

- `GET /` serves the Hush screen.
- `GET /api/state` returns the current public state and recent signals with receiver-generated timestamps. `signal_log` retains Input and Reply history independently of Activity. `signals_have_summaries` confirms the receiver accepted text for every listed signal.
- `POST /api/update` requires `Authorization: Bearer <token>` and `Content-Type: application/json`.
- `X-Signal-Summaries` carries a URL-safe base64 JSON object mapping signal IDs to short text excerpts. Each published signal needs a nonblank excerpt. State-only updates can omit this header. Only the receiver’s loopback display receives excerpts in its state response.
- The optional `X-Client-Telemetry` header carries a JSON object with integer `cpu` and `memory` percentages from the Windows client. The public state includes fresh readings as `telemetry`. The receiver expires readings after 30 seconds without a sample.

```json
{
  "state": "working",
  "signals": [{"id": "8ebc80b288d644cfac593fa725f3cdbc", "kind": "activity"}]
}
```

State values are `quiet`, `working`, `attention`, and `landed`. Signal kinds are `input`, `activity`, and `reply`. Use one desktop publisher per display. The client refreshes the state every ten seconds. The receiver returns to Quiet after five minutes without an update. Recent signals and the retry cache are kept in memory and reset when the receiver restarts.

The live clock and signal log use the receiver's configured time zone. The state response includes `server_time` as an ISO 8601 timestamp with a UTC offset. Each signal retains its UTC `at` timestamp and includes `local_time` formatted for the receiver.
