# Smoke Signal

Smoke Signal turns a spare monitor into a retro status display for your workstation. It features Nobi, an animated ninja character that shows when your coding agents are working, are asking for your input, or have a reply ready. From across the room, you can follow progress at a glance, and your team can get a sense of what you’re working on. It tracks Codex, Claude Code, browser activity, and PC telemetry, with adapters for adding more apps.

## Live display demo

![16:9 recording of the Smoke Signal live display and Nobi’s animations](docs/media/nobi-demo.webp)

### What Nobi does

| Status | Nobi | Shown when |
| --- | --- | --- |
| Taking a break | Rests at the desk | No agent is working |
| On a mission | Writes on a scroll | An agent is working |
| Calling reinforcements | Raises a hand | An agent needs your decision |
| Quest complete | Celebrates with a fist pump | The last active agent finishes |

After five minutes without work, Nobi nods off, and slices the odd passing fly without waking up. New work wakes him. The scene follows the receiver’s clock, with day from 7:00 and night from 19:00.

## Raspberry Pi

The Pi receiver uses Python 3.10 or newer and its standard library. The Windows client publishes updates to it.

### Unattended Pi 4 setup

Start with Raspberry Pi OS 64-bit Desktop (Debian 13 Trixie), a network connection, and a Pi user with sudo access. Open a terminal on the Pi or connect over SSH as the user you want to auto-login to the kiosk. Run this command from your home directory to download and run the installer:

```sh
installer=$(mktemp) && curl -fsSL -H 'Cache-Control: no-cache' https://raw.githubusercontent.com/3m3sd1/smoke-signal/main/tools/setup-pi.sh -o "$installer" && sudo bash "$installer" --latest --reboot
```

Use the same command for updates. It fetches the latest receiver and display from GitHub into a managed release directory inside the Smoke Signal folder, leaving any local edits in place. It reuses your display token and configured HTTPS hostname. To rename the receiver, pass the new hostname before `--reboot`. Update the Windows client at the same time. An older client still works, but its signals have no logos.

The installer uses the existing checkout or clones Smoke Signal into `~/smoke-signal`. It installs the receiver and Caddy services, disables the firmware rainbow and Raspberry Pi OS boot splashes, and enables automatic login to the kiosk session. The session shows a black background while Chromium starts. Press **Alt+F4** to return to the login screen, where you can select the normal desktop. The kiosk uses a dedicated Chromium profile without a keyring prompt and hides the pointer after five seconds of inactivity. Move the mouse to bring it back. The installer selects 1080p when an active HDMI display offers that mode. It checks the receiver and its HTTPS endpoint before rebooting. Omit `--reboot` to reboot later.

#### Get the display token and root certificate

The installer prints the paths to both files before rebooting. By default they are `~/smoke-signal/hush.token` and `~/smoke-signal/hush-root.crt` on the Pi. If you ran the installer from an existing checkout, look in that folder instead.

1. In a terminal on the Pi, or in an SSH session connected to it, run `cat ~/smoke-signal/hush.token`. Paste the value into **Display token** in the Windows client. Treat the token like a password.
2. From Windows PowerShell, copy the public root certificate from the Pi over SSH. Replace the example user and IP with your Pi login and LAN IP.

   ```powershell
   scp piuser@192.168.1.50:smoke-signal/hush-root.crt .
   certutil -user -addstore Root .\hush-root.crt
   ```

3. Point the chosen hostname to the Pi’s LAN IP using local DNS or the Windows `hosts` file. Open `https://hush.home.arpa/` (or your chosen hostname) and check that it loads without a certificate warning. Use that HTTPS address as the receiver URL in Smoke Signal and select **Connect**.

The Pi kiosk opens the local display, where English excerpts and the Windows app strip can appear. The LAN HTTPS view shows signal categories, app names and logos.

### Manual Pi setup

1. Copy this folder to the Pi. From inside it, run:

   ```sh
   python3 pi_server.py
   ```

