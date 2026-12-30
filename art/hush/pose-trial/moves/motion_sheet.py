"""One picture of how a move runs in time: heights, fist speed, fist path, a dense film strip and every change of direction.
motion_sheet.py MOTION.json CLIP.mp4 OUT.png [KLING.mp4]
MOTION.json comes from motion_export.py (exact). Kling is tracked from its picture by colour, for the raised hand in the Landed framing only, so it is rougher.
Heights are pixels above the first frame. Kling is shifted in time so the two biggest fist drops land together.
"""
from pathlib import Path
import json
import subprocess
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.signal import find_peaks

BG = Path(__file__).resolve().parents[2] / 'sleep-transition/background'
TURN = 6        # smallest rise or fall, in pixels, that counts as a change of direction


def frames(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 448, 588, 3)


def track(clip):
    """Fist centre and hood top from the picture."""
    back = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))
    back = np.asarray(back.convert('RGB').resize((588, 448), Image.Resampling.BOX)).astype(int)
    fist, head = [], []
    for a in clip.astype(int):
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        solid = np.abs(a - back).max(2) > 40
        solid[:, :150] = solid[:, 420:] = False
        top = np.where(solid[:240].sum(1) > 25)[0][0]
        x = np.where(solid[top + 60])[0]
        head.append([(x[0] + x[-1]) / 2, top])
        m = (r > g - 6) & (r - b > 4) & (r - b < 40) & (r < 100) & (r > 35) & (np.abs(r - g) < 22)
        m[:110] = m[318:] = False
        m[:, :305] = m[:, 490:] = False
        lab, n = nd.label(nd.binary_opening(m, np.ones((5, 5))))
        size = nd.sum(m, lab, range(1, n + 1)) if n else [0]
        if max(size) < 350:
            fist.append([np.nan, np.nan])
            continue
        y, x = np.where(lab == int(np.argmax(size)) + 1)
        fist.append([(x.min() + x.max()) / 2, (y.min() + y.max()) / 2])
    return np.array(fist), np.array(head, float)


def fill(p):
    p = p.copy()
    i = np.arange(len(p))
    for k in (0, 1):
        ok = ~np.isnan(p[:, k])
        p[:, k] = np.interp(i, i[ok], p[ok, k])
    return p


def turns(h):
    """Alternating highs and lows, each at least TURN pixels from its neighbours."""
    found = []
    for sign, kind in ((1, 'top'), (-1, 'bottom')):
        found += [(int(i) - 1, kind) for i in find_peaks(np.r_[-1e3, sign * h, -1e3], prominence=TURN)[0]]
    return sorted(found)


def drops(h):
    """Every downward stroke: last frame at the top, first frame at the bottom, pixels."""
    q, out = turns(h), []
    for (a, ka), (b, kb) in zip(q, q[1:]):
        if ka == 'top' and kb == 'bottom':
            size = h[a] - h[b]
            part = h[a:b + 1]
            start = a + int(np.where(part >= h[a] - .06 * size)[0][-1])
            end = a + int(np.where(part <= h[b] + .06 * size)[0][0])
            out.append((start, end, size))
    return out


def shape(h, a, b):
    """Share of a stroke covered on each frame. Many small shares at the start or end mean easing; one big share means a hit."""
    first, last = max(a - 3, 0), min(b + 3, len(h) - 1)
    part = -np.diff(h[first:last + 1]) / (h[a] - h[b])
    return [round(100 * float(x)) for x in part if x > .02]


def easing(parts, fps):
    top = max(parts)
    return '' if top >= 45 else f'  <- EASED: no frame covers more than {top}%'


class Move:
    def __init__(self, name, colour, fps, fist, head, clip, hips=None):
        self.name, self.colour, self.fps, self.clip, self.path = name, colour, fps, clip, fist
        self.t = np.arange(len(fist)) / fps
        self.fist, self.head = fist[0, 1] - fist[:, 1], head[0, 1] - head[:, 1]
        self.hips = None if hips is None else hips[0, 1] - hips[:, 1]
        self.speed = np.r_[0, np.hypot(*np.diff(fist, axis=0).T)] * fps
        self.drops = drops(self.fist)
        self.hit = max(self.drops, key=lambda d: d[2])
        self.shift = 0


motion, clip, out, *kling = sys.argv[1:]
d = json.loads(Path(motion).read_text())
mine = frames(clip)
assert len(mine) == len(d['fist']), 'the clip and the exported motion differ in length'
rough = Move('Blender', '#d9480f', d['fps'], np.array(d['fist']), np.array(d['head']), mine, np.array(d['hips']))
moves = [rough]
if kling:
    k = frames(kling[0])
    fist, head = track(k)
    lost = np.isnan(fist[:, 0])
    guide = Move('Kling', '#1c7ed6', 24, fill(fist), head, k)
    guide.shift = rough.t[rough.hit[1]] - guide.t[guide.hit[1]]
    moves.append(guide)
    print('Kling: fist lost on frames', np.where(lost)[0].tolist(), 'of', len(lost), '; shifted', round(guide.shift, 2), 's')
    check, _ = track(mine)
    ok = ~np.isnan(check[:, 0])
    gap = np.abs(check[ok, 1] - rough.path[ok, 1])
    print('Tracker tested on the Blender clip: typical error', round(float(np.median(gap)), 1), 'px, 9 in 10 within', round(float(np.percentile(gap, 90)), 1), 'px, lost', int((~ok).sum()))

