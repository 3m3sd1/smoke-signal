"""Packs the approved clips for the test app: python -B pack.py [clip ...] | check
Each clip is one file of WebP pictures, cropped to what is visible, as in sleep-transition/player. The ground shadow is a separate small picture."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import io
import json
import struct
import sys

import numpy as np
from PIL import Image

H = Path(__file__).resolve().parent
M = H.parent / 'moves'
HUSH = H.parents[1]
sys.path[:0] = [str(M), str(M / 'work/working')]
import finals
from ground import LANDED_RISE, outlined, shadow

S, K = M / 'frames-shine', M / 'frames-finals-ink'
SIZE = (588, 448)
RISES = [0.] + sorted(set(LANDED_RISE.values()))


def sources():
    """clip -> its pictures: ('desk', art, ink) or ('ready', file). The sleep pictures are m9's with the scarf line put back (sleep_line.py)."""
    loops = {'quiet': ('quiet', M / 'frames-quiet-2-ink'), 'working': ('working-2', S / 'working-2-layers/ink'), 'attention': ('attention', M / 'frames-attention-ink/attention')}
    c = {n: [('desk', S / f'{a}-layers/art/{f:03d}.png', ink / f'{f:03d}.png') for f in range(1, 299)] for n, (a, ink) in loops.items()}
    for n, _, frames in finals.MOVES:
        c.setdefault('nod-060' if n == 'nod-end-060' else n, []).extend(('desk', S / f'{n}-layers/art/{f:03d}.png', K / f'{n}/{f:03d}.png') for f in frames)
    for name, k, count in (('sleep', 'loop', 108), ('fly', 'gag', 226)):
        c[name] = [('ready', H / f'sleep-line/frames/{k}/{f:03d}.png') for f in range(1, count + 1)]
    c['gust'] = [('ready', HUSH / f'sleep-transition/gust/frames-b-thin/{f:03d}.png') for f in range(1, 119)]
    return c


def picture(x):
    if x[0] == 'ready':
        big = Image.open(x[1]).convert('RGBA')
    else:
        a = outlined(Image.open(x[1]).convert('RGBA'), Image.open(x[2]).convert('RGBA'))
        big = Image.new('RGBA', (1176, 896))
        big.paste(a, ((1176 - a.width) // 2, 0))
    assert big.size == (1176, 896), (x, big.size)
    return big.resize(SIZE, Image.Resampling.BOX)


def webp(im):
    y, x = np.nonzero(np.asarray(im)[..., 3] > 1)
    box = (int(x.min()), int(y.min()), int(x.max()) + 1, int(y.max()) + 1) if len(x) else (0, 0, 1, 1)
    b = io.BytesIO()
    im.crop(box).save(b, 'webp', quality=88, method=4, alpha_quality=100)
    return b.getvalue(), [*box[:2], box[2] - box[0], box[3] - box[1]]


def pack(job):
    n, xs = job
    at, index, blobs = 0, [], []
    for x in xs:
        b, box = webp(picture(x))
        index.append([at, len(b), *box]); blobs.append(b); at += len(b)
    head = json.dumps(dict(frames=len(xs), index=index)).encode()
    (H / f'packs/{n}.pack').write_bytes(struct.pack('<I', len(head)) + head + b''.join(blobs))
    return n, len(xs), at


def unpack(n, i):
    d = (H / f'packs/{n}.pack').read_bytes()
    k = struct.unpack('<I', d[:4])[0]
    at, size, x, y, _, _ = json.loads(d[4:4 + k])['index'][i]
    p = Image.new('RGBA', SIZE)
    p.paste(Image.open(io.BytesIO(d[4 + k + at:4 + k + at + size])).convert('RGBA'), (x, y))
    return p


def compare(job):
    n, i, x = job
    flat = Image.new('RGBA', SIZE, (150, 175, 155, 255))
    a, b = (np.asarray(Image.alpha_composite(flat, p).convert('RGB'), int) for p in (picture(x), unpack(n, i)))
    d = np.abs(a - b).max(2)
    return round(float(d.mean()), 2), int((d > 40).sum()), n, i


if __name__ == '__main__':
    C = sources()
    if sys.argv[1:] == ['check']:
        with ProcessPoolExecutor(12) as p:
            r = list(p.map(compare, [(n, i, xs[i]) for n, xs in C.items() for i in (0, len(xs) // 2, len(xs) - 1)]))
        print(len(r), 'pictures; mean difference worst', max(r), '; pixels off by more than 40 worst', max(r, key=lambda x: x[1]))
        sys.exit()
    (H / 'packs').mkdir(exist_ok=True); (H / 'stills').mkdir(exist_ok=True)
    todo = [(n, xs) for n, xs in C.items() if not sys.argv[1:] or n in sys.argv[1:]]
    with ProcessPoolExecutor(12) as p:
        done = list(p.map(pack, sorted(todo, key=lambda j: -len(j[1]))))
    print(len(done), 'packs', sum(d[1] for d in done), 'pictures', round(sum(d[2] for d in done) / 1e6, 1), 'MB;', [(d[0], round(d[2] / 1e6, 1)) for d in done[:9]])
    BG = HUSH / 'sleep-transition/background'
    for k in ('day', 'night'):
        Image.alpha_composite(Image.open(BG / f'{k}.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA')).convert('RGB').save(H / f'stills/{k}.webp', quality=94)
    for i, r in enumerate(RISES):
        shadow(r).resize(SIZE, Image.Resampling.BOX).save(H / f'stills/shadow-{i}.webp', lossless=True)
    rise = {u: RISES.index(LANDED_RISE[120 + u]) for u in range(100) if 120 + u in LANDED_RISE}
    (H / 'clips.json').write_text(json.dumps(dict(clips={n: len(xs) for n, xs in C.items()}, landed_shadow=rise, shadows=len(RISES))))
