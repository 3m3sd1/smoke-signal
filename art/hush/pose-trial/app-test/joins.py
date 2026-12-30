"""Picture change at both ends of every packed move, compared with the ordinary change just before and after: python -B joins.py"""
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from pack import H, SIZE, Image, unpack

CLIPS = json.loads((H / 'clips.json').read_text())['clips']


def flat(n, f):
    return np.asarray(Image.alpha_composite(Image.new('RGBA', SIZE, (150, 175, 155, 255)), unpack(n, f - 1)).convert('RGB'), int)


def step(a, b):
    return round(float(np.abs(flat(*a) - flat(*b)).mean()), 2)


def job(n):
    route, at = n.rsplit('-', 1)
    at, c = int(at), CLIPS[n]
    wrap = lambda f: (f - 1) % 298 + 1
    a = 'quiet' if route in ('nod', 'wake') else route.split('-')[0]
    b = 'quiet' if route in ('nod', 'wake', 'quiet-landed') else route.split('-')[1]
    out = []
    if route != 'wake':
        out.append(('start', n, step((a, wrap(at or 298)), (n, 1)), max(step((a, wrap((at or 298) - 1)), (a, wrap(at or 298))), step((n, 1), (n, 2)))))
    if route != 'nod':
        e = at + c + 1
        out.append(('end', n, step((n, c), (b, wrap(e))), max(step((n, c - 1), (n, c)), step((b, wrap(e)), (b, wrap(e + 1))))))
    return out


if __name__ == '__main__':
    with ProcessPoolExecutor(12) as p:
        r = [x for y in p.map(job, [n for n in CLIPS if n[-3:].isdigit()]) for x in y]
    print(len(r), 'joins; largest change', max(r, key=lambda x: x[2]), '; furthest above its neighbours', sorted(r, key=lambda x: x[3] - x[2])[:4])
