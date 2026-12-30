"""Contacts, grips, feet and speeds of a reach-*.blend, every frame. Reads only. blender -b SCENE -P working_moves_check.py"""
from collections import defaultdict
from pathlib import Path
import math, sys
import bpy
import numpy as np
from mathutils import Matrix
from mathutils.bvhtree import BVHTree
HUSH = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HUSH / 'mixamo')]
from satchel import points
s = bpy.context.scene
P = s.objects['22 | Body rig'].pose.bones
s.render.use_simplify, s.render.simplify_subdivision = True, 0
enter = 'quiet-working' in bpy.data.filepath
BR = ['Handle | Lacquer', 'Bound grip', 'Cap | Pine', 'Tip | Wet ink', 'Hair | Tawny', 'Ferrule | Pine']
SH = ['Upper | Rolled vellum', 'Lower | Rolled vellum', 'Parchment']
BODY = ['Tunic', 'Scarf \u2022 bias folds', 'Pine hood', 'Face wrap', 'Satchel', 'Foldover flap', 'Crossbody \u2022 front']
DESK = ['Walnut writing surface', 'Ink pot', 'Saddle', 'Saddle.001']
H, L, CR, CL = 'Glove', 'Glove.001', 'Gauntlet', 'Gauntlet.001'
PAIRS = [(b, x) for b in BR for x in (*SH, *BODY, L, CR, DESK[0])] + [(p, x) for p in SH for x in (*BODY, H, CR, CL, DESK[0])] \
    + [(g, x) for g in (H, L, CR, CL) for x in (*BODY[g in (CR, CL):], *DESK)] + [(b, x) for b in BODY for x in DESK if b != 'Scarf \u2022 bias folds'] + [('Satchel', 'Tunic'), ('Foldover flap', 'Tunic')]
pierce = []
hits, series, grip, strap = defaultdict(list), defaultdict(list), {}, defaultdict(list)
for f in range(s.frame_start, s.frame_end + 1):
    s.frame_set(f)
    u = f - s.frame_start
    g = bpy.context.evaluated_depsgraph_get()
    made = {}

    def sf(n):
        if n not in made:
            o = s.objects[n].evaluated_get(g); me = o.data; me.calc_loop_triangles()
            ii = np.empty(len(me.loop_triangles) * 3, 'i'); me.loop_triangles.foreach_get('vertices', ii)
            made[n] = BVHTree.FromPolygons(points(o, Matrix.Identity(4)).tolist(), ii.reshape(-1, 3).tolist(), all_triangles=True)
        return made[n]
    bi = np.array(s.objects['Brush | Ink tip'].matrix_world.inverted())
    v = points(s.objects['Glove'].evaluated_get(g), Matrix.Identity(4)) @ bi[:3, :3].T + bi[:3, 3]
    v = v[(v[:, 2] > .3) & (v[:, 2] < 1.9)]
    r = np.linalg.norm(v[:, :2], axis=1) if len(v) else np.array([9.])
    # the deepest glove point inside the grip band (radius .066), and in how many of 12 directions the glove is within .02 of it
    near = v[r < .086] if len(v) else v
    pierce.append((float(.066 - r.min()), len({int(k) for k in np.degrees(np.arctan2(near[:, 1], near[:, 0])) // 30}) if len(near) else 0))
    for a, b in PAIRS:
        if sf(a).overlap(sf(b)):
            hits[f'{a[:10]} / {b[:14]}'].append(u)
    grip[u] = (any(sf(H).overlap(sf(b)) for b in BR), bool(sf(L).overlap(sf(SH[0]))))
    for n in ('Crossbody \u2022 front', 'Crossbody \u2022 rear'):      # how far each strap point sits above the cloth
        v, near = points(s.objects[n].evaluated_get(g), Matrix.Identity(4)), sf('Tunic')
        side = np.full(len(v), .2)
        for j, x in enumerate(v):
            hit, normal, _, _ = near.find_nearest(x, .2)
            if hit is not None:
                side[j] = (np.array(x) - np.array(hit)) @ np.array(normal)
        strap[n].append(side)
    for n in ('Ankle.L', 'Ankle.R', 'Pelvis', 'Head', 'Hand.L', 'Hand.R'):
        series[n].append(list(P[n].matrix.translation))
    for d in 'LR':
        S, E, W = (P[n + '.' + d].matrix.translation.copy() for n in ('Shoulder', 'Elbow', 'Hand'))
        series['elbow.' + d].append(math.degrees((E - S).angle(W - E)))
    for n in ('Scroll | Paper centre', 'Brush | Ink tip'):
        series[n].append(list(s.objects[n].matrix_world.translation))
print('CHECK', bpy.data.filepath[-28:])
for k, v in hits.items():
    print('  HIT', k, v)
print('  GRIP brush', ''.join('x' if grip[u][0] else '.' for u in grip)); print('  GRIP scroll', ''.join('x' if grip[u][1] else '.' for u in grip))
print('  HANDLE into glove', ' '.join(f'{max(a, 0):.2f}' for a, _ in pierce))
print('  HANDLE wrapped, of 12 directions', ' '.join(str(b) for _, b in pierce))
for n, v in strap.items():
    share = [100 * float((x < -.03).mean()) for x in v]
    print('  OFFBODY', ascii(n), ' '.join(f'{100 * float((x > .12).mean()):.0f}' for x in v))
    print('  STRAP', ascii(n), 'percent of points under the cloth', ' '.join(f'{x:.0f}' for x in share))
for k, v in series.items():
    a = np.array(v, float)
    if k.startswith('Ankle'):
        print('  FOOT', k, 'moves', np.ptp(a, axis=0).max().round(4))
    elif k.startswith('elbow'):
        v1 = np.diff(a) * 30; print('  SPEED', k, 'max', abs(v1).max().round(), 'at', abs(v1).argmax(), 'acc', abs(np.diff(v1) * 30).max().round(), 'at', abs(np.diff(v1)).argmax())
    else:
        v1 = np.linalg.norm(np.diff(a, axis=0), axis=1); print('  STEP', k, ' '.join(f'{x * 100:.0f}' for x in v1))
