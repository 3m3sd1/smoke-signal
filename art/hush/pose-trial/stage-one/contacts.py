"""Triangle pairs between the raised arm and the props, and the strap's distance off the tunic. -- frame [frame ...]"""
import sys, bpy
from mathutils.bvhtree import BVHTree
s = bpy.context.scene; F = [int(f) for f in sys.argv[sys.argv.index('--') + 1:]]
if s.objects.get('22 | Body rig') is None: raise SystemExit('no rig')
def tree(o, dg):
    e = o.evaluated_get(dg); m = e.to_mesh(); W = e.matrix_world
    t = BVHTree.FromPolygons([W @ v.co for v in m.vertices], [tuple(p.vertices) for p in m.polygons]) if m and m.polygons else None
    P = [W @ v.co for v in m.vertices]; e.to_mesh_clear(); return t, P
names = [o.name for o in s.objects if o.type in ('MESH', 'CURVE') and not o.hide_render]
arm = [n for n in names if n.startswith(('Glove', 'Cuff', 'Sleeve cuff'))]
prop = [n for n in names if n.startswith(('Scroll', 'Satchel', 'Foldover', 'Desk', 'Table', 'Brush', 'Stud', 'Brass', 'Buckle'))]
print('NAMES arm', arm, 'prop', prop)
for f in F:
    s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); T = {n: tree(s.objects[n], dg) for n in arm + prop + ['Tunic', 'Crossbody \u2022 rear']}
    hit = [(a, p, len(T[a][0].overlap(T[p][0]))) for a in arm for p in prop if T[a][0] and T[p][0] and T[a][0].overlap(T[p][0])]
    off = [(T['Tunic'][0].find_nearest(p)[3], [round(v, 2) for v in p]) for p in T['Crossbody \u2022 rear'][1]]
    print('F', f, 'hits', hit, 'rear strap off tunic', round(max(off)[0], 3), max(off)[1])
