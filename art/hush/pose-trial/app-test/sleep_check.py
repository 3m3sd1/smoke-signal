"""After sleep_line.py all: is the line there on every sleep picture, does it stay steady, and did anything else change? Also writes sleep-line/after.png"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image
from scipy import ndimage as nd

from sleep_line import H, old, seam, show

ALL = [(c, f) for c, n in (('loop', 108), ('gag', 226)) for f in range(1, n + 1)]


def dark(p):
    a = np.asarray(Image.open(p).convert('RGBA')).astype(int)
    return (a[..., :3].sum(2) < 190) & (a[..., 3] > 128)


def one(x):
    c, f = x
    line, edge = seam(c, f)
    e = edge.reshape(896, 2, 1176, 2).max((1, 3))
    new = H / f'sleep-line/frames/{c}/{f:03d}.png'
    a, b = (np.asarray(Image.open(p).convert('RGBA')).astype(int) for p in (old(c, f), new))
    away = np.abs(a - b).max(2) * (nd.binary_dilation(line > 0, np.ones((3, 3)), 2) == 0)
    return c, f, int(e.sum()), int((e & ~nd.binary_dilation(dark(old(c, f)))).sum()), int((e & ~nd.binary_dilation(dark(new))).sum()), int((away > 2).sum()), int(np.abs(a[..., 3] - b[..., 3]).max())


if __name__ == '__main__':
    with ProcessPoolExecutor(10) as p:
        R = list(p.map(one, ALL, chunksize=6))
    for c in ('loop', 'gag'):
        r = [x for x in R if x[0] == c]
        print(c, len(r), 'pictures; gap of 6 px or more before', sum(x[3] >= 6 for x in r), 'after', [(x[1], x[4]) for x in r if x[4] >= 6], '; pixels changed away from the line', max(x[5] for x in r), '; outline of the figure changed by', max(x[6] for x in r))
        s = [x[2] for x in r]
        print('  largest jump in line length between pictures', max((abs(q - p), i + 2) for i, (p, q) in enumerate(zip(s, s[1:]))))
    show([('loop', f) for f in (1, 10, 55, 82, 100)] + [('gag', f) for f in (60, 90, 105, 163)], 'sleep-line/after.png')
