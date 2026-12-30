"""Build (with --build) and check the three scenes, side by side with the untouched v6 lift."""
from math import acos, degrees
from pathlib import Path
import json
import pickle
import subprocess
import sys

import numpy as np

OUT = Path(__file__).resolve().parent
SRC = OUT.parent / 'v6/context'
WORK = OUT / 'work'
WORK.mkdir(exist_ok=True)
BLENDER = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
BASE = [BLENDER, '-b', '-t', '4', '--factory-startup', '--disable-autoexec']


def parallel(jobs):
    ps = [(n, subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf8', errors='replace')) for n, c in jobs]
    for n, p in ps:
        text = p.communicate()[0]
        print(n, p.returncode, [l for l in text.splitlines() if l.startswith(('RETIMED', 'WAVE', 'SAVED', 'CHECKED')) or 'Error' in l], flush=True)
        if p.returncode:
            print(text[-1500:]); sys.exit(1)


R = ('quiet', 'bridge', 'attention')
if '--build' in sys.argv:
    parallel([(r, BASE + ['--python-exit-code', '1', '-P', str(OUT / 'build.py'), '--', r]) for r in R if '--bridge' not in sys.argv or r == 'bridge'])
parallel([(n, BASE + [str(d / f'{r}-context.blend'), '--python-exit-code', '1', '-P', str(OUT / 'check.py'), '--', str(WORK / f'{n}.pkl')])
          for n, d, r in [(r, OUT, r) for r in R] + [('old-bridge', SRC, 'bridge')]])
D = {n: pickle.load((WORK / f'{n}.pkl').open('rb')) for n in (*R, 'old-bridge')}
new, old = D['bridge'], D['old-bridge']


def far(a, b):
    assert set(a) == set(b)
    return max((float(np.abs(a[k] - b[k]).max()), k) for k in a if a[k].size)


def local(row, bone, parent):
    return np.linalg.inv(row['bones'][parent]) @ row['bones'][bone]


def angle(a, b):
    r = a[:3, :3].T @ b[:3, :3]
    r /= np.cbrt(abs(np.linalg.det(r)))
    return degrees(acos(max(-1, min(1, (np.trace(r) - 1) / 2))))


print('JOIN 120', far(D['quiet'][120]['mesh'], new[120]['mesh']), 'JOIN 162', far(D['attention'][162]['mesh'], new[162]['mesh']))
print('END POSES vs approved', far(new[120]['mesh'], old[120]['mesh']), far(new[162]['mesh'], old[162]['mesh']))
for was, now in ((134, 140), (148, 144)):
    print(f'APPROVED POSE from {was} now at {now}: arm vs body', *(round(float(np.abs(local(old[was], b, 'Torso') - local(new[now], b, 'Torso')).max()), 5) for b in ('Shoulder.L', 'Elbow.L', 'Hand.L')),
          '| head angle difference', round(angle(local(old[was], 'Head', 'Torso'), local(new[now], 'Head', 'Torso')), 2))
print('BELT gap range', {r: (round(min(x['gap'] for x in D[r].values()), 4), round(max(x['gap'] for x in D[r].values()), 4)) for r in R})
seq = {**D['quiet'], **new, **D['attention']}
worst = {}
for a in range(61, 251):
    for b in ('Head', 'Shoulder.L', 'Elbow.L', 'Hand.L'):
        worst[b] = max(worst.get(b, (0, 0)), (round(angle(seq[a]['bones'][b], seq[a + 1]['bones'][b]), 1), a))
print('FASTEST TURN degrees per frame, start frame', worst)
print('frame: new hand x,y  head turn from start | old hand x,y')
for f in range(118, 167):
    n = seq[f]; o = old.get(f)
    print(f, '%.0f,%.0f' % n['hand'], '%.1f' % angle(D['quiet'][120]['bones']['Head'], n['bones']['Head']), '|', '%.0f,%.0f  %.1f' % (*o['hand'], angle(old[120]['bones']['Head'], o['bones']['Head'])) if o else '')
