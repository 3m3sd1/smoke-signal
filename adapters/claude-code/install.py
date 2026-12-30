"""Turn the Claude Code adapter on or off in your personal Claude Code settings.

    python adapters/claude-code/install.py            turn on (safe to repeat)
    python adapters/claude-code/install.py --remove   turn off

Other settings and hooks stay as they are. Use --port if the Windows client listens on another adapter port.
"""

import argparse
import json
import os
from pathlib import Path
import sys

HOOK = Path(__file__).resolve().with_name("hook.py")
SETTINGS = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "settings.json"
MARK = "smoke-signal-claude-adapter"
# Event: (matcher, runs beside Claude). Tool events are frequent, so Claude does not wait for them.
EVENTS = {
    "UserPromptSubmit": (None, False),
    "PreToolUse": ("AskUserQuestion|ExitPlanMode", False),
    "PermissionRequest": (None, False),
    "Notification": ("permission_prompt", False),
    "PostToolUse": (None, True),
    "PostToolUseFailure": (None, True),
    "Stop": (None, False),
    "StopFailure": (None, False),
    "Interrupt": (None, False),
    "SessionEnd": (None, False),
}


def command(port, beside):
    # Python exits with 2 if a script is missing, and Claude Code reads 2 as "block this". The wrapper always succeeds.
    start = f"# {MARK}\nimport runpy\ntry: runpy.run_path({str(HOOK)!r}, run_name='__main__')\nexcept BaseException: pass"
    hook = {"type": "command", "command": sys.executable, "args": ["-I", "-S", "-B", "-c", start, str(port)], "timeout": 5}
    return hook | ({"async": True} if beside else {})


def is_ours(hook):
    return isinstance(hook, dict) and any(MARK in str(part) for part in hook.get("args") or [])


def without_ours(settings):
    hooks = {}
    for event, groups in (settings.get("hooks") or {}).items():
        kept = []
        for group in groups:
            rest = [hook for hook in group["hooks"] if not is_ours(hook)]
            if rest or not group["hooks"]:
                kept.append(group | {"hooks": rest})
        if kept or not groups:
            hooks[event] = kept
    result = {key: value for key, value in settings.items() if key != "hooks"}
    return result | ({"hooks": hooks} if hooks else {})


def with_ours(settings, port):
    settings = without_ours(settings)
    hooks = settings.setdefault("hooks", {})
    for event, (matcher, beside) in EVENTS.items():
        hooks.setdefault(event, []).append(({"matcher": matcher} if matcher else {}) | {"hooks": [command(port, beside)]})
    return settings


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--remove", action="store_true")
    parser.add_argument("--port", type=int, default=8788)
    args = parser.parse_args()
    # A damaged file stops here and stays untouched.
    settings = json.loads(SETTINGS.read_text(encoding="utf-8-sig")) if SETTINGS.exists() else {}
    settings = without_ours(settings) if args.remove else with_ours(settings, args.port)
    SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    staged = SETTINGS.with_name("settings.json.smoke-signal")
    staged.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    staged.replace(SETTINGS)
    print(f"Claude Code adapter {'off' if args.remove else 'on'}: {SETTINGS}")


if __name__ == "__main__":
    main()
