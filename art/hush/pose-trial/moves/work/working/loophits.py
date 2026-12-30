"""What the right hand and brush touch in a writing loop. blender -b SCENE -P loophits.py -- STEP"""
import sys
from collections import defaultdict
from pathlib import Path
import bpy, numpy as np
from mathutils import Matrix
from mathutils.bvhtree import BVHTree
sys.path[:0] = ['../../mixamo']
from satchel import points
s = bpy.context.scene; s.render.use_simplify, s.render.simplify_subdivision = True, 0
A = ['Glove', 'Gauntlet', 'Handle | Lacquer', 'Bound grip', 'Cap | Pine', 'Ferrule | Pine', 'Tip | Wet ink']
Z = ['Pine hood', 'Face wrap', 'Scarf \u2022 bias folds', 'Tunic', 'Satchel', 'Upper | Rolled vellum', 'Parchment', 'Glove.001']
hits = defaultdict(list)
for f in range(1, 299, int(sys.argv[-1])):
    s.frame_set(f); g = bpy.context.evaluated_depsgraph_get(); T = {}
    for n in A + Z:
        o = s.objects[n].evaluated_get(g); m = o.data; m.calc_loop_triangles(); i = np.empty(len(m.loop_triangles) * 3, 'i'); m.loop_triangles.foreach_get('vertices', i)
        T[n] = BVHTree.FromPolygons(points(o, Matrix.Identity(4)).tolist(), i.reshape(-1, 3).tolist(), all_triangles=True)
    for a in A:
        for z in Z:
            if (a, z) not in (('Gauntlet', 'Tunic'), ('Tip | Wet ink', 'Parchment')) and T[a].overlap(T[z]): hits[a[:12], z[:12]].append(f)
print('LOOPHITS', bpy.data.filepath[-14:], {f'{a}/{z}'.encode('ascii', 'replace').decode(): v for (a, z), v in hits.items()} or 'none')
