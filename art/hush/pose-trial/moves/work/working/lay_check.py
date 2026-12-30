"""Contacts and speeds of moves laid over the Quiet loop, over their own frames only. Reads only.
blender -b SCENE -P lay_check.py -- START COUNT"""
from collections import defaultdict
from pathlib import Path
import sys
import bpy
import numpy as np
from mathutils import Matrix
from mathutils.bvhtree import BVHTree
HUSH = Path(__file__).resolve().parents[4]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HUSH / 'mixamo')]
from satchel import points
a = sys.argv[sys.argv.index('--') + 1:]
START, N = int(a[0]) + 1, int(a[1])
s = bpy.context.scene
s.render.use_simplify, s.render.simplify_subdivision = True, 0
P = s.objects['22 | Body rig'].pose.bones
BODY = ['Tunic', 'Scarf \u2022 bias folds', 'Scarf \u2022 fold', 'Scarf \u2022 windward', 'Pine hood', 'Face wrap', 'Satchel', 'Foldover flap', 'Crossbody \u2022 front', 'Buckle']
DESK = ['Walnut writing surface', 'Ink pot', 'Upper | Rolled vellum', 'Lower | Rolled vellum', 'Parchment', 'Handle | Lacquer', 'Cap | Pine']
HANDS = ['Glove', 'Glove.001', 'Gauntlet', 'Gauntlet.001']
HANDS = [n for n in HANDS if n in s.objects]
PAIRS = [(h, x) for h in HANDS for x in BODY[h.startswith('Gaunt'):] + DESK] + [(b, x) for b in ('Tunic', 'Satchel', 'Scarf \u2022 fold', 'Pine hood') for x in DESK] + [('Glove', 'Glove.001')]
hits, bones = defaultdict(list), defaultdict(list)
WATCH = ('Head', 'Torso', 'Shoulder.L', 'Elbow.L', 'Hand.L', 'Shoulder.R', 'Elbow.R', 'Hand.R', 'Ankle.L', 'Ankle.R')
for u in range(-1, N + 1):
    f = (START + u - 1) % 298 + 1
    s.frame_set(f)
    for b in WATCH:
        bones[b].append(P[b].matrix.copy())
    if not 0 <= u < N:
        continue
    g, made = bpy.context.evaluated_depsgraph_get(), {}

    def sf(n):
        if n not in made:
            o = s.objects[n].evaluated_get(g)
            if o.type != 'MESH':
                me = o.to_mesh()
                w = np.array(o.matrix_world)
                co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co)
                co = co.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]
            else:
                me = o.data
                co = points(o, Matrix.Identity(4))
            me.calc_loop_triangles()
            ii = np.empty(len(me.loop_triangles) * 3, 'i'); me.loop_triangles.foreach_get('vertices', ii)
            made[n] = BVHTree.FromPolygons(co.tolist(), ii.reshape(-1, 3).tolist(), all_triangles=True)
        return made[n]
    for x, y in PAIRS:
        n = len(sf(x).overlap(sf(y)))
        if n:
            hits[f'{x} / {y}'].append((u, n))
print('LAY', Path(bpy.data.filepath).stem)
for k, v in hits.items():
    print('  HIT', ascii(k), [u for u, _ in v], 'most', max(n for _, n in v))
for b, v in bones.items():
    turn = [np.degrees(x.to_quaternion().rotation_difference(y.to_quaternion()).angle) for x, y in zip(v, v[1:])]
    turn = [min(t, 360 - t) for t in turn]
    print('  MOVE', b, ' '.join(f'{100 * (y.translation - x.translation).length:.0f}' for x, y in zip(v, v[1:])))
    print('  TURN', b, ' '.join(f'{t:.0f}' for t in turn))
