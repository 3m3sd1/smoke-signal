"""How far the left fist is rolled from neutral, frame by frame. -b SCENE -P palm.py -- first last [step]
0 = thumb toward the inside of the elbow bend (hammer fist), + = palm up, - = palm down. People manage about 85 each way.
"""
import math
import sys

import bpy
from mathutils import Vector
import numpy as np


def thumb_axis(rig, glove):
    """Thumb direction across the hand, in the hand bone's own space, from the open mitten."""
    rest = rig.data.bones['Hand.L'].matrix_local
    to = rest.inverted() @ rig.matrix_world.inverted() @ glove.matrix_world
    v = np.array([to @ p.co for p in glove.data.shape_keys.key_blocks['Basis'].data])
    c = np.median(v, 0)
    side = v - c
    side[:, 1] = 0
    far = np.argsort(-np.linalg.norm(side, axis=1))[:max(8, len(v) // 40)]
    d = -side[far].mean(0)                       # the point farthest out is the little-finger side; the thumb is opposite (checked in pictures)
    return Vector(d).normalized(), float(np.linalg.norm(side[far], axis=1).mean() / np.median(np.linalg.norm(side, axis=1)))


def roll(rig, thumb):
    P = rig.pose.bones
    s, e, w = (P[b].head for b in ('Shoulder.L', 'Elbow.L', 'Hand.L'))
    fore = (w - e).normalized()
    inside = (s - e) - (s - e).dot(fore) * fore                 # toward the inside of the bend
    t = P['Hand.L'].matrix.to_3x3() @ thumb
    t = t - t.dot(fore) * fore
    a = math.degrees(inside.angle(t))
    return a if inside.cross(t).dot(fore) < 0 else -a           # left arm: outward thumb is palm up


if __name__ == '__main__':
    n = list(map(int, sys.argv[sys.argv.index('--') + 1:]))
    s = bpy.context.scene
    rig = s.objects['22 | Body rig']
    thumb, sure = thumb_axis(rig, s.objects['Glove.001'])
    print('THUMB', [round(x, 2) for x in thumb], 'stands out x%.1f' % sure)
    out = []
    for f in range(n[0], n[1] + 1, n[2] if len(n) > 2 else 1):
        s.frame_set(f)
        out.append(f'{f}:{roll(rig, thumb):.0f}')
    print('PALM', ' '.join(out))
