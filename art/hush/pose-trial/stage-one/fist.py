"""Everything the raised glove passes into, and how deep. -- frame [frame ...]"""
import sys, bpy
from mathutils.bvhtree import BVHTree
s = bpy.context.scene; F = [int(f) for f in sys.argv[sys.argv.index('--') + 1:]]
def data(o, dg):
    e = o.evaluated_get(dg); m = e.to_mesh(); W = e.matrix_world
    P = [W @ v.co for v in m.vertices]; t = BVHTree.FromPolygons(P, [tuple(p.vertices) for p in m.polygons]) if m.polygons else None; e.to_mesh_clear(); return t, P
O = [o for o in s.objects if o.type in ('MESH', 'CURVE', 'SURFACE') and not o.hide_render and o.name != 'Glove.001']
for f in F:
    s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); g, GP = data(s.objects['Glove.001'], dg); out = []
    for o in O:
        t, P = data(o, dg)
        if t is None or not (n := len(g.overlap(t))): continue
        deep = 0
        for p in P:                                  # how far the other object's points sit inside the glove
            q, no, _, d = g.find_nearest(p)
            if q and (p - q).dot(no) < 0: deep = max(deep, d)
        out.append((o.name, n, round(deep, 3)))
    print('F', f, out)
