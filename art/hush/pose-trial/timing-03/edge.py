"""Every frame: is any buckle outline edge hidden by the strap from the camera, and do buckle and strap still touch?

blender -b --factory-startup --disable-autoexec ROUTE-context.blend --python-exit-code 1 -P edge.py
"""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import numpy as np

s = bpy.context.scene
C = np.array(s.camera.matrix_world.translation)


def mesh(name):
    e = s.objects[name].evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = e.to_mesh()
    v = np.array([e.matrix_world @ p.co for p in m.vertices])
    f = [tuple(p.vertices) for p in m.polygons]
    e.to_mesh_clear()
    return v, f, BVHTree.FromPolygons([Vector(x) for x in v], f)


hidden, loose = [], []
for f in range(s.frame_start, s.frame_end + 1):
    s.frame_set(f)
    v, F, tree = mesh('Buckle')
    strap = mesh('Crossbody • front')[2]
    front = [np.cross(v[a[1]] - v[a[0]], v[a[2]] - v[a[0]]) @ (C - v[list(a)].mean(0)) > 0 for a in F]
    edges = {}
    for i, a in enumerate(F):
        for p, q in zip(a, a[1:] + a[:1]):
            edges.setdefault((min(p, q), max(p, q)), []).append(i)
    for (p, q), x in edges.items():
        if len(x) == 2 and front[x[0]] != front[x[1]]:
            m = (v[p] + v[q]) / 2
            d = C - m
            r = np.linalg.norm(d)
            if strap.ray_cast(Vector(m + d / r * 1e-3), Vector(d / r), r)[0] is not None:
                hidden.append(f)
                break
    if not tree.overlap(strap):
        loose.append(f)
print('EDGE', s.frame_start, s.frame_end, 'hidden outline on', hidden, '; not touching on', loose, flush=True)
assert not hidden and not loose
