"""Which parts the raised hand touches on every frame, how far strap and buckle sit from the tunic, and the two joins with Quiet.
-b LANDED.blend -P touch.py -- FIRST LAST
"""
from pathlib import Path
import sys

import bpy
from mathutils.bvhtree import BVHTree
import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parents[1] / 'body_checks'))
import upper

first, last = map(int, sys.argv[sys.argv.index('--') + 1:])
s = bpy.context.scene


def surface(name, g):
    e = s.objects[name].evaluated_get(g)
    m = e.to_mesh()
    v = [e.matrix_world @ p.co for p in m.vertices]
    f = [tuple(p.vertices) for p in m.polygons]
    e.to_mesh_clear()
    return v, f


for f in range(first, last + 1):
    s.frame_set(f)
    g = bpy.context.evaluated_depsgraph_get()
    m = upper.measure(s, g)
    hits = [k.split('hand.')[1].replace('.intersects.', ':') for k, v in m.items() if '.intersects.' in k and 'upper.hand.' in k and v == 1]
    tree = BVHTree.FromPolygons(*surface('Tunic', g))
    out = []
    for n in ('Crossbody \u2022 front', 'Buckle'):
        gaps = []
        for p in surface(n, g)[0][::7]:
            spot, normal, _, d = tree.find_nearest(p)
            gaps.append(d if (p - spot).dot(normal) >= 0 else -d)
        out.append('%.3f/%.3f' % (np.percentile(gaps, 5), np.percentile(gaps, 95)))
    print('TOUCH', f, 'strap', out[0], 'buckle', out[1], hits, flush=True)
