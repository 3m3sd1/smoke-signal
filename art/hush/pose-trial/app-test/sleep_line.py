"""Puts back the ink line where the scarf tip meets the satchel in the sleep clips: python -B sleep_line.py try | all
The line drawer inks edges only, and where the scarf passes into the satchel there is no edge. The satchel's own outer edge had the same gap beside it. The line is drawn where the two meet on screen
(ids.py), in the same ink and width. The m9 layers are read, never changed; results go to sleep-line/frames."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

H = Path(__file__).resolve().parent
K = H.parents[1] / 'sleep-katana'
sys.path.insert(0, str(K / 'm9'))
import comp9

RADIUS = 3.6        # half the ink width at 2352 x 1792, measured by `width`
LINING = {('gag', 77), ('gag', 78)}
raw = lambda c, f: (K / 'm9-lining/work/raw/gag') if (c, f) in LINING else K / f'm9/work/raw/{c}'
old = lambda c, f: next(p for p in (K / f'm9-lining/frames/{c}/{f:03d}.png', K / f'm9/frames/{c}/{f:03d}.png') if p.exists())
seen = lambda c, f: np.asarray(Image.open(H / f'sleep-line/ids/{c}/{f:03d}.png').convert('RGBA'))


def seam(c, f):
    """Alpha of the line at 1176 x 896, and the meeting edge itself at 200%"""
    a = seen(c, f)
    bag, scarf = ((a[..., i] > 128) & (a[..., 3] > 128) for i in (0, 1))
    other = scarf | (a[..., 3] <= 128)                     # the scarf, or nothing behind it: there the outline thinned to a hairline
    edge = (nd.binary_dilation(bag) & other) | (nd.binary_dilation(other) & bag)
    if not edge.any():
        return np.zeros((896, 1176), 'f'), edge
    d = nd.distance_transform_edt(~edge)
    line = np.clip(RADIUS + .5 - d, 0, 1).astype('f')
    return line.reshape(896, 2, 1176, 2).mean((1, 3)), edge


def with_seam(c, f):
    line = seam(c, f)[0]
    plain = comp9.lined

    def lined(folder, d, g):
        ink = comp9.load(folder / f'{d}-ink' / f'{g:03d}.png').copy()
        more = np.maximum(line - ink[..., 3], 0)[..., None]
        solid = ink[..., 3] > .9
        col = np.median(ink[solid][:, :3], 0) if solid.any() else np.zeros(3)
        ink += np.concatenate([col, np.ones(1)]).astype('f') * more
        return comp9.over(ink, comp9.load(folder / d / f'{g:03d}.png'))
    comp9.lined = lined
    try:
        return comp9.straight(comp9.premul9(c, f, raw(c, f)))
    finally:
        comp9.lined = plain


def bare(c, f):
    """How much of the meeting edge has no ink on it in the old layers, in pixels at 1176 x 896"""
    e = seam(c, f)[1].reshape(896, 2, 1176, 2).max((1, 3))
    folder = raw(c, f)
    d = 'solid' if c == 'gag' and 138 <= f <= 143 else 'notrail' if c == 'gag' and 90 <= f <= 93 else 'main'
    ink = comp9.load(folder / f'{d}-ink' / f'{f:03d}.png')[..., 3]
    return int(e.sum()), int((e & (nd.maximum_filter(ink, 3) < .5)).sum())


def one(x):
    c, f = x
    same = np.abs(comp9.straight(comp9.premul9(c, f, raw(c, f))).astype(int) - np.asarray(Image.open(old(c, f)))).max()
    n = with_seam(c, f)
    p = H / f'sleep-line/frames/{c}/{f:03d}.png'
    p.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(n).save(p, compress_level=4)
    o = np.asarray(Image.open(old(c, f)))
    moved = np.abs(n.astype(int) - o).max(2) > 12
    y, x2 = np.nonzero(moved)
    return c, f, int(same), *bare(c, f), int(moved.sum()), (int(x2.min()), int(x2.max()), int(y.min()), int(y.max())) if len(x2) else None


def show(items, name):
    o = Image.new('RGB', (len(items) * 230, 536))
    for i, (c, f) in enumerate(items):
        for j, p in enumerate((old(c, f), H / f'sleep-line/frames/{c}/{f:03d}.png')):
            g = Image.new('RGBA', (1176, 896), (62, 104, 92, 255))
            g.alpha_composite(Image.open(p).convert('RGBA'))
            o.paste(g.crop((330, 600, 480, 775)).resize((230, 268)).convert('RGB'), (i * 230, j * 268))
    o.save(H / name)


if __name__ == '__main__':
    if sys.argv[1] == 'width':
        ink = np.asarray(Image.open(K / 'm9/work/raw/loop/main-ink/028.png'))[600:800, 330:500, 3] / 255
        d = nd.distance_transform_edt(ink > .5)
        ridge = d[(d == nd.maximum_filter(d, 3)) & (d > .9)]
        print('ink half width at 1176, usual', np.percentile(ridge, [25, 50, 75]), 'total ink over edge length')
        sys.exit()
    A = [('loop', f) for f in (1, 28, 82)] if sys.argv[1] == 'try' else [(c, f) for c, n in (('loop', 108), ('gag', 226)) for f in range(1, n + 1)]
    with ProcessPoolExecutor(8) as p:
        R = list(p.map(one, A, chunksize=4))
    print('old pictures reproduced exactly:', max(r[2] for r in R) == 0, max(r[2] for r in R))
    for c in ('loop', 'gag'):
        r = [x for x in R if x[0] == c]
        if r:
            print(c, 'pictures with more than 6 px of bare edge before:', [(x[1], x[4]) for x in r if x[4] > 6], 'largest change', max(r, key=lambda x: x[5])[1:])
    if sys.argv[1] == 'try':
        show(A, 'sleep-line/try.png')
