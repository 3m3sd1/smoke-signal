"""How far the Working hands lie beyond the v6 arms, in chest space. Joint sums only, no rendering.

blender -b --factory-startup -P working_reach.py
"""
import math
import pickle
import sys
from pathlib import Path

import numpy as np

HUSH = Path(__file__).resolve().parents[2]
WORK = HUSH / 'landed/arm-match/work'
sys.dont_write_bytecode = True
sys.path.insert(0, str(WORK))
from transfer import CAP, GUARD, M, V

data = pickle.load(open(WORK / 'working.pkl', 'rb'))
rest = {k: M(v) for k, v in data['rest'].items()}
for side in ('.L', '.R'):
    l = (rest['Elbow' + side].translation - rest['Shoulder' + side].translation).length
    h = (rest['Hand' + side].translation - rest['Elbow' + side].translation).length
    full = math.sqrt(l * l + h * h + 2 * l * h * math.cos(GUARD)) + CAP
    piv = rest['Shoulder' + side].translation
    rows = []
    for f in range(1, 299):
        arm = data['arms'][f]
        chest = (M(arm['Torso']) @ rest['Torso'].inverted()).inverted()
        rows.append(chest @ M(arm['Hand' + side]).translation - piv)
    w = np.array([list(r) for r in rows])
    d = np.linalg.norm(w, axis=1)
    print('REACH', side, 'arm', round(full - CAP, 3), 'with shoulder', round(full, 3), 'pivot', [round(x, 3) for x in piv])
    print('  needs', d.min().round(3), d.max().round(3), 'over', (d - full).min().round(3), (d - full).max().round(3))
    print('  wrist min', w.min(0).round(3), 'max', w.max(0).round(3), 'mean direction', (w / d[:, None]).mean(0).round(3))
    for label, shift in (('back', (0, 1, 0)), ('down', (0, 0, -1)), ('out', (1 if side == '.L' else -1, 0, 0)),
                         ('back+down', (0, .8, -.6)), ('straight in', tuple(-(w / d[:, None]).mean(0)))):
        for size in (.05, .1, .15, .2, .25, .3):
            over = (np.linalg.norm(w + np.array(shift) * size, axis=1) - full).max()
            if over < 0:
                print('  enough:', label, size, 'spare', round(-over, 3))
                break
        else:
            print('  not enough:', label)
