"""An accepted move that begins in Quiet, laid over any other part of the loop.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P overlay.py -- quiet-attention-NNN|quiet-landed-NNN [same]
The move starts on loop frame NNN + 1. Writes work/working/NAME.blend: the whole Quiet loop with the move over those frames (frame 299 is frame 1).
What is laid over is the difference between the accepted scene and Quiet on the same frames, so both ends meet the loops exactly.
'same' compares the result with the accepted scene; only meaningful at the accepted start point, 119. Accepted scenes are only read.
"""
from pathlib import Path
import pickle
import sys

import bpy
import numpy as np
from mathutils import Quaternion

HERE = Path(__file__).resolve().parent
W, SHINE = HERE / 'work/working', HERE / 'work/shine'
name = sys.argv[sys.argv.index('--') + 1]
START = int(name[-3:]) + 1
MOVE, SPAN, END = ('lift', (120, 162), 'attention') if name.startswith('quiet-attention') else ('landed', (120, 219), 'quiet')
N = SPAN[1] - SPAN[0] + 1
GLANCE = (183, 227)                              # Landed was built with Quiet's glance here taken out of the head
wrap = lambda f: (f - 1) % 298 + 1
FR = [wrap(START + u) for u in range(N)]
HEAD = tuple(f'pose.bones["{b}"].rotation_quaternion' for b in ('Neck', 'Head'))


def ease(t):
    t = min(1., max(0., t))
    return t * t * (3 - 2 * t)


def cloth(s):
    """Shapes stored frame by frame."""
    return [o for o in s.objects if getattr(o.data, 'shape_keys', None) and not o.data.shape_keys.use_relative]


def bent(o):
    return hasattr(o.data.shape_keys.key_blocks[0].data[0], 'handle_left')


def coords(block, handles):
    out = []
    for prop in ('co', *(('handle_left', 'handle_right') if handles else ())):
        v = np.empty(len(block.data) * 3, np.float32)
        block.data.foreach_get(prop, v)
        out.append(v)
    return np.concatenate(out)


def owners(s):
    for o in s.objects:
        yield ('O', o.name), o
        if getattr(o.data, 'shape_keys', None):
            yield ('K', o.name), o.data.shape_keys


def dump(key, frames):
    """Every animated value and every stored cloth shape of a finished scene. Our own cache, only to save time."""
    path = SHINE / f'{key}.blend'
    store = W / f'overlay-{key}-{path.stat().st_mtime_ns}.pickle'
    if store.exists():
        return pickle.loads(store.read_bytes())
    bpy.ops.wm.open_mainfile(filepath=str(path))
    s = bpy.context.scene
    values, shapes = {}, {}
    for who, idb in owners(s):
        if idb.animation_data and idb.animation_data.action:
            for c in idb.animation_data.action.fcurves:
                if c.data_path != 'eval_time':
                    values[who, c.data_path, c.array_index] = {f: c.evaluate(f) for f in frames}
    for o in cloth(s):
        k = o.data.shape_keys
        c = k.animation_data.action.fcurves.find('eval_time') if k.animation_data and k.animation_data.action else None
        shapes[o.name] = {}
        for f in frames:
            t = min(298., max(1., (c.evaluate(f) if c else 10 * f) / 10))
            a = int(t)
            assert abs(k.key_blocks[a].frame - 10 * a) < .1, (o.name, a)
            v = coords(k.key_blocks[a], bent(o))
            if t - a > 1e-4:
                v = v + (coords(k.key_blocks[a + 1], bent(o)) - v) * (t - a)
            shapes[o.name][f] = v
    out = dict(values=values, shapes=shapes)
    store.write_bytes(pickle.dumps(out, protocol=4))
    return out


LOOP = range(1, 299)
quiet, move = dump('quiet', LOOP), dump(MOVE, range(SPAN[0], SPAN[1] + 1))
end = dump('attention', LOOP) if END == 'attention' else quiet
bpy.ops.wm.open_mainfile(filepath=str(W / 'quiet-ends.blend'))
s = bpy.context.scene
things = dict(owners(s))


def still(key):
    """A value Quiet never animates."""
    who, path, i = key
    try:
        v = things[who].path_resolve(path)
    except ValueError:
        return 0.                                # an expression Quiet has never used
    return float(v[i]) if hasattr(v, '__len__') else float(v)


