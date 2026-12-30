"""Compare two measured scenes: compare.py A.pkl B.pkl. The .pkl files come from ../timing-03/check.py."""
import pickle
import sys

import numpy as np

a, b = (pickle.load(open(p, 'rb')) for p in sys.argv[1:3])
assert a.keys() == b.keys()
bone = max((float(np.abs(a[f]['bones'][n] - b[f]['bones'][n]).max()), n, f) for f in a for n in a[f]['bones'])
hand = max((float(np.hypot(*np.subtract(a[f]['hand'], b[f]['hand']))), f) for f in a)
mesh = max((float(np.abs(v - b[f]['mesh'][n]).max()), ascii(n), f) for f in a if 'mesh' in a[f] for n, v in a[f]['mesh'].items())
print(len(a), 'frames; largest bone difference', bone, '; hand, pixels', hand, '; surfaces on', [f for f in a if 'mesh' in a[f]], mesh)
p = np.array([b[f]['hand'] for f in b])
print('second scene: hand pixels per frame', np.linalg.norm(np.diff(p, axis=0), axis=1).round().astype(int).tolist())
