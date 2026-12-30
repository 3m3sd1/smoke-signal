"""Tidy the ink of the lift and the Attention loop in 2D. Reads frames-attention/, writes frames-attention-ink/ROUTE/NNN.png. Art stays as it is.

Hood edge: fit one smooth curve to the hood's lower edge over the scarf, clear short ink crumbs hanging below it.
Tails: on six lift frames, bridge the broken line between the scarf tails (same motion and frames as ../timing-03/ink_fix.py).
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np
from PIL import Image

M = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
TAILS = (129, 130, 131, 144, 145, 146)
text = (M.parent / 'timing-03/ink_fix.py').read_text(encoding='utf8')
exec(text[text.index('def colour(ink)'):text.index('def edge(')])          # colour, tails
X0, CRUMB, SAFE = 400, 9, 1      # first column, longest crumb cleared, columns left alone before the gap beside the sword


def edge(art, ink):
    k = ink[..., 3:] / 255
    seen = (art[..., :3] * (1 - k) + ink[..., :3] * k).sum(2)
    seen[art[..., 3] < 128] = 0
    light = seen > 300
    xs, ys = [], []
    for x in range(X0, 540):                     # hood is dark: the edge is the first light run under a long dark one
        c = light[340:440, x]
        y = next((i for i in range(12, 96) if c[i:i + 4].all() and not c[i - 12:i].any()), None)
        if y is None:
            if len(xs) > 30:
                break
            continue
        if xs and (x - xs[-1] > 3 or y + 340 - np.median(ys[-9:]) > CRUMB + 3):      # the gap starts here
            break
        xs.append(x); ys.append(y + 340)
    xs, ys = np.array(xs, float), np.array(ys, float)
    if len(xs) < 40:
        return 0, 'short'
    keep = np.ones(len(xs), bool)
    for _ in range(10):
        fit = np.polyfit(xs[keep], ys[keep], 2)
        off = ys - np.polyval(fit, xs)
        keep = (off < 1.2) & (off > -2.5)
    cols = range(X0, int(xs.max()) - SAFE + 1)
    base = {x: float(np.polyval(fit, x)) for x in cols}
    crumb = {x for x in cols if (ink[int(base[x]) + 2:int(base[x]) + CRUMB + 2, x, 3] > 40).any()
             and light[int(base[x]) + CRUMB + 2:int(base[x]) + CRUMB + 5, x].all()}      # longer than a crumb: leave it
    for x in cols:
        if crumb & {x - 2, x - 1, x, x + 1, x + 2} and light[int(base[x]) + CRUMB + 2:int(base[x]) + CRUMB + 5, x].all():
            for r in range(int(base[x]), int(base[x]) + CRUMB + 2):                      # only ever takes ink away
                ink[r, x, 3] = min(ink[r, x, 3], np.clip(base[x] + .5 - r, 0, 1) * 255)
    n = len(crumb)
    return n, f'{keep.mean():.0%} to x {int(xs[-1])}'


def one(job):
    route, f = job
    d = M / f'frames-attention/{route}-layers'
    art, ink = (np.asarray(Image.open(d / k / f'{f:03d}.png').convert('RGBA')).astype(float) for k in ('art', 'ink'))
    n, note = edge(art, ink)
    if route == 'bridge' and f in TAILS:
        note += ' | ' + tails(f, ink)
    Image.fromarray(ink.round().astype(np.uint8)).save(M / f'frames-attention-ink/{route}/{f:03d}.png')
    return route, f, n, note


if __name__ == '__main__':
    for r in ('bridge', 'attention'):
        (M / f'frames-attention-ink/{r}').mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(10) as p:
        R = list(p.map(one, [('bridge', f) for f in range(120, 163)] + [('attention', f) for f in range(1, 299)], chunksize=8))
    print('crumbs cleared on', sum(x[2] > 0 for x in R), 'frames, most columns', max(x[2] for x in R))
    print('short', [x[:2] for x in R if x[3].startswith('short')]); print('weak fit', [x for x in R if x[3][0].isdigit() and int(x[3].split('%')[0]) < 70][:12])
    print([x for x in R if '|' in x[3]])