fig = plt.figure(figsize=(15, 13.5), dpi=100, facecolor='white')
grid = fig.add_gridspec(4, 3, height_ratios=(1.25, 1, 1, 1.25), width_ratios=(1, 1, .9), hspace=.32, wspace=.12, left=.05, right=.985, top=.94, bottom=.02)
a0 = fig.add_subplot(grid[0, :2])
a1 = fig.add_subplot(grid[1, :2], sharex=a0)
a2 = fig.add_subplot(grid[2, :2], sharex=a0)
for m in moves:
    t = m.t + m.shift
    for ax, h in ((a0, m.fist), (a1, m.head)):
        ax.plot(t, h, '.-', color=m.colour, lw=1.6, ms=5, label=m.name)
    a2.plot(t, m.speed, '.-', color=m.colour, lw=1.4, ms=4, label=m.name)
    for n, (a, b, size) in enumerate(m.drops, 1):
        a0.annotate(f'{n}: down {size:.0f}', (t[b], m.fist[b]), xytext=(-22 if n % 2 else 22, (-24 if m is rough else -58) - 15 * (n % 2 == 0)), textcoords='offset points', color=m.colour,
                    fontsize=10, ha='center', arrowprops=dict(arrowstyle='-', color=m.colour, lw=.7))
if rough.hips is not None:
    a1.plot(rough.t, rough.hips, color='#868e96', lw=1.2, label='Blender hips')
for ax, title in ((a0, 'Fist height (px). Each numbered drop is one downward stroke'), (a1, 'Head height (px)'), (a2, 'Fist speed (px per second)')):
    ax.set_title(title, loc='left', fontsize=12, fontweight='bold')
    ax.grid(alpha=.25)
    ax.legend(fontsize=9, loc='upper right')
    ax.spines[['top', 'right']].set_visible(False)
a0.margins(y=.1)
a0.set_ylim(bottom=a0.get_ylim()[0] - 75)
a2.set_xlabel('seconds')
for j, m in enumerate(moves):
    ax = fig.add_subplot(grid[j, 2])
    i0, i1 = max(m.hit[0] - int(.5 * m.fps), 0), min(m.hit[1] + int(.45 * m.fps), len(m.path) - 1)
    ax.imshow(m.clip[m.hit[1]], alpha=.45)
    p = m.path[i0:i1 + 1]
    ax.plot(*p.T, color='black', lw=.8, alpha=.6)
    ax.scatter(*p.T, c=m.t[i0:i1 + 1], cmap='plasma', s=26, zorder=3, edgecolors='black', linewidths=.4)
    ax.set_xlim(200, 490)
    ax.set_ylim(335, 100)
    ax.set_title(f'{m.name}: fist path, a dot per frame (dark = early)', fontsize=10, loc='left')
    ax.axis('off')
strip = grid[3, :].subgridspec(len(moves), 14, wspace=.03, hspace=.12)
start = rough.t[rough.hit[0]] - .03
step = (rough.t[rough.hit[1]] - start + .42) / 13
for j, m in enumerate(moves):
    for i in range(14):
        ax = fig.add_subplot(strip[j, i])
        at = start + i * step
        f = int(np.clip(round((at - m.shift) * m.fps), 0, len(m.clip) - 1))
        ax.imshow(m.clip[f][90:345, 225:455])
        ax.set_title(f'{at:.2f}', fontsize=8, color=m.colour, pad=2)
        ax.axis('off')
fig.suptitle(f'{Path(clip).stem}: motion sheet', fontsize=15, x=.05, ha='left')
fig.savefig(out)

for m in moves:
    print(f'\n{m.name}')
    for part, h in (('fist', m.fist), ('head', m.head)):
        print(f'  {part} turns:', ', '.join(f'{m.t[i] + m.shift:.2f}s {k} {h[i]:+.0f}' for i, k in turns(h)))
    for n, (a, b, size) in enumerate(m.drops, 1):
        print(f'  fist stroke {n}: down {size:.0f} px in {m.t[b] - m.t[a]:.2f} s from {m.t[a] + m.shift:.2f}, fastest {m.speed[a + 1:b + 1].max():.0f} px/s; share per frame {shape(m.fist, a, b)} %{easing(shape(m.fist, a, b), m.fps)}')
