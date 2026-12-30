"""Let the scarf collar ride up softly over a raised sleeve. The user's idea, 28 December 2026.

install(scene, frames, amount) bakes one collar shape per frame into an open copy, never the master. Cloth only moves where a sleeve pushes further
into it than it does on the first and last frame (those are the finished loops, so the joins stay as they are). The push is spread over the
cloth around it and over neighbouring frames, so there is no crease and no flicker. amount (0 to 1 per frame) limits it to the reach. The lining moves with the collar.
"""
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

CUFFS = ('Gauntlet', 'Gauntlet.001')
SCARF, LINING, TUNIC = 'Scarf \u2022 bias folds', 'Scarf \u2022 pine lining', 'Tunic'
GAP, DEEPEST = .025, .30
KEY = 'Sleeve give'


def over_time(v, sigma):
    k = np.exp(-.5 * (np.arange(-4, 5) / sigma) ** 2)
    k /= k.sum()
    at = np.clip(np.arange(len(v))[:, None] + np.arange(-4, 5), 0, len(v) - 1)
    return np.einsum('ij...,j->i...', v[at], k)


def world(o, co):
    w = np.array(o.matrix_world)
    return co @ w[:3, :3].T + w[:3, 3]


def coords(vertices):
    v = np.empty(len(vertices) * 3)
    vertices.foreach_get('co', v)
    return v.reshape(-1, 3)


def install(scene, frames, amount, rounds=3):
    scarf, lining, tunic = (scene.objects[n] for n in (SCARF, LINING, TUNIC))
    base, base_in = coords(scarf.data.vertices), coords(lining.data.vertices)
    edges = np.empty(len(scarf.data.edges) * 2, 'i')
    scarf.data.edges.foreach_get('vertices', edges)
    a, b = edges[::2], edges[1::2]
    degree = np.bincount(edges, minlength=len(base))[:, None]

    def spread(v, times):
        for _ in range(times):
            t = np.zeros_like(v)
            np.add.at(t, a, v[b])
            np.add.at(t, b, v[a])
            v = .5 * v + .5 * t / degree
        return v

    names = {g.index: g.name.split('.')[0] for g in tunic.vertex_groups}
    sleeve = np.array([sum(g.weight for g in v.groups if names[g.group] in ('Shoulder', 'Elbow', 'Forearm Base')) for v in tunic.data.vertices] + [1.])      # last: the cuffs
    hidden = [m for m in tunic.modifiers if m.type in ('SOLIDIFY', 'BEVEL') and m.show_viewport]
    for m in hidden:
        m.show_viewport = False
    count, trees, places, turns, inner = len(tunic.data.vertices), [], [], [], []
    for f in frames:
        scene.frame_set(f)
        graph = bpy.context.evaluated_depsgraph_get()
        e = tunic.evaluated_get(graph)
        p = world(e, coords(e.data.vertices))
        e.data.calc_loop_triangles()
        t = np.empty(len(e.data.loop_triangles) * 3, 'i')
        e.data.loop_triangles.foreach_get('vertices', t)
        t = t.reshape(-1, 3)
        kd = KDTree(count + sum(len(scene.objects[c].data.vertices) for c in CUFFS))
        for i in range(count):
            kd.insert(p[i], i)
        for c in CUFFS:                              # the cuffs push the cloth too
            c = scene.objects[c].evaluated_get(graph)
            c.data.calc_loop_triangles()
            q, tc = world(c, coords(c.data.vertices)), np.empty(len(c.data.loop_triangles) * 3, 'i')
            c.data.loop_triangles.foreach_get('vertices', tc)
            for i in range(0, len(q), max(1, len(q) // 400)):
                kd.insert(q[i], count)
            t = np.concatenate((t, tc.reshape(-1, 3) + len(p)))
            p = np.concatenate((p, q))
        kd.balance()
        trees.append((BVHTree.FromPolygons(p.tolist(), t.tolist(), all_triangles=True), kd))
        places.append(world(scarf, base))
        turns.append(np.array(scarf.matrix_world)[:3, :3])
        inner.append((world(lining, base_in), np.array(lining.matrix_world)[:3, :3]))

    def need(i, at):
        tree, kd = trees[i]
        out = np.zeros_like(at)
        for j, x in enumerate(at):
            hit, normal, _, _ = tree.find_nearest(x, DEEPEST)
            if hit is None or sleeve[kd.find(hit)[1]] < .35:
                continue
            side = (x - np.array(hit)) @ np.array(normal)
            if side < GAP:
                out[j] = np.array(normal) * (GAP - side)
        return out

    n = len(frames)
    first, last = need(0, places[0]), need(n - 1, places[-1])
    rest = [np.linalg.norm(x, axis=1) for x in (first, last)]
    give = np.zeros((n, *base.shape))           # in the scarf's own space, so it turns with the chest
    worst = np.zeros(n)
    for step in range(rounds):
        for i in range(n):
            push = need(i, places[i] + give[i] @ turns[i].T)
            size = np.linalg.norm(push, axis=1)
            allowed = np.maximum(*rest)
            keep = np.clip((size - allowed) / np.maximum(size, 1e-6), 0, 1)[:, None]
            push *= keep
            if step == 0:
                worst[i] = np.linalg.norm(push, axis=1).max()
            local = push @ np.linalg.inv(turns[i]).T
            soft = spread(local, 14)
            peak, was = np.linalg.norm(soft, axis=1).max(), np.linalg.norm(local, axis=1).max()
            give[i] += soft * min(2.2, was / peak if peak > 1e-6 else 0)
        give = over_time(give, 1.1)
    give *= np.asarray(amount)[:, None, None]
    left = [float((np.linalg.norm(need(i, places[i] + give[i] @ turns[i].T), axis=1) - np.maximum(*rest)).max()) for i in range(n)]
    for m in hidden:
        m.show_viewport = True

    kd = KDTree(len(base))
    for j, x in enumerate(places[0]):
        kd.insert(x, j)
    kd.balance()
    follow = np.array([kd.find(x)[1] for x in inner[0][0]])
    for o, rest_co, move in ((scarf, base, give),
                             (lining, base_in, np.array([(give[i][follow] @ turns[i].T) @ np.linalg.inv(inner[i][1]).T for i in range(n)]))):
        o.shape_key_add(name='Rest', from_mix=False)
        for i, f in enumerate(frames):
            block = o.shape_key_add(name=f'{KEY} {f:03d}', from_mix=False)
            block.data.foreach_set('co', (rest_co + move[i]).ravel())
        for i, f in enumerate(frames):
            block = o.data.shape_keys.key_blocks[f'{KEY} {f:03d}']
            for k, v in ((f - 1, 0.), (f, 1.), (f + 1, 0.)):
                block.value = v
                block.keyframe_insert('value', frame=k)
        for c in o.data.shape_keys.animation_data.action.fcurves:
            for p in c.keyframe_points:
                p.interpolation = 'LINEAR'
    size = np.linalg.norm(give, axis=2).max(1)
    print('SCARF sleeve pushed in', ' '.join(f'{x * 100:.0f}' for x in worst))
    print('SCARF cloth gives', ' '.join(f'{x * 100:.0f}' for x in size), '| still in', round(max(left), 3), 'at', int(np.argmax(left)))
