"""Second pass: sword, gloves, gauntlets and satchel against body and cloth, how wide, and whether the delivered camera sees that spot."""
import bpy, sys, json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
W = Path(__file__).resolve().parent; n = sys.argv[sys.argv.index('--') + 1]; P = json.loads((W / 'angles/poses.json').read_text())[n]
s = bpy.context.scene; s.render.use_simplify = True; s.render.simplify_subdivision = 1; out = {}; cam = s.camera
A = {'sword': ('Sheath', 'Bound grip', 'Brass end', 'Cap trim', 'Tip', 'Wrap', 'Prop '), 'glove': ('Glove',), 'cuff': ('Gauntlet',), 'satchel': ('Satchel', 'Foldover flap')}
B = {'hood': ('Pine hood', 'Hood ', 'Face wrap'), 'scarf': ('Scarf ', 'Knot'), 'robe': ('Tunic',), 'leg': ('Trouser', 'Boot upper', 'Folded boot')}
kind = lambda nm, D: next((k for k, v in D.items() if nm.startswith(v)), None)
for f, _ in P:
    s.frame_set(f); g = bpy.context.evaluated_depsgraph_get(); T = []; ray = (cam.matrix_world.to_quaternion() @ Vector((0, 0, 1))).normalized()
    for o in s.objects:
        k = kind(o.name, A) or kind(o.name, B)
        if o.type != 'MESH' or o.hide_render or not k or o.name.startswith('Tip |') or not o.visible_get(): continue
        e = o.evaluated_get(g); m = e.to_mesh(); M = e.matrix_world; v = [M @ x.co for x in m.vertices]; p = [q.vertices[:] for q in m.polygons]; e.to_mesh_clear()
        if p: T.append((o.name, k, v, p, BVHTree.FromPolygons(v, p)))
    r = {}
    for a in T:
        if a[1] not in A: continue
        for b in T:
            if b[1] == a[1] or (b[1] in A and (a[1], b[1]) not in (('sword', 'glove'), ('sword', 'cuff'))): continue
            H = a[4].overlap(b[4])
            if not H: continue
            pts = [sum((a[2][i] for i in a[3][x]), Vector()) / len(a[3][x]) for x in {h[0] for h in H}]
            seen = sum(not s.ray_cast(g, q + ray * .06, ray)[0] for q in pts)
            o = r.setdefault(a[1] + '+' + b[1], [0, 0, 0.]); o[0] += len(pts); o[1] += seen
            o[2] = round(max(o[2], *(max(q[i] for q in pts) - min(q[i] for q in pts) for i in range(3))), 2)
    out[f] = r
(W / f'angles/cut2-{n}.json').write_text(json.dumps(out)); print('CUT', n)