keys = {k for d in (move, end) for k in d['values']}
rest = {k: still(k) for k in keys}
get = lambda d, k, f: d['values'][k][f] if k in d['values'] else rest[k]
towards = [ease((u - N * .45) / (N * .55 - 1)) if END == 'attention' else 0. for u in range(N)]      # measured from Quiet at first, from Attention at the end
edge = [ease(min(u, N - 1 - u) / 7) for u in range(N)]
# Landed's fist passes close to strap and buckle: his sway eases to the accepted one before the slam, so the middle is the accepted move itself
settled = [ease(min(u, N - 1 - u) / 20) if MOVE == 'landed' else 0. for u in range(N)]
new = {}


def glance_free(d, k4, u, f):
    """Head turn with the loop's glance taken out; for Landed only."""
    a, b = GLANCE
    q = lambda g: Quaternion([get(d, k, g) for k in k4]).normalized()
    if not a < f < b:
        return q(f)
    p, r = q(a), q(b)
    return p.slerp(-r if p.dot(r) < 0 else r, ease((f - a) / (b - a)))


def slerp(p, r, w):
    return p.slerp(-r if p.dot(r) < 0 else r, w)


for k in sorted(keys, key=str):
    who, path, i = k
    if path.endswith('rotation_quaternion'):
        if i:
            continue
        k4 = [(who, path, j) for j in range(4)]
        q = lambda d, f: Quaternion([get(d, x, f) for x in k4]).normalized()
        out, last = [], None
        hold = MOVE == 'landed' and path in HEAD
        for u, f in enumerate(FR):
            g = SPAN[0] + u
            was = glance_free(quiet, k4, u, g) if hold else q(quiet, g)
            here = q(quiet, f)
            if hold:                             # no glance of its own in the middle of the cheer
                here = slerp(here, glance_free(quiet, k4, u, f), edge[u])
            here = slerp(here, was, settled[u])
            v = here @ was.inverted() @ q(move, g)
            if towards[u]:
                v = slerp(v, q(end, f) @ q(end, g).inverted() @ q(move, g), towards[u])
            v = -v if last and last.dot(v) < 0 else v
            last = v
            out.append(v)
        if max(abs(v.rotation_difference(q(quiet, f)).angle) % 6.28318 for v, f in zip(out, FR)) > 2e-4:
            for j in range(4):
                new[k4[j]] = [v[j] for v in out]
        continue
    out = []
    for u, f in enumerate(FR):
        g = SPAN[0] + u
        if '["Head"]["' in path:                 # the face belongs to the move, and hands over at both ends
            v = get(move, k, g)
            v += (get(quiet, k, f) - get(quiet, k, g)) * (1 - ease(u / 7))
            v += (get(end, k, f) - get(end, k, g)) * ease((u - N + 8) / 7)
            v = min(1., max(-1., v))
        else:
            v = get(move, k, g) + (get(quiet, k, f) - get(quiet, k, g)) * (1 - settled[u])
            v += (get(end, k, f) + get(move, k, g) - get(end, k, g) - v) * towards[u]
        out.append(v)
    if max(abs(v - get(quiet, k, f)) for v, f in zip(out, FR)) > 1e-6:
        new[k] = out
print('CHANGED', len(new), 'channels:', sorted({ascii(k[0][1] + ' ' + k[1])[1:-1] for k in new})[:40], flush=True)
for (who, path, i), out in new.items():
    idb = things[who]
    if path.startswith('pose.bones["Head"]["') and path.split('"')[3] not in idb.pose.bones['Head']:
        idb.pose.bones['Head'][path.split('"')[3]] = 0.
    if not idb.animation_data:
        idb.animation_data_create()
    if not idb.animation_data.action:
        idb.animation_data.action = bpy.data.actions.new(who[1] + ' | move')
    act = idb.animation_data.action
    c = act.fcurves.find(path, index=i)
    if c is None:                                # Quiet leaves this alone: hold its value all round the loop
        c = act.fcurves.new(path, index=i)
        c.keyframe_points.add(298)
        c.keyframe_points.foreach_set('co', [v for f in LOOP for v in (f, rest[who, path, i])])
    at = {round(p.co[0]): p for p in c.keyframe_points}
    for f, v in zip(FR, out):
        at[f].co[1] = v
    for p in c.keyframe_points:
        p.interpolation = 'LINEAR'
    c.update()
