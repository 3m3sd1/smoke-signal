#!/usr/bin/env bash
set -Eeuo pipefail

fail() {
    printf 'Smoke Signal setup: %s\n' "$*" >&2
    exit 1
}

usage() {
    printf 'Usage: sudo bash %s [hostname] [--reboot]\n' "${0##*/}"
}

hostname=
reboot=false
for option in "$@"; do
    case $option in
        --reboot) reboot=true ;;
        -h|--help) usage; exit 0 ;;
        -*) usage >&2; fail "Unknown option $option." ;;
        *) [[ -z $hostname ]] || fail 'Supply only one hostname.'; hostname=$option ;;
    esac
done
hostname=${hostname:-hush.home.arpa}
hostname=${hostname,,}
label='[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?'
[[ ${#hostname} -le 253 && $hostname == *[a-z]* && $hostname =~ ^($label\.)+$label$ ]] \
    || fail 'Supply a DNS hostname such as hush.home.arpa, without a scheme or port.'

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
command -v raspi-config >/dev/null || fail 'Raspberry Pi Desktop is missing raspi-config.'
if [[ -r /usr/share/wayland-sessions/rpd-labwc.desktop ]]; then
    desktop_session=rpd-labwc
elif [[ -r /usr/share/wayland-sessions/LXDE-pi-labwc.desktop ]]; then
    desktop_session=LXDE-pi-labwc
else
    fail 'The Raspberry Pi labwc desktop session is missing.'
fi

# Avoid competing changes and keep every child command independent of terminal input.
exec 9>/run/lock/smoke-signal-setup.lock
flock -n 9 || fail 'Another Smoke Signal setup is already running.'
exec </dev/null
stage='installing Pi packages'
trap 'printf "Smoke Signal setup stopped while %s (line %s).\n" "$stage" "$LINENO" >&2' ERR
printf 'Installing Smoke Signal dependencies\n'
export DEBIAN_FRONTEND=noninteractive NEEDRESTART_MODE=l
apt-get -o APT::Update::Error-Mode=any update
apt-get -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold install \
    ca-certificates caddy chromium curl git iproute2 python3 swayidle wlr-randr wtype

stage='locating the project checkout'
as_desktop() {
    runuser -u "$desktop_user" -- "$@"
}

is_checkout() {
    [[ -f $1/pi_server.py && -f $1/display.html && -f $1/display_profile.py && -f $1/windows_apps.py ]]
}

script_path=$(readlink -f -- "${BASH_SOURCE[0]}")
script_project=$(cd -- "$(dirname -- "$script_path")/.." && pwd -P)
if is_checkout "$script_project"; then
    project=$script_project
elif is_checkout "$PWD"; then
    project=$(pwd -P)
else
    project=$desktop_home/smoke-signal
    if [[ ! -e $project && ! -L $project ]]; then
        as_desktop env GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/bin/false \
            git -c credential.helper= clone -- https://github.com/3m3sd1/smoke-signal.git "$project"
    fi
    is_checkout "$project" || fail "$project already exists but is missing the Smoke Signal source files."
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
systemd_path=${project//\\/\\\\}
systemd_path=${systemd_path//\"/\\\"}
systemd_path=${systemd_path//%/%%}
cat >"$scratch/$receiver_service" <<UNIT
$unit_marker
[Unit]
Description=Smoke Signal receiver

[Service]
User=$desktop_user
ExecStart=:/usr/bin/python3 -B "$systemd_path/pi_server.py" --host 127.0.0.1 --port 8787
Restart=on-failure
RestartSec=2
UMask=0077
NoNewPrivileges=true

[Install]
WantedBy=multi-user.target
UNIT
systemd-analyze verify "$scratch/$receiver_service"
if ! cmp -s -- "$scratch/$receiver_service" "$receiver_unit"; then
    install -m 0644 -- "$scratch/$receiver_service" "$receiver_unit"
    systemctl daemon-reload
    systemctl restart "$receiver_service"
else
    systemctl start "$receiver_service"
fi
systemctl enable "$receiver_service"

probe() {
    curl -q --noproxy '*' --silent --show-error --fail --max-time 3 "$@"
}

loopback=http://127.0.0.1:8787
for ((attempt=0; attempt<30; attempt++)); do
    if probe --output "$scratch/local.json" "$loopback/api/state" 2>/dev/null; then
        break
    fi
    sleep 1
done
systemctl is-active --quiet "$receiver_service" && [[ $(receiver_listeners) == '127.0.0.1:8787' && -s $scratch/local.json ]] \
    || fail "The receiver did not start on loopback. Inspect sudo journalctl -u $receiver_service."

stage='configuring and checking LAN HTTPS'
caddy_file=/etc/caddy/Caddyfile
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

url=http://127.0.0.1:8787
until curl -q --noproxy '*' --silent --fail --max-time 3 --output /dev/null "$url/"; do
    sleep 2
done
profile=${XDG_STATE_HOME:-"$HOME/.local/state"}/smoke-signal/chromium
mkdir -p -- "$profile"
# Only apply the cursor timeout. labwc restores the cursor on pointer input.
swayidle -C /dev/null timeout 5 'wtype -P F24 -p F24' &
# The dedicated kiosk profile starts unattended without a desktop keyring.
exec chromium --ozone-platform=wayland --kiosk --noerrdialogs --no-first-run --password-store=basic \
    --user-data-dir="$profile" "$url/"
KIOSK
sh -n "$scratch/smoke-signal-kiosk"
install -m 0755 -- "$scratch/smoke-signal-kiosk" /usr/local/bin/smoke-signal-kiosk

as_desktop python3 - "$desktop_home" <<'PY'
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.dom import minidom
from xml.parsers.expat import ExpatError


def read_config(path, default, default_mode):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        sys.exit(f"Expected a regular labwc configuration file at {path}.")
    try:
        return path.read_bytes(), stat.S_IMODE(path.stat().st_mode)
    except FileNotFoundError:
        return default, default_mode


def replace_config(path, content, mode, *, shell=False):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as staged:
        staged.write(content)
        candidate = Path(staged.name)
    try:
        if shell:
            subprocess.run(["/bin/sh", "-n", candidate], check=True)
        candidate.chmod(mode)
        candidate.replace(path)
    finally:
        candidate.unlink(missing_ok=True)


def children(parent, name):
    return [node for node in parent.childNodes
            if node.nodeType == node.ELEMENT_NODE and node.localName == name]


def append_setting(parent, tag, depth, **attributes):
    document = parent.ownerDocument
    if parent.prefix:
        tag = f"{parent.prefix}:{tag}"
    setting = document.createElementNS(parent.namespaceURI, tag)
    for key, value in attributes.items():
        setting.setAttribute(key, value)
    closing_indent = parent.lastChild
    if (closing_indent is None or closing_indent.nodeType != closing_indent.TEXT_NODE
            or closing_indent.data.strip()):
        closing_indent = document.createTextNode("\n" + "  " * (depth - 1))
        parent.appendChild(closing_indent)
    parent.insertBefore(document.createTextNode("\n" + "  " * depth), closing_indent)
    return parent.insertBefore(setting, closing_indent)


config = Path(sys.argv[1], ".config/labwc")
config.mkdir(parents=True, exist_ok=True)
rc = config / "rc.xml"
# Raspberry Pi's labwc-pi starts labwc with -m, which merges the system configuration.
old, mode = read_config(rc, b"<labwc_config />", 0o644)
try:
    document = minidom.parseString(old)
except ExpatError as error:
    sys.exit(f"Could not parse {rc}: {error}")
root = document.documentElement
if root.localName not in {"labwc_config", "openbox_config"}:
    sys.exit(f"Expected a labwc_config or openbox_config root in {rc}.")

keyboards = children(root, "keyboard")
bindings = [binding for keyboard in keyboards for binding in children(keyboard, "keybind")
            if binding.getAttribute("key").strip().casefold() == "f24"]
if bindings:
    if len(bindings) != 1 or [action.getAttribute("name").casefold()
                              for action in children(bindings[0], "action")] != ["hidecursor"]:
        sys.exit(f"F24 is already bound in {rc}. It is used for the Smoke Signal cursor timeout.")
else:
    keyboard = keyboards[-1] if keyboards else append_setting(root, "keyboard", 1)
    binding = append_setting(keyboard, "keybind", 2, key="F24")
    append_setting(binding, "action", 3, name="HideCursor")
    updated = document.toxml(encoding="UTF-8").replace(b"?>", b"?>\n", 1) + b"\n"
    replace_config(rc, updated, mode)

autostart = config / "autostart"
launch = b"/usr/local/bin/smoke-signal-kiosk &"
old, mode = read_config(autostart, b"", 0o755)

# Remove Raspberry Pi's desktop blanking command and a previous managed launch.
lines = [line for line in old.splitlines(keepends=True)
         if line.strip() != launch
         and not re.match(rb"\s*(?:/usr/bin/)?swayidle\s+.*\bwlopm\s+--off\b", line)]
index = int(bool(lines and lines[0].startswith(b"#!")))
if index and not lines[0].endswith(b"\n"):
    lines[0] += b"\n"
lines.insert(index, launch + b"\n")
content = b"".join(lines)
if old != content or not mode & stat.S_IXUSR:
    replace_config(autostart, content, mode | stat.S_IXUSR, shell=True)
PY

raspi-config nonint do_wayland W2
raspi-config nonint do_boot_behaviour B4
# LightDM writes its effective configuration to stderr.
lightdm --show-config >"$scratch/lightdm.conf" 2>&1 || {
    cat "$scratch/lightdm.conf" >&2
    fail 'Could not read the effective LightDM configuration.'
}
awk -v user="$desktop_user" -v session="$desktop_session" '
    $NF == "autologin-user=" user { found_user = 1 }
    $NF == "autologin-session=" session { found_session = 1 }
    END { exit !(found_user && found_session) }
' "$scratch/lightdm.conf" \
    && [[ $(systemctl get-default) == graphical.target ]] \
    || fail 'LightDM did not select desktop autologin with the Raspberry Pi labwc session. Check sudo lightdm --show-config.'

printf 'LAN URL: https://%s/\nPublic root certificate: %s\nDesktop token file: %s\n' "$hostname" "$root_export" "$token_file"
if $reboot; then
    printf 'Setup passed. Rebooting into the kiosk.\n'
    systemctl reboot
else
    printf 'Setup passed. Run sudo reboot to start the kiosk.\n'
fi
