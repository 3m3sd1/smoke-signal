"""The whole sleep story in one clip: python -B work/working/sleep_film.py [render] [film]
Quiet, nodding off, gust, sleep loop, fly gag, sleep loop, gust the other way, waking up, Quiet. Night background throughout."""
import base64
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import sys

import numpy as np

W = Path(__file__).resolve().parent
ask = sys.argv[1:]
sys.argv = ['review.py', 'none']
sys.path[:0] = [str(W), str(W.parents[1])]
import review as r

HUSH = r.M.parents[1]
I = r.w.Image
START, NOD, WAKE, CUT = 60, 255, 171, 56
B = ['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '2', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1']
nod = [('nod-060', r.wrap(START + 1 + u)) for u in range(NOD)]
wake = [('wake-060', r.wrap(START + 1 + u)) for u in range(WAKE)]


def run(job):
    kind, n, x = job
    if kind == 'shots':
        return subprocess.run([*B, str(W / f'{n}.blend'), '-P', str(W / 'still.py'), '--', str(r.O / n), *map(str, x)], capture_output=True).returncode
    out = subprocess.run([*B, str(W / f'{n}.blend'), '-P', str(W / 'lay_check.py'), '--', str(START + x), '57'], capture_output=True, text=True, errors='replace').stdout
    return [f'{n} from move frame {x}: {l.strip()}' for l in out.splitlines() if 'HIT' in l] or ('no contacts' if 'LAY' in out else 'CHECK FAILED')


if 'render' in ask:
    late, up = [f for _, f in nod[225:]], [f for _, f in wake]
    jobs = [('shots', 'nod-060', late), *(('shots', 'wake-060', up[i::4]) for i in range(4)), *(('touch', 'wake-060', a) for a in (0, 57, 114))]
    with ThreadPoolExecutor(8) as pool:
        print(*pool.map(run, jobs), sep='\n')

night = I.alpha_composite(I.open(r.w.BG / 'night.png').convert('RGBA'), I.open(r.w.BG / 'branch.png').convert('RGBA'))


def desk(n, f):
    a = I.open(r.picture(n, f)).convert('RGBA').resize((784, 896), I.Resampling.LANCZOS)
    big = night.copy()
    big.alpha_composite(r.shadow(0.))
    big.alpha_composite(r.w.outlined(a, r.edge(a)), (196, 0))
    return big


def asleep(kind, f):
    p = HUSH / f'sleep-katana/m9-lining/frames/{kind}/{f:03d}.png'
    p = p if p.exists() else HUSH / f'sleep-katana/m9/frames/{kind}/{f:03d}.png'
    big = night.copy()
    big.alpha_composite(I.open(p).convert('RGBA'))
    return big


def gust(k, flip):
    g = I.open(HUSH / f'sleep-transition/gust/frames-b-thin/{k:03d}.png').convert('RGBA')
    return g.transpose(I.Transpose.FLIP_LEFT_RIGHT) if flip else g


def frame(x):
    (kind, f), k, flip, label = x
    big = asleep(kind, f) if kind in ('loop', 'gag') else desk(kind, f)
    if k:
        big.alpha_composite(gust(k, flip))
    small = big.convert('RGB').resize((588, 448), I.Resampling.BOX)
    return small


quiet = lambda a, n: [('q', r.wrap(a + i)) for i in range(n)]
parts = [('Quiet', quiet(START - 29, 30)), ('Nodding off', nod), ('Asleep', [('loop', f) for f in range(1, 109)]), ('The fly', [('gag', f) for f in range(1, 227)]),
         ('Asleep again', [('loop', f) for f in range(1, 109)]), ('Waking up', wake), ('Quiet again', quiet(START + 1 + WAKE, 45))]
line, at = [], {}
for name, fr in parts:
    at[name] = len(line)
    line += fr
cuts = [(at['Asleep'], False), (at['Waking up'], True)]
order = []
for i, x in enumerate(line):
    k, flip = next(((i - c + CUT, fl) for c, fl in cuts if 1 <= i - c + CUT <= 118), (0, False))
    order.append((x, k, flip, ''))

if 'film' in ask:
    # what the gust leaves uncovered on both sides of a cut would be seen to jump
    for c, flip in cuts:
        a, b = (np.asarray(desk(*line[i]) if line[i][0] not in ('loop', 'gag') else asleep(*line[i]), np.int16)[..., :3] for i in (c - 1, c))
        moved = np.abs(a - b).max(2) > 6
        for fl in (False, True):
            open_ = [np.asarray(gust(k, fl))[..., 3] < 128 for k in (CUT - 1, CUT)]
            bare = moved & open_[0] & open_[1]
            y, x = np.nonzero(bare)
            print('cut at', c, 'gust', 'mirrored' if fl else 'as is', 'changed pixels seen jumping', int(bare.sum()), 'of', int(moved.sum()), (x.min(), x.max(), y.min(), y.max()) if len(x) else '')
    r.pic = frame
    steps = r.write('Sleep-story-1.mp4', order)
    print('joins', {n: round(steps[i], 2) for n, i in at.items() if i}, 'usual', round(float(np.median(steps)), 2))
    c1, c2 = cuts[0][0], cuts[1][0]
    pick = [at['Nodding off'] + 100, c1 - 16, c1 - 6, c1 - 1, c1, c1 + 6, c1 + 60, at['The fly'] + 100, c2 - 16, c2 - 6, c2 - 1, c2, c2 + 6, c2 + 14,
            c2 + 30, c2 + 50, c2 + 72, c2 + 90, c2 + 120, c2 + 138, c2 + 165]
    page = I.new('RGB', (7 * 280, 3 * 213))
    with ThreadPoolExecutor(6) as pool:
        for i, x in enumerate(pool.map(frame, [order[p] for p in pick])):
            page.paste(x.resize((280, 213)), (i % 7 * 280, i // 7 * 213))
    page.save(W / 'sleep-strip.png')
    t = (r.M / 'Working-player.html').read_text(encoding='utf8')
    a, b = t.index('const clips=['), t.index('const $=')
    t = t[:a] + 'const clips=["data:video/mp4;base64,' + base64.b64encode((r.M / 'Sleep-story-1.mp4').read_bytes()).decode() + '"];\n' + t[b:]
    names = list(at)
    menu = [('All of it', 0, 9999), *((n, round(at[n] / 30, 3), round((at[names[i + 1]] if i + 1 < len(names) else len(line)) / 30 - .03, 3)) for i, n in enumerate(names) if 0 < i < len(names) - 1),
            ('Falling asleep, with the gust', round((c1 - 90) / 30, 2), round((c1 + 60) / 30, 2)), ('Waking, with the gust', round((c2 - 60) / 30, 2), round(len(line) / 30 - .03, 2))]
    for old, new in (('<title>Working player</title>', '<title>Falling asleep and waking up</title>'), ("$('clip').onchange=e=>load(+e.target.value);", '')):
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    t, n = re.subn(r'<select id="part".*?</select>\s*<select id="clip".*?</select>', lambda _: '<select id="part" aria-label="Part">' + ''.join(f'<option value="{x},{y}">{l}</option>' for l, x, y in menu) + '</select>', t, flags=re.S)
    assert n == 1
    (r.M / 'Sleep-story-player.html').write_text(t, encoding='utf8', newline='\n')
    print('player', round(len(t) / 1e6, 1), 'MB', round(len(line) / 30, 1), 's')