for o in cloth(s):
    q, m = quiet['shapes'][o.name], move['shapes'][o.name]
    big = 0.
    for u, f in enumerate(FR):
        d = m[SPAN[0] + u] - q[SPAN[0] + u] + (q[SPAN[0] + u] - q[f]) * settled[u]
        big = max(big, float(abs(d).max()))
        if abs(d).max() < 1e-6:
            continue
        block = o.data.shape_keys.key_blocks[f]
        assert abs(block.frame - 10 * f) < .1
        v = coords(block, bent(o)) + d
        n = len(block.data) * 3
        block.data.foreach_set('co', v[:n])
        if bent(o):
            block.data.foreach_set('handle_left', v[n:2 * n])
            block.data.foreach_set('handle_right', v[2 * n:])
    print('CLOTH', ascii(o.name), 'moves up to', round(big, 3), flush=True)
bpy.context.view_layer.update()
rig = s.objects['22 | Body rig']
LOOK = ('Head', 'Torso', 'Pelvis', 'Shoulder.L', 'Elbow.L', 'Hand.L', 'Hand.R', 'Ankle.L', 'Ankle.R')


def shape(names, frames):
    out = {}
    for f in frames:
        bpy.context.scene.frame_set(f)
        r = bpy.context.scene.objects['22 | Body rig'].pose.bones
        out[f] = {b: r[b].matrix.copy() for b in LOOK}
        g = bpy.context.evaluated_depsgraph_get()
        for n in names:
            e = bpy.context.scene.objects[n].evaluated_get(g)
            m = e.to_mesh()
            v = np.empty(len(m.vertices) * 3, np.float32)
            m.vertices.foreach_get('co', v)
            w = np.array(e.matrix_world)
            out[f][n] = v.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]
            e.to_mesh_clear()
    return out


SURFACES = ('Calm eye', 'Calm eye.001', 'Crossbody \u2022 front', 'Buckle', 'Scarf \u2022 fold', 'Scarf \u2022 windward', 'Glove.001', 'Pine hood') if 'same' in sys.argv else ()
pick = range(N) if 'same' not in sys.argv else sorted({*range(0, N, max(1, N // 12)), N - 1})
mine = shape(SURFACES, [FR[u] for u in pick])
turn = lambda a, b: (lambda x: min(x, 360 - x))(np.degrees(a.to_quaternion().rotation_difference(b.to_quaternion()).angle))
if 'same' not in sys.argv:
    print('HAND moves', ' '.join(f"{100 * (mine[a]['Hand.L'].translation - mine[b]['Hand.L'].translation).length:.0f}" for a, b in zip(FR, FR[1:])))
s.frame_start, s.frame_end = 1, 298
s.frame_set(FR[0])
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(W / f'{name}.blend'), compress=True)
print('SAVED', name, flush=True)
# the ends against the loops
for f, key in ((FR[0], 'quiet'), (FR[-1], END)):
    bpy.ops.wm.open_mainfile(filepath=str(SHINE / f'{key}.blend'))
    loop = shape((), [f])[f]
    me = mine.get(f)
    print('JOIN', f, key, 'off by', max(round((me[b].translation - loop[b].translation).length, 4) for b in LOOK), 'and', max(round(turn(me[b], loop[b]), 2) for b in LOOK), 'degrees', flush=True)
if 'same' in sys.argv:
    bpy.ops.wm.open_mainfile(filepath=str(SHINE / f'{MOVE}.blend'))
    old = shape(SURFACES, [SPAN[0] + u for u in pick])
    for n in (*LOOK, *SURFACES):
        a, b = [mine[FR[u]][n] for u in pick], [old[SPAN[0] + u][n] for u in pick]
        d = [round(float(np.linalg.norm(x - y, axis=1).max()), 4) if n in SURFACES else round((x.translation - y.translation).length, 4) for x, y in zip(a, b)]
        print('SAME', ascii(n), max(d), 'worst at', list(pick)[int(np.argmax(d))], '' if n in SURFACES else f'{max(turn(x, y) for x, y in zip(a, b)):.2f} degrees', flush=True)
