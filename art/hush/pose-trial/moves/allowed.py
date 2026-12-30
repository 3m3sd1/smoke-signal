"""Check a technical screen against the fast-arm frames the user allowed in the number sheet. The shared screen is not changed.

allowed.py SCREEN.json SCENE.blend SHEET.json
Anything passes only if it is a left-arm speed or acceleration finding, inside an allowed window and under that window's turn per frame.
With "none" in the sheet's limits, the user removed the speed limits for that move: every speed and acceleration finding passes.
Every other finding still blocks. The screen itself must be current for this scene.
"""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from body_checks.screen import validate_screen

FPS = 30


def check(screen, scene, sheet):
    data = validate_screen(screen, scene, diagnostic=True)       # still refuses a stale or edited screen
    limits = json.loads(Path(sheet).read_text(encoding='utf8'))['limits']
    windows = limits.get('fast', [])
    blocked, passed = [], []
    for x in data['findings']:
        first = x.get('first', x.get('previous', x['frame']))
        ok = False
        if x['kind'] in ('angular speed', 'angular acceleration') and LEFT(x['metric']):
            peak = max(abs(x.get('from_deg_s', 0)), abs(x.get('to_deg_s', 0)), x['value'] if x['kind'] == 'angular speed' else 0) / FPS
            ok = any(w['frames'][0] <= x['frame'] <= w['frames'][1] and first >= w['frames'][0] - 2 and peak < w['turn_per_frame'] for w in windows)
        if limits.get('none') and x['kind'] in ('angular speed', 'angular acceleration'):
            ok = True                            # the user removed the speed limits for this move
        (passed if ok else blocked).append(x)
    return passed, blocked


def LEFT(metric):
    return '.L' in metric and any(k in metric for k in ('Shoulder', 'Elbow', 'Hand', 'Wrist', 'Forearm', 'Upper', 'Bend', 'arm.L'))


def show(x):
    return f"{x['kind']} {x['metric']} at {x['frame']}: {x['value'] / FPS:.1f} a frame" if 'angular speed' == x['kind'] else f"{x['kind']} {x['metric']} at {x['frame']}: {x['value']:.0f} (limit {x['limit']:.0f})"


if __name__ == '__main__':
    passed, blocked = check(*sys.argv[1:4])
    print(len(passed), 'findings inside the allowance,', len(blocked), 'blocking')
    for x in passed:
        print('  allowed:', show(x))
    for x in blocked:
        print('  BLOCKED:', show(x))
    sys.exit(bool(blocked))