2. The server creates a `hush.token` file on first launch. Copy the token to the Windows client. The default port is 8787. Use the Pi’s actual LAN IP address if its hostname does not resolve from Windows.
3. On the Pi desktop, open `http://127.0.0.1:8787/` in Chromium and press F11. For a dedicated display, use `chromium --kiosk http://127.0.0.1:8787/` from the Pi’s desktop session.

HTTP sends the write token and updates without encryption. For connections across the LAN, use the HTTPS setup below.

### HTTPS on the LAN

Run Caddy on the same machine as the receiver. Caddy handles HTTPS for LAN clients and forwards updates over local loopback.

1. Point a LAN hostname such as `hush.home.arpa` to the receiver’s LAN IP in local DNS. For a single Windows PC, you can add the mapping to `%SystemRoot%\System32\drivers\etc\hosts` with administrator privileges.
2. Start the receiver on loopback from the Smoke Signal folder. If you already run it as a service, apply the same bind address in that service.

   ```sh
   python3 pi_server.py --host 127.0.0.1
   ```

3. Install Caddy, then add the site below to its Caddyfile (usually `/etc/caddy/Caddyfile` on Raspberry Pi OS). Replace the example hostname with the one you configured. [Caddy installation guide](https://caddyserver.com/docs/install)

   ```caddyfile
   hush.home.arpa {
       tls internal
       reverse_proxy 127.0.0.1:8787
   }
   ```

   Validate and reload the installed Caddy service:

   ```sh
   sudo caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile
   sudo systemctl reload caddy
   ```

4. Copy Caddy’s public root certificate (`root.crt`) directly from the receiver to the client using a USB drive or an authenticated file transfer. The standard Linux Caddy service stores it at `/var/lib/caddy/.local/share/caddy/pki/authorities/local/root.crt`. On Windows, run the following command from the folder containing the certificate to add it to your account’s root certificate store. On other devices that open the display, import the same file into the browser or system root certificate store so the browser accepts the receiver’s HTTPS certificate. [Caddy certificate setup](https://caddyserver.com/docs/running) · [Windows certutil reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/certutil)

   ```powershell
   certutil -user -addstore Root .\root.crt
   ```

5. Allow inbound TCP port 443 on the receiver from your local network. Open `https://hush.home.arpa/` in the browser and confirm it loads without a certificate warning. Enter `https://hush.home.arpa` as the Windows client’s receiver URL and use the existing display token.

Keep port 8787 bound to loopback and let Caddy forward the original `Host` header. Smoke Signal uses that header to keep English excerpts and the Windows app strip on its direct loopback view. For those features on the receiver itself, open `http://127.0.0.1:8787/`. [Caddy reverse proxy defaults](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy#defaults)

## Windows

Download **Smoke Signal.exe** from the [latest release](https://github.com/3m3sd1/smoke-signal/releases/latest) and put it in a folder of its own, where it keeps its settings. It needs nothing else installed. The app is not signed, so Windows may show “Windows protected your PC”. Choose **More info**, then **Run anyway**. To build it from the source instead, use the build command below, which creates it in `dist`.

1. Double-click **Smoke Signal.exe**. This build is for 64-bit Windows.
2. Keep `http://localhost:8787` for a receiver running on this PC, or enter the address of a remote receiver. Paste the value from the receiver’s `hush.token` file into **Display token** and select **Connect**.
3. Leave the app running. **Follow Codex** is the default and also follows connected app adapters. The state picker and Input, Activity, and Reply buttons can also drive the display manually. **Celebrate** plays Nobi’s celebration with fireworks.
4. To show Claude Code, select **Connect** next to **Claude Code** once on each PC. Codex needs no setup. See [Claude Code adapter](#claude-code-adapter).

Close or minimize the window to keep Smoke Signal running in the Windows notification area. **Close** shows a message before hiding the window. Double-click the tray icon to restore the window, or right-click it for **Show** and **Exit**. To quit, choose **Exit** from the tray menu or the client window.

The client remembers the receiver URL and display token in a Git-ignored `client.json` in the workspace. Windows encrypts the saved token for the current user. The next launch fills in both fields. Select **Connect** when you’re ready.

Use the profile controls to set a username and choose an optional PNG, JPEG, WebP, or GIF avatar or logo. Click **Save profile** to show the card beside the cabinet emblem. The Windows client saves the profile in a Git-ignored `profile.json` in the workspace and publishes a small image copy with the username.

The app reads `%CODEX_HOME%\sessions` when configured, otherwise `%USERPROFILE%\.codex\sessions`. For a different log directory, run `& ".\dist\Smoke Signal.exe" --sessions "C:\path\to\sessions"` in PowerShell. The monitor follows appended records in Codex Desktop logs and compatible Codex CLI logs. At startup it uses record timestamps and searches backward in bounded batches for the latest turn boundary. This recovers active turns without replaying old signals.

| Local observation | Public result |
| --- | --- |
| A Codex turn starts | On a mission while the turn is active |
| A tracked turn contains a user message | Input pulse |
| A tracked Codex turn emits commentary or makes a tool call | Activity pulse, at most once every 12 seconds from Codex |
| A Codex turn completes with a reply | Reply pulse. Quest complete appears when the last active turn finishes and holds during the five-minute grace period |
| An app adapter reports work, a decision or a result | On a mission, Calling reinforcements or Quest complete |
| Focus settles on a different Windows app | Anonymous Activity pulse |
| Five minutes since the last work ended | Quiet |
| Manual state selection | Selected state, including Needs a nudge |

The Windows client lists visible apps locally. Short excerpts from Codex turns and app adapters travel to the configured receiver with their signals. Excerpts can contain names, paths, and other details from the conversation. The receiver’s own display can show excerpts when opened through `127.0.0.1` or `localhost`. Other browsers receive signal categories, app names and logos.

The local display shows monochrome icons for open Windows apps and highlights the focused app. When the receiver is on the Pi, the connected Windows client sends the icons and focus marker. App names, window titles, and executable paths stay on Windows. The Pi clears the strip after 30 seconds without a snapshot. When the receiver runs directly on the Windows PC with `python .\pi_server.py --host 127.0.0.1`, it can read open apps locally even while the client is disconnected.

The live display reloads automatically when `display.html` changes. Press **R** in the display to reload it manually.

The live display uses a fixed 1920 × 1080 canvas. The 1920 × 768 Nobi panel has a 5:2 aspect ratio and spans the canvas width. The matte cabinet fills the space above and below it. The browser scales the entire canvas to fit the available viewport. The Signals section shows as many complete Input and Reply entries as fit above the app icons. Each row shows the logo its adapter sent and a direction arrow. Activity flashes the bars next to the clock.

On the receiver’s own live display, the language button in the center of the top bar switches between Glyphy and English. Glyphy mode also briefly reveals English excerpts from time to time. Each displayed signal has text.

The Windows client records omitted signals in `dropped-signals.log` in the workspace. Each entry records when the signal was omitted, its kind, and the reason.

To rebuild the executable on Windows, install `pyinstaller==6.22.3` and `Pillow==13.0.0` in a Python environment with Tkinter and run `./tools/build-desktop.ps1 -Python <path-to-python.exe>` in PowerShell. The script builds in staging, keeps the installed executable if the source changes during packaging, and skips packaging when the client inputs and verified executable match its last build.

## App adapters

An app extension, command hook, or helper can send events to the Windows client. New adapters use version 2, in which every event carries the app’s name and logo. On launch, the client creates or reuses `adapter.token` in the workspace. When you select **Connect**, it starts the adapter listener on Windows loopback. Git ignores both token files.

After connecting, send `POST http://127.0.0.1:8788/events` with `Content-Type: application/json` and `Authorization: Bearer <adapter token>`. Pass `--adapter-port` or `--adapter-token-file` to override the defaults, or use `--no-adapters` to run with only Codex and Windows app switching. The client runs the [Codex adapter](adapters/codex/adapter.py) itself, so Codex needs no setup. A `202 Accepted` response means the client queued the event. Retry a `503` response with the same event ID.

```json
{
  "version": 2,
  "source": "example-editor",
  "name": "Example Editor",
  "logo": "<base64 of a 32 × 32 PNG>",
  "event_id": "build-42-finished",
  "kind": "finished",
  "operation_id": "build-42",
  "occurred_at": "2026-12-06T08:00:00Z",
  "text": "Build finished."
}
```

- `name` and `logo` are required. The display shows them beside each signal, so a new adapter needs no change to the display. Use a name of up to 40 characters and a 32 × 32 PNG of up to 6,144 base64 characters. Keep the picture in the adapter’s folder, as the [Codex](adapters/codex/logo.png), [Claude Code](adapters/claude-code/logo.png) and [browser](adapters/chromium/logos/) adapters do. The client, receiver and display have no logos of their own. A version 2 event without either gets `400 Bad Request`.
- Version 1 events, without `name` and `logo`, still work. Their signals show only an arrow. A client from before version 2 answers `400` to the new fields, so an adapter that must support it can retry as version 1.
- Choose a stable `source` for the integration and a distinct `event_id` for each event. Reuse the ID on retries. `codex` and `windows-focus` are reserved. Use a unique `operation_id` for each operation and include its real event time with a UTC offset. Replace the example timestamp when testing.
- Send `started`, then `finished` or `cancelled` with the same operation ID. Send `attention` while an operation needs a decision and `started` again when it resumes. An `activity` update with the operation ID keeps a long-running operation current. Inactive operations expire after 30 minutes.
- Use `input`, `activity`, and `reply` for standalone signals. Provide `text` for a live signal. A `finished` event can include the result text to publish a Reply. External Activity pulses share a 12-second interval.
- Send a standalone `celebrate` event to play the celebration without adding a row to Signals. It uses the normal source, event ID, and timestamp fields. A connected Codex session can trigger it by sending this event to the adapter listener.
- The client combines active operations across adapters and Codex. Manual state selection takes precedence. Adapter text uses the existing excerpt limit and the receiver’s loopback-only English display.

### Shared Celebrate skill

Click **Install Celebrate skill** in the Windows client to install `celebrate` into `~/.agents/skills`. Compatible agent apps that use this shared library can invoke the same skill. In Codex, type `$celebrate` or select it from the slash menu. Connect the Windows client before invoking it.

The installed settings point to the workspace’s adapter token file and local port. The token itself stays in the workspace. Click **Install Celebrate skill** again if you move the workspace or change the adapter port.

### Claude Code adapter

In the Windows client, select **Connect** next to **Claude Code**. Nothing else needs to be installed. The client adds a small hook program and its settings to your personal Claude Code folder (`~/.claude`) and leaves your other settings and hooks as they are. It covers Claude Code in the terminal and the Code tab of the Claude desktop app, in every project on this PC. Regular Claude chats and cloud sessions are not covered.

The line beside the button shows whether Claude Code is connected. If it says **Needs a repair**, for example after you update Smoke Signal, move its folder or change the adapter port, select **Repair**. **Disconnect** removes the hook program and its settings. Each PC needs this once.

- A message starts work and appears as Input. Tool use keeps it active. A permission prompt or question asks for attention. A finished reply lands and appears as Reply.
- Stopping or closing a chat ends its work without landing. The client keeps the working pose for its usual five minutes.
- Each chat counts separately. Work stays open while Claude's helper agents run. Background commands, such as a server, do not keep it open.
- The adapter sends up to 400 characters of your message and of Claude's reply to the local client, which shortens them further. The excerpt rules above apply.
- If the client is closed, the adapter does nothing. It never blocks or answers Claude.

### Chrome and Edge site adapter

1. Open the Smoke Signal Windows client normally and connect it to the receiver.
2. In Chrome, open `chrome://extensions`. In Edge, open `edge://extensions`. Enable **Developer mode**, choose **Load unpacked**, and select the `adapters/chromium` directory.
3. Open the extension’s options. Leave the port at `8788` unless you changed it in the client. Paste the value from the Windows workspace’s `adapter.token` file into **Adapter token**, click **Save**, and then click **Test saved connection**.
4. Visit a site or switch to a tab on a different site. The hostname appears in Signals with the browser’s logo. Navigation within the same hostname and updates in background tabs do not create new rows.
5. After updating Smoke Signal, click **Reload** on the extension.

The extension sends hostnames directly to the local Windows client. Full URLs, paths, query strings, tab titles, and page content stay in the browser. Incognito browsing is excluded. Site changes create signal rows without starting a tracked operation.

## Network API

- `GET /` serves the Nobi screen.
- `GET /hush/…` serves Nobi’s animation files from the `hush` folder beside `display.html`.
- `GET /api/state` returns the current public state and recent signals with receiver-generated timestamps. `signal_log` retains Input and Reply history independently of Activity. `signals_have_summaries` confirms the receiver accepted text for every listed signal.
- `POST /api/local-apps` accepts a snapshot of monochrome app icons and focus from the Windows client. It requires the display bearer token and a JSON body of the form `{"apps":[{"icon":null,"focused":true}]}`. An icon can be a base64-encoded 32 × 32 PNG. `GET /api/local-apps` makes the strip available to the receiver’s direct loopback display.
- `POST /api/update` requires `Authorization: Bearer <token>` and `Content-Type: application/json`.
- `X-Signal-Summaries` carries a URL-safe base64 JSON object mapping signal IDs to short text excerpts. Each published signal needs a nonblank excerpt. State-only updates can omit this header. Only the receiver’s loopback display receives excerpts in its state response.
- The optional `X-Signal-Apps` header carries a JSON object mapping signal IDs to the keys of logos sent to `/api/app-logos`. The receiver returns recognized keys as `app` on the corresponding signals, with `app_name` and `app_logo`.
- `POST /api/app-logos` accepts adapter names and logos from the Windows client before the signals that use them. It requires the display bearer token. The receiver keeps the latest 32 in memory and serves them at `GET /api/app-logos/<key>.png`. App names and logos are visible to anyone who can open the display.
- The optional `X-Signal-Effects` header maps an Activity signal ID to `celebrate` for a one-shot celebration. The receiver reports it in `signals` as kind `celebrate`.
- The optional `X-Client-Telemetry` header carries a JSON object with integer `cpu` and `memory` percentages from the Windows client. The public state includes fresh readings as `telemetry`. The receiver expires readings after 30 seconds without a sample.
- The optional `X-Display-Profile` header carries a URL-safe base64 JSON object with a `username` string and an `avatar` field. The avatar is a base64 PNG or null. The receiver exposes the configured card in `profile`. An empty username and null avatar clear the card.

```json
{
  "state": "working",
  "signals": [{"id": "8ebc80b288d644cfac593fa725f3cdbc", "kind": "activity"}]
}
```

State values are `quiet`, `working`, `attention`, and `landed`. The `POST /api/update` body accepts the signal kinds `input`, `activity`, and `reply`. Use one desktop publisher per display. The client refreshes the state every ten seconds. The receiver returns to Quiet after five minutes without an update. Recent signals and the retry cache are kept in memory and reset when the receiver restarts.

The live clock and signal log use the receiver's configured time zone. The state response includes `server_time` as an ISO 8601 timestamp with a UTC offset. Each signal retains its UTC `at` timestamp and includes `local_time` formatted for the receiver.
