"""How deep the sleeves sit inside the scarf collar, per frame. blender -b SCENE -P scarfdepth.py"""
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree
s = bpy.context.scene
s.render.use_simplify, s.render.simplify_subdivision = True, 0
scarf, tunic = s.objects['Scarf \u2022 bias folds'], s.objects['Tunic']
for o in s.objects:
    if o.name.startswith('Scarf') or o.name.startswith('Knot'):
        k = getattr(o.data, 'shape_keys', None)
        print('OBJ', ascii(o.name), o.type, len(o.data.vertices) if o.type == 'MESH' else '', 'parent', o.parent and o.parent.name, o.parent_bone,
              [(m.name.encode('ascii', 'replace').decode(), m.type) for m in o.modifiers], 'keys', len(k.key_blocks) if k else 0)
names = {g.index: g.name for g in tunic.vertex_groups}
print('GROUPS', sorted(names.values()))
arm = {d: np.array([sum(g.weight for g in v.groups if names[g.group].endswith(d) and names[g.group].split('.')[0] in ('Shoulder', 'Elbow', 'Forearm Base', 'Sleeve')) for v in tunic.data.vertices]) for d in ('.L', '.R')}
rows = {'.L': [], '.R': []}
for f in range(s.frame_start, s.frame_end + 1):
    s.frame_set(f)
    g = bpy.context.evaluated_depsgraph_get()
    e = scarf.evaluated_get(g)
    m = e.data
    m.calc_loop_triangles()
    w = np.array(e.matrix_world)
    v = np.empty(len(m.vertices) * 3)
    m.vertices.foreach_get('co', v)
    v = v.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]
    t = np.empty(len(m.loop_triangles) * 3, 'i')
    m.loop_triangles.foreach_get('vertices', t)
    tree = BVHTree.FromPolygons(v.tolist(), t.reshape(-1, 3).tolist(), all_triangles=True)
    te = tunic.evaluated_get(g)
    tw = np.array(te.matrix_world)
    n = len(tunic.data.vertices)
    p = np.empty(len(te.data.vertices) * 3)
    te.data.vertices.foreach_get('co', p)
    p = p.reshape(-1, 3)[:n] @ tw[:3, :3].T + tw[:3, 3]
    for d in rows:
        deep, count = 0., 0
        for i in np.where(arm[d] > .5)[0]:
            hit = tree.find_nearest(p[i], .3)
            if hit[0] is not None:
                side = (np.array(p[i]) - np.array(hit[0])) @ np.array(hit[1])
                if side < 0:
                    deep, count = max(deep, -side), count + 1
        rows[d].append((round(deep, 3), count))
print('BASEVERTS', len(tunic.data.vertices), 'eval', len(te.data.vertices), 'arm', {d: int((arm[d] > .5).sum()) for d in arm})
for d in rows:
    print('DEPTH', d, ' '.join(f'{a:.2f}/{c}' for a, c in rows[d]))
