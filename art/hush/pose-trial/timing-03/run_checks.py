"""Compare the measured version 3 scenes with version 2: only the buckle may differ. Needs work/*.pkl from check.py in both folders."""
from pathlib import Path
import pickle

import numpy as np

OUT = Path(__file__).resolve().parent
V2 = OUT.parent / 'timing-02/work'
D = {r: [pickle.load(open(d / f'{r}.pkl', 'rb')) for d in (V2, OUT / 'work')] for r in ('quiet', 'bridge', 'attention')}
for r, (a, b) in D.items():
    assert a.keys() == b.keys()
    bones = max(np.abs(a[f]['bones'][n] - b[f]['bones'][n]).max() for f in a for n in a[f]['bones'])
    moved, frames = {}, []
    for f in a:
        if 'mesh' in a[f]:
            frames.append(f)
            assert a[f]['mesh'].keys() == b[f]['mesh'].keys()
            for n, v in a[f]['mesh'].items():
                d = float(np.linalg.norm(v - b[f]['mesh'][n], axis=1).max())
                if d > 1e-5:
                    moved[n] = max(moved.get(n, 0), round(d, 4))
    gap = [b[f]['gap'] for f in b]
    print(r, len(a), 'frames; largest bone difference', float(bones), '; objects moved at', frames, ascii(moved), '; belt gap %.4f to %.4f' % (min(gap), max(gap)))
for f, x, y in ((120, 'quiet', 'bridge'), (162, 'bridge', 'attention')):
    p, q = D[x][1][f]['mesh'], D[y][1][f]['mesh']
    print('JOIN', f, max((float(np.abs(p[n] - q[n]).max()), ascii(n)) for n in p))
