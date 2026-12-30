#!/usr/bin/env bash
set -Eeuo pipefail

fail() {
    printf 'Smoke Signal setup: %s\n' "$*" >&2
    exit 1
}

usage() {
    printf 'Usage: sudo bash %s [hostname] [--latest] [--reboot]\n' "${0##*/}"
}

hostname=
latest=false
reboot=false
for option in "$@"; do
    case $option in
        --latest) latest=true ;;
        --reboot) reboot=true ;;
        -h|--help) usage; exit 0 ;;
        -*) usage >&2; fail "Unknown option $option." ;;
        *) [[ -z $hostname ]] || fail 'Supply only one hostname.'; hostname=$option ;;
    esac
done

validate_hostname() {
    hostname=${hostname,,}
    local label='[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?'
    [[ ${#hostname} -le 253 && $hostname == *[a-z]* && $hostname =~ ^($label\.)+$label$ ]] \
        || fail 'Supply a DNS hostname such as hush.home.arpa, without a scheme or port.'
}
if [[ -n $hostname ]]; then
    validate_hostname
fi

[[ $EUID == 0 && -n ${SUDO_USER:-} && $SUDO_USER != root ]] \
    || fail 'Run this script with sudo from the Raspberry Pi desktop user account.'
desktop_user=$SUDO_USER
desktop_uid=$(id -u "$desktop_user") || fail 'The sudo user does not exist.'
[[ $desktop_uid -ge 1000 && $desktop_uid -lt 65534 ]] || fail 'The sudo user must be a regular desktop account.'
desktop_home=$(getent passwd "$desktop_user" | cut -d: -f6)
[[ $desktop_home == /* && -d $desktop_home ]] || fail 'The desktop user needs an existing home directory.'

source /etc/os-release
[[ ${VERSION_CODENAME:-} == trixie && $(dpkg --print-architecture) == arm64 &&
   -r /proc/device-tree/model && $(tr -d '\000' </proc/device-tree/model) == 'Raspberry Pi '* &&
   -d /run/systemd/system && -x /etc/init.d/lightdm ]] \
    || fail 'This installer requires Raspberry Pi OS 64-bit Desktop (Debian 13 Trixie) with systemd and LightDM.'
if [[ ! -r /usr/share/wayland-sessions/rpd-labwc.desktop &&
      ! -r /usr/share/wayland-sessions/LXDE-pi-labwc.desktop ]]; then
    fail 'The Raspberry Pi labwc desktop session is missing.'
fi

# Avoid competing changes and keep every child command independent of terminal input.
exec 9>/run/lock/smoke-signal-setup.lock
flock -n 9 || fail 'Another Smoke Signal setup is already running.'
exec </dev/null
stage='installing Pi packages'
trap 'printf "Smoke Signal setup stopped while %s (line %s).\n" "$stage" "$LINENO" >&2' ERR
caddy_file=/etc/caddy/Caddyfile
if [[ -z $hostname ]]; then
    if [[ -f $caddy_file && ! -L $caddy_file ]]; then
        hostname=$(awk '
            $0 == "# BEGIN Smoke Signal" { inside = 1; next }
            $0 == "# END Smoke Signal" { inside = 0; next }
            inside && NF == 2 && $2 == "{" { print $1; exit }
        ' "$caddy_file")
    fi
    hostname=${hostname:-hush.home.arpa}
    validate_hostname
fi
printf 'Installing Smoke Signal dependencies\n'
export DEBIAN_FRONTEND=noninteractive NEEDRESTART_MODE=l
apt-get -o APT::Update::Error-Mode=any update
apt-get -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold install \
    ca-certificates caddy chromium curl git iproute2 python3 swaybg swayidle wlr-randr wtype

stage='locating the project checkout'
as_desktop() {
    runuser -u "$desktop_user" -- "$@"
}

is_checkout() {
    [[ -f $1/pi_server.py && -f $1/display.html && -f $1/display_profile.py && -f $1/windows_apps.py ]]
}

is_project() {
    is_checkout "$1" || {
        $latest && [[ -d $1 ]] &&
            as_desktop git -C "$1" cat-file -e HEAD:pi_server.py 2>/dev/null &&
            [[ -z $(as_desktop git -C "$1" rev-parse --show-prefix) ]]
    }
}

# The display needs every animation clip that its list names.
has_clips() {
    python3 -B - "$1" <<'PY'
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
if "/hush/hush.js" in (root / "display.html").read_text(encoding="utf-8"):
    clips = json.loads((root / "hush/clips.json").read_text(encoding="utf-8"))["clips"]
    files = [root / "hush" / name for name in ("hush.js", "daylight.js")]
    files += [root / "hush/packs" / f"{name}.pack" for name in clips]
    missing = [str(path) for path in files if not path.is_file() or not path.stat().st_size]
    if missing:
        sys.exit("Missing animation files: " + ", ".join(missing[:5]))
PY
}

official_repository=https://github.com/3m3sd1/smoke-signal.git
script_path=$(readlink -f -- "${BASH_SOURCE[0]}")
script_project=$(cd -- "$(dirname -- "$script_path")/.." && pwd -P)
if is_project "$script_project"; then
    project=$script_project
elif is_project "$PWD"; then
    project=$(pwd -P)
else
    project=$desktop_home/smoke-signal
    if [[ ! -e $project && ! -L $project ]]; then
        as_desktop env GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/bin/false \
            git -c credential.helper= clone --branch main -- "$official_repository" "$project"
    fi
    if $latest; then
        [[ -d $project ]] || fail "$project must be a directory for the Smoke Signal installation."
    else
        is_checkout "$project" || fail "$project already exists but is missing the Smoke Signal source files."
    fi
    project=$(cd -- "$project" && pwd -P)
fi
[[ $project != *[[:cntrl:]]* ]] || fail 'The checkout path contains a control character.'
as_desktop test -w "$project" || fail "The desktop user needs write access to $project."
token_file=$project/hush.token
if [[ -e $token_file || -L $token_file ]]; then
    [[ -f $token_file && ! -L $token_file ]] || fail 'The token path must be a regular file in the checkout.'
    as_desktop chmod 0600 -- "$token_file" || fail 'The desktop user must own the existing token file.'
fi

stage='starting the loopback receiver'
receiver_service=smoke-signal.service
receiver_unit=/etc/systemd/system/$receiver_service
unit_marker='# Managed by Smoke Signal setup'
if [[ -L $receiver_unit || ( -e $receiver_unit && ! -f $receiver_unit ) ]]; then
    fail "$receiver_unit is not a regular unit file."
fi
if [[ -f $receiver_unit ]] && ! grep -Fxq "$unit_marker" "$receiver_unit"; then
    fail "$receiver_unit already contains an unmanaged service."
fi
receiver_listeners() {
    ss -H -ltn 'sport = :8787' | awk '{print $4}'
}
if [[ -n $(receiver_listeners) ]] && { [[ ! -f $receiver_unit ]] || ! systemctl is-active --quiet "$receiver_service"; }; then
    fail 'TCP port 8787 is already in use by another receiver or service.'
fi

scratch=$(mktemp -d)
caddy_candidate=
trap 'rm -rf -- "$scratch"; if [[ -n $caddy_candidate ]]; then rm -f -- "$caddy_candidate"; fi' EXIT

# Escape systemd quoting and specifiers. The ExecStart colon disables substitution of $variables.
systemd_arg() {
    local path=${1//\\/\\\\}
    path=${path//\"/\\\"}
    printf '%s' "${path//%/%%}"
}

receiver_source=$project
if $latest; then
    stage='staging the official main branch'
    release_dir=$project/.pi-releases
    receiver_source=$release_dir/slot-a
    # Replace the inactive slot so the current service can keep serving during staging.
    if [[ -f $receiver_unit ]] && grep -Fq -- "\"$(systemd_arg "$receiver_source/pi_server.py")\"" "$receiver_unit"; then
        receiver_source=$release_dir/slot-b
    fi
    release_commit=$(as_desktop bash -s -- "$official_repository" "$release_dir" "$receiver_source" <<'RELEASE'
set -Eeuo pipefail
repository=$1
release_dir=$2
slot=$3
if [[ -L $release_dir || ( -e $release_dir && ! -d $release_dir ) ]]; then
    printf 'Expected a regular release directory at %s.\n' "$release_dir" >&2
    exit 1
fi
if [[ -L $slot || ( -e $slot && ! -f $slot/.setup-managed ) ]]; then
    printf 'Cannot replace unmanaged release slot %s.\n' "$slot" >&2
    exit 1
fi
download=$(mktemp -d)
trap 'rm -rf -- "$download"' EXIT
env GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/bin/false GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 \
    git -C "$download" clone --bare --depth=1 --single-branch --branch main -- "$repository" source
git -C "$download/source" archive -o "$download/main.tar" HEAD
mkdir -p -- "$release_dir"
rm -rf --one-file-system -- "$slot"
mkdir -- "$slot"
touch -- "$slot/.setup-managed"
# Unpack without a second full copy in /tmp, which is held in memory on Raspberry Pi OS.
git -C "$download/source" archive HEAD | tar -xf - -C "$slot"
git -C "$download/source" rev-parse --verify HEAD
RELEASE
    )
    is_checkout "$receiver_source" || fail 'The official main branch is missing the Smoke Signal receiver files.'
    printf 'Staged Smoke Signal main at %s\n' "$release_commit"
fi
has_clips "$receiver_source" || fail 'The animation files are incomplete. The running receiver was left unchanged.'

stage='starting the loopback receiver'
cat >"$scratch/$receiver_service" <<UNIT
$unit_marker
[Unit]
Description=Smoke Signal receiver

[Service]
User=$desktop_user
ExecStart=:/usr/bin/python3 -B "$(systemd_arg "$receiver_source/pi_server.py")" --host 127.0.0.1 --port 8787 --token-file "$(systemd_arg "$token_file")"
Restart=on-failure
RestartSec=2
UMask=0077
NoNewPrivileges=true

[Install]
WantedBy=multi-user.target
UNIT
systemd-analyze verify "$scratch/$receiver_service"

probe() {
    curl -q --noproxy '*' --silent --show-error --fail --max-time 3 "$@"
}

loopback=http://127.0.0.1:8787
verify_receiver() {
    local attempt
    for ((attempt=0; attempt<30; attempt++)); do
        if probe --output "$scratch/local.json" "$loopback/api/state" 2>/dev/null; then
            break
        fi
        sleep 1
    done
    systemctl is-active --quiet "$receiver_service" &&
        [[ $(receiver_listeners) == '127.0.0.1:8787' && -s $scratch/local.json ]]
}

if ! cmp -s -- "$scratch/$receiver_service" "$receiver_unit"; then
    receiver_was_active=false
    if systemctl is-active --quiet "$receiver_service"; then
        receiver_was_active=true
    fi
    if [[ -f $receiver_unit ]]; then
        cp -p -- "$receiver_unit" "$scratch/previous-receiver"
    fi
    install -m 0644 -- "$scratch/$receiver_service" "$receiver_unit"
    if ! { systemctl daemon-reload && systemctl restart "$receiver_service" && verify_receiver; }; then
        systemctl stop "$receiver_service" || true
        if [[ -f $scratch/previous-receiver ]]; then
            install -m 0644 -- "$scratch/previous-receiver" "$receiver_unit"
        else
            rm -f -- "$receiver_unit"
        fi
        systemctl daemon-reload
        if $receiver_was_active; then
            systemctl start "$receiver_service" || true
        fi
        fail "The new receiver did not start on loopback. The previous unit configuration was restored. Inspect sudo journalctl -u $receiver_service."
    fi
else
    systemctl start "$receiver_service"
    verify_receiver || fail "The receiver did not start on loopback. Inspect sudo journalctl -u $receiver_service."
fi
systemctl enable "$receiver_service"

stage='configuring and checking LAN HTTPS'
[[ -f $caddy_file && ! -L $caddy_file ]] || fail "Expected the packaged Caddy configuration at $caddy_file."
systemctl is-active --quiet caddy-api.service && fail 'The API-managed Caddy service is active. Use the packaged Caddyfile service.'

caddy_candidate=$(mktemp /etc/caddy/.smoke-signal.XXXXXX)
awk '
    $0 == "# BEGIN Smoke Signal" { if (inside || seen++) exit 1; inside = 1; next }
    $0 == "# END Smoke Signal" { if (!inside) exit 1; inside = 0; next }
    !inside {print}
    END {if (inside) exit 1}
' "$caddy_file" >"$caddy_candidate" || fail "Check the Smoke Signal section markers in $caddy_file."
if ! grep -Fxq '# BEGIN Smoke Signal' "$caddy_file"; then
    printf '\n' >>"$caddy_candidate"
fi
cat >>"$caddy_candidate" <<CADDY
# BEGIN Smoke Signal
$hostname {
    tls internal
    # The HTTP reverse proxy preserves the original Host header by default.
    reverse_proxy 127.0.0.1:8787
}
# END Smoke Signal
CADDY
chmod --reference="$caddy_file" "$caddy_candidate"
chown --reference="$caddy_file" "$caddy_candidate"
runuser -u caddy -- caddy validate --config "$caddy_candidate" --adapter caddyfile \
    || fail "Caddy rejected the proposed site. The existing $caddy_file is intact."

root_ca=/var/lib/caddy/.local/share/caddy/pki/authorities/local/root.crt
verify_https() {
    local attempt
    for ((attempt=0; attempt<15; attempt++)); do
        if [[ -s $root_ca ]] && probe --fail-early --cacert "$root_ca" --resolve "$hostname:443:127.0.0.1" \
            --output "$scratch/https.json" "https://$hostname/api/state" \
            --output /dev/null "https://$hostname/" 2>/dev/null; then
            python3 - "$scratch/local.json" "$scratch/https.json" <<'PY'
import json
import sys
from pathlib import Path

local, proxied = (json.loads(Path(path).read_text()) for path in sys.argv[1:])
if not local.get("stream") or local["stream"] != proxied.get("stream") or not isinstance(proxied.get("signals"), list):
    sys.exit("HTTPS did not return the loopback receiver's state.")
PY
            return $?
        fi
        sleep 1
    done
    return 1
}

if ! cmp -s -- "$caddy_candidate" "$caddy_file"; then
    cp -p -- "$caddy_file" "$scratch/Caddyfile"
    mv -T -- "$caddy_candidate" "$caddy_file"
    if ! { systemctl start caddy.service && systemctl reload caddy.service && verify_https; }; then
        cp -p -- "$scratch/Caddyfile" "$caddy_candidate"
        mv -T -- "$caddy_candidate" "$caddy_file"
        systemctl try-reload-or-restart caddy.service || true
        fail "Caddy HTTPS verification failed and the prior Caddyfile was restored. Inspect sudo journalctl -u caddy.service."
    fi
else
    systemctl start caddy.service
    if ! verify_https; then
        systemctl reload caddy.service && verify_https \
            || fail 'The existing Caddy site did not pass the HTTPS check. Inspect sudo journalctl -u caddy.service.'
    fi
fi
systemctl enable caddy.service
root_export=$project/hush-root.crt
as_desktop bash -c '
    set -eu
    candidate=$(mktemp "$1.XXXXXXXX")
    trap '\''rm -f -- "$candidate"'\'' EXIT
    cat >"$candidate"
    chmod 0644 "$candidate"
    mv -T -- "$candidate" "$1"
' bash "$root_export" <"$root_ca"
printf 'Verified receiver loopback and https://%s/ using the Caddy root certificate\n' "$hostname"

stage='configuring the labwc kiosk'
cat >"$scratch/smoke-signal-kiosk" <<'KIOSK'
#!/bin/sh
set -eu

# Check advertised modes on the first active HDMI output offering 1080p.
output=$(LC_ALL=C wlr-randr 2>/dev/null | awk '
    /^[^[:space:]]/ { hdmi = ( $1 ~ /^HDMI-A-[0-9]+$/ ? $1 : "" ); enabled = 0; next }
    /^[[:space:]]+Enabled: yes/ { enabled = 1; next }
    hdmi && enabled && /^[[:space:]]+1920x1080 px,/ {
        if (!candidate) candidate = hdmi
        if (hdmi == candidate && /current/) current = 1
    }
    END { if (candidate && !current) print candidate }
')
if [ -n "$output" ]; then
    wlr-randr --output "$output" --mode 1920x1080 || :
fi

swaybg -c '#000000' &
# Only apply the cursor timeout. labwc restores the cursor on pointer input.
swayidle -C /dev/null timeout 5 'wtype -P F24 -p F24' &

url=http://127.0.0.1:8787
until curl -q --noproxy '*' --silent --fail --max-time 3 --output /dev/null "$url/"; do
    sleep 2
done
profile=${XDG_STATE_HOME:-"$HOME/.local/state"}/smoke-signal/chromium
mkdir -p -- "$profile"
# Set Chromium's startup color scheme before the display's CSS can take over.
# The dedicated kiosk profile starts unattended without a desktop keyring.
exec chromium --ozone-platform=wayland --kiosk --noerrdialogs --no-first-run --password-store=basic \
    --force-dark-mode --user-data-dir="$profile" "$url/"
KIOSK
sh -n "$scratch/smoke-signal-kiosk"
install -m 0755 -- "$scratch/smoke-signal-kiosk" /usr/local/bin/smoke-signal-kiosk

install_kiosk_config() {
    local candidate=$1 destination=$2
    if [[ -L $destination || ( -e $destination && ! -f $destination ) ]]; then
        fail "$destination is not a regular configuration file."
    fi
    if [[ -f $destination ]] && ! grep -Fq 'Managed by Smoke Signal setup' "$destination"; then
        fail "$destination already contains an unmanaged configuration."
    fi
    if ! cmp -s -- "$candidate" "$destination"; then
        install -D -m 0644 -- "$candidate" "$destination"
    fi
}

# Start bare labwc with its own config directory so Pi Desktop's wallpaper,
# panel and desktop blanking cannot run in the kiosk session.
[[ -x /usr/bin/labwc ]] || fail 'The labwc compositor is missing.'
kiosk_session=smoke-signal-kiosk
cat >"$scratch/kiosk.desktop" <<'DESKTOP'
# Managed by Smoke Signal setup
[Desktop Entry]
Type=Application
Name=Smoke Signal Kiosk
Exec=/usr/bin/labwc --config-dir /etc/smoke-signal/labwc --session /usr/local/bin/smoke-signal-kiosk
TryExec=/usr/bin/labwc
DESKTOP
cat >"$scratch/kiosk.xml" <<'XML'
<!-- Managed by Smoke Signal setup -->
<labwc_config>
  <keyboard>
    <keybind key="F24"><action name="HideCursor" /></keybind>
    <keybind key="A-F4"><action name="Exit" /></keybind>
  </keyboard>
</labwc_config>
XML
install_kiosk_config "$scratch/kiosk.xml" /etc/smoke-signal/labwc/rc.xml
install_kiosk_config "$scratch/kiosk.desktop" "/usr/share/wayland-sessions/$kiosk_session.desktop"

# LightDM applies local seat settings after the distribution's [Seat:*] defaults.
cat >"$scratch/kiosk.conf" <<LIGHTDM
$unit_marker
[Seat:seat0]
autologin-user=$desktop_user
autologin-guest=false
autologin-session=$kiosk_session
autologin-user-timeout=0
autologin-in-background=false
LIGHTDM
install_kiosk_config "$scratch/kiosk.conf" /etc/lightdm/lightdm.conf.d/90-smoke-signal-kiosk.conf

# LightDM writes its effective configuration to stderr.
lightdm --show-config >"$scratch/lightdm.conf" 2>&1 || {
    cat "$scratch/lightdm.conf" >&2
    fail 'Could not read the effective LightDM configuration.'
}
awk -v user="$desktop_user" -v kiosk="$kiosk_session" '
    $NF ~ /^\[/ { local_seat = ($NF == "[Seat:seat0]"); next }
    local_seat { settings[$NF] = 1 }
    END {
        exit !(settings["autologin-user=" user] && settings["autologin-guest=false"] &&
               settings["autologin-session=" kiosk] && settings["autologin-user-timeout=0"] &&
               settings["autologin-in-background=false"])
    }
' "$scratch/lightdm.conf" \
    || fail 'LightDM did not select the Smoke Signal kiosk for automatic login. Check sudo lightdm --show-config.'

# Remove the launch line from earlier installations so normal desktop logins
# no longer launch the kiosk. Leave the user's other desktop settings alone.
as_desktop python3 - "$desktop_home" <<'PY'
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

autostart = Path(sys.argv[1], ".config/labwc/autostart")
if autostart.is_symlink() or not autostart.is_file():
    sys.exit(0)
old = autostart.read_bytes()
launch = b"/usr/local/bin/smoke-signal-kiosk &"
updated = b"".join(line for line in old.splitlines(keepends=True) if line.strip() != launch)
if old == updated:
    sys.exit(0)
with tempfile.NamedTemporaryFile(dir=autostart.parent, delete=False) as staged:
    staged.write(updated)
    candidate = Path(staged.name)
try:
    subprocess.run(["/bin/sh", "-n", candidate], check=True)
    candidate.chmod(stat.S_IMODE(autostart.stat().st_mode))
    candidate.replace(autostart)
finally:
    candidate.unlink(missing_ok=True)
PY

systemctl set-default graphical.target
[[ $(systemctl get-default) == graphical.target ]] || fail 'The Pi is not set to boot into the graphical target.'

stage='disabling the Raspberry Pi boot splashes'
python3 - /boot/firmware <<'PY'
from pathlib import Path
import re
from shutil import copymode
import sys
from tempfile import NamedTemporaryFile

boot = Path(sys.argv[1])
config_path = (boot / "config.txt").resolve(strict=True)
cmdline_path = (boot / "cmdline.txt").resolve(strict=True)
config = config_path.read_bytes()
cmdline = cmdline_path.read_bytes()


def replace_if_changed(path, old, new):
    if old == new:
        return
    candidate = None
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as staged:
            candidate = Path(staged.name)
            staged.write(new)
        copymode(path, candidate)
        candidate.replace(path)
    finally:
        if candidate is not None:
            candidate.unlink(missing_ok=True)


# A final [all] applies the firmware setting even after a model-specific filter.
newline = b"\r\n" if b"\r\n" in config else b"\n"
firmware_setting = newline.join((b"# Smoke Signal kiosk boot", b"[all]", b"disable_splash=1", b""))
if not config.endswith(firmware_setting):
    updated_config = config.rstrip(b"\r\n") + newline * 2 + firmware_setting
    replace_if_changed(config_path, config, updated_config)

# Remove the exact Plymouth splash flag while preserving quiet and other boot settings.
updated_cmdline = re.sub(rb"(?<!\S)splash(?!\S)[ \t]*", b"", cmdline)
replace_if_changed(cmdline_path, cmdline, updated_cmdline)
PY

printf 'LAN URL: https://%s/\nPublic root certificate: %s\nDesktop token file: %s\n' "$hostname" "$root_export" "$token_file"
if $reboot; then
    printf 'Setup passed. Rebooting into the kiosk.\n'
    systemctl reboot
else
    printf 'Setup passed. Run sudo reboot to start the kiosk.\n'
fi
