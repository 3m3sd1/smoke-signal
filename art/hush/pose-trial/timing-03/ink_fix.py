"""Tidy three ink flaws in 2D. Reads frames/*/ink, writes corrected copies to frames-inkfix/NNN.png. Art layers and originals stay as they are.

Tails: bridge the gap between the two ends of the broken line.
Hood edge: fit one smooth curve to the visible edge, clear ink crumbs below it and close nicks above it.
"""
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent
NEW = OUT / 'frames-inkfix'
NEW.mkdir(exist_ok=True)
TAILS = (129, 130, 131, 144, 145, 146)
# frames, columns, rows searched for the hood's lower edge, pixels of line filled above it
EDGES = ((range(104, 122), (262, 345), (395, 450), 1), (range(230, 252), (412, 478), (355, 420), 4))


def layers(f):
    d = OUT / 'frames' / (('quiet' if f < 120 else 'bridge' if f <= 162 else 'attention') + '-layers')
    return [np.asarray(Image.open(d / k / f'{f:03d}.png').convert('RGBA')).astype(float) for k in ('art', 'ink')]


def colour(ink):
    return np.median(ink[ink[..., 3] > 250][:, :3], axis=0)


def tails(f, ink):
    """Join the ends either side of the largest run of columns without a full line, left of the knot."""
    a = ink[..., 3]
    x0, x1 = 154, 219 if f < 140 else 234
    rows = {}
    for x in range(x0, x1):                      # the line between the tails lies in this band
        y = np.nonzero(a[393:416, x] > 128)[0]
        if len(y) >= 3:
            rows[x] = y.mean() + 393
    missing = [x for x in range(x0, x1) if x not in rows]
    lo, hi = min(missing), max(missing)
    left = [x for x in rows if lo - 8 <= x < lo - 1]
    right = [x for x in rows if hi + 1 < x <= hi + 8]
    assert left and right, (f, lo, hi)
    ax, ay = np.mean(left), np.mean([rows[x] for x in left])
    bx, by = np.mean(right), np.mean([rows[x] for x in right])
    Y, X = np.mgrid[380:440, 150:260].astype(float)
    t = np.clip(((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
    dist = np.hypot(X - ax - t * (bx - ax), Y - ay - t * (by - ay))
    cover = np.clip(2.2 + .5 - dist, 0, 1) * 255
    part = ink[380:440, 150:260]
    part[..., :3] = np.where((cover > part[..., 3])[..., None], colour(ink), part[..., :3])
    part[..., 3] = np.maximum(part[..., 3], cover)
    return f'gap {lo}-{hi}, ends ({ax:.0f},{ay:.1f}) ({bx:.0f},{by:.1f})'


def edge(f, art, ink, cols, rows, fill):
    k = ink[..., 3:] / 255
    seen = (art[..., :3] * (1 - k) + ink[..., :3] * k).sum(2)
    xs, ys = [], []
    for x in range(*cols):
        light = seen[rows[0]:rows[1], x] > 300   # scarf is light, hood and ink are dark
        y = next((i for i in range(len(light) - 3) if light[i:i + 3].all()), None)
        if y is not None:
            xs.append(x)
            ys.append(y + rows[0])
    xs, ys = np.array(xs, float), np.array(ys, float)
    keep = np.ones(len(xs), bool)
    for _ in range(8):                           # drop crumbs, which push the edge down
        fit = np.polyfit(xs[keep], ys[keep], 2)
        off = ys - np.polyval(fit, xs)
        keep = (off < 1.2) & (off > -3)
    c = colour(ink)
    for x in range(*cols):
        y = np.polyval(fit, x)
        for r in range(int(y) - fill, int(y) + 9):
            above = np.clip(y - r, 0, 1)         # share of this pixel above the curve
            if above > 0:
                ink[r, x, 3] = max(ink[r, x, 3] * (above == 1), above * 255)
                ink[r, x, :3] = c
            else:
                ink[r, x, 3] = 0
    return f'worst crumb {off.max():.1f} px, kept {keep.mean():.0%}'


for f in TAILS:
    art, ink = layers(f)
    print(f, tails(f, ink))
    Image.fromarray(ink.round().astype(np.uint8)).save(NEW / f'{f:03d}.png')
for frames, cols, rows, fill in EDGES:
    for f in frames:
        art, ink = layers(f)
        print(f, edge(f, art, ink, cols, rows, fill))
        Image.fromarray(ink.round().astype(np.uint8)).save(NEW / f'{f:03d}.png')
