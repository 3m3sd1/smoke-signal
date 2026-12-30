"""Do the petals hide a cut between any two pictures? python -B cover.py
At a cut the gust shows picture 55, then 56. Whatever both leave uncovered is seen to jump if it differs. Every sleep and fly picture, and samples of the
desk clips, against the first pictures that may follow them."""
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from pack import picture, shadow, SIZE, Image, sources

C = sources()
ground = shadow(0.).resize(SIZE, Image.Resampling.BOX)


def full(n, i):
    p = picture(C[n][i])
    if C[n][i][0] == 'desk':
        p = Image.alpha_composite(ground, p)
    return np.asarray(Image.alpha_composite(Image.new('RGBA', SIZE, (90, 120, 110, 255)), p).convert('RGB'), np.int16)


bare = [np.asarray(picture(C['gust'][k - 1]))[..., 3] < 128 for k in (55, 56)]
OPEN = {'as is': bare[0] & bare[1], 'mirrored': (bare[0] & bare[1])[:, ::-1]}
AFTER = [('sleep', 0), ('wake-060', 0), *((n, 0) for n in C if n.startswith(('quiet-attention', 'quiet-working', 'quiet-landed')))]


def start():
    global DESK
    DESK = {a: full(*a) for a in AFTER}


def job(x):
    s = full(*x)
    return max((int((np.abs(s - d).max(2) > 12)[o].sum()), x, a, way) for a, d in DESK.items() for way, o in OPEN.items())


if __name__ == '__main__':
    J = [(n, i) for n in ('sleep', 'fly') for i in range(0, len(C[n]), 2)] + [(n, i) for n in ('nod-060', 'wake-060', 'quiet', 'working', 'attention') for i in range(0, len(C[n]), 10)]
    with ProcessPoolExecutor(10, initializer=start) as p:
        R = sorted(p.map(job, J, chunksize=6), key=lambda r: -r[0])
    print('open pixels', {k: int(v.sum()) for k, v in OPEN.items()})
    for n in ('sleep', 'fly', 'nod-060', 'wake-060', 'quiet', 'working', 'attention'):
        mine = [r for r in R if r[1][0] == n]
        print(n, 'checked', len(mine), 'with something seen to jump', sum(r[0] > 0 for r in mine), 'worst', mine[0])
