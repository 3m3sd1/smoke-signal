"""Keep the baked crossbody straps on top of the tunic while the body leans. install(scene, frames) changes an open copy, never the master.

Every strap point keeps at least the height above the cloth it has on the first frame (a finished loop). Points that would sink are lifted,
and the lift is spread along the strap so it stays a smooth band. Run after the straps have been carried with the hips.
"""
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

from scarf_give import coords, over_time, world

STRAPS = ('Crossbody \u2022 front', 'Crossbody \u2022 rear')


def install(scene, frames):
    tunic = scene.objects['Tunic']
    hidden = [m for m in tunic.modifiers if m.type in ('SOLIDIFY', 'BEVEL') and m.show_viewport]
    for m in hidden:
        m.show_viewport = False
    trees = []
    for f in frames:
        scene.frame_set(f)
        e = tunic.evaluated_get(bpy.context.evaluated_depsgraph_get())
        e.data.calc_loop_triangles()
        t = np.empty(len(e.data.loop_triangles) * 3, 'i')
        e.data.loop_triangles.foreach_get('vertices', t)
        trees.append(BVHTree.FromPolygons(world(e, coords(e.data.vertices)).tolist(), t.reshape(-1, 3).tolist(), all_triangles=True))
    for m in hidden:
        m.show_viewport = True

    def height(tree, at):
        side, out = np.full(len(at), .2), np.zeros_like(at)
        for j, x in enumerate(at):
            hit, normal, _, _ = tree.find_nearest(x, .35)
            if hit is not None:
                out[j] = np.array(normal)
                side[j] = (x - np.array(hit)) @ out[j]
        return side, out

    for name in STRAPS:
        o = scene.objects[name]
        ed = np.empty(len(o.data.edges) * 2, 'i')
        o.data.edges.foreach_get('vertices', ed)
        a, b = ed[::2], ed[1::2]
        degree = np.maximum(np.bincount(ed, minlength=len(o.data.vertices)), 1)[:, None]
        blocks = [o.data.shape_keys.key_blocks[(f - 1) % 298 + 1] for f in frames]      # frames past 298 are the loop's start again
        place = [world(o, coords(k.data)) for k in blocks]
        want = np.minimum(np.minimum(height(trees[0], place[0])[0], height(trees[-1], place[-1])[0]), .05)
        lift, sunk = np.zeros((len(frames), *place[0].shape)), []
        for step in range(4):
            for i, tree in enumerate(trees):
                side, out = height(tree, place[i] + lift[i])
                need = np.maximum(want - side, 0)
                if step == 0:
                    sunk.append(need.max())
                v = out * need[:, None]
                for _ in range(6):
                    t = np.zeros_like(v)
                    np.add.at(t, a, v[b])
                    np.add.at(t, b, v[a])
                    soft = .5 * v + .5 * t / degree
                    v = np.where((np.linalg.norm(soft, axis=1) > np.linalg.norm(v, axis=1))[:, None], soft, v)
                lift[i] += v
            if step < 3:
                lift = over_time(lift, .8)
            lift[0] = lift[-1] = 0
        inv = np.linalg.inv(np.array(o.matrix_world))
        for k, p, up in zip(blocks, place, lift):
            q = p + up
            k.data.foreach_set('co', (q @ inv[:3, :3].T + inv[:3, 3]).ravel())
        left = max(float((want - height(t, p + up)[0]).max()) for t, p, up in zip(trees, place, lift))
        print('STRAP', ascii(name), 'sank by', round(float(max(sunk)), 3), 'now', round(left, 3))
