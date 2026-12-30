"""Build one Hush move from its number sheet. Writes a new scene only.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P build.py -- SHEET.json OUT.blend

Made from the desk lift the user accepted (timing-01 helpers, timing-02 motion, timing-03 buckle). See README.md.
"""
import json
from math import radians
from pathlib import Path
import sys

import bpy
from mathutils import Matrix
import numpy as np

HERE = Path(__file__).resolve().parent
sheet, target = map(Path, sys.argv[sys.argv.index('--') + 1:])
TARGET = target.resolve()
assert not TARGET.exists(), 'choose a new output file'
S = json.loads(sheet.read_text(encoding='utf8'))
RIG = '22 | Body rig'
BELT = ('Crossbody \u2022 front', 'Crossbody \u2022 rear', 'Buckle')
SCARF = ('Scarf \u2022 fold', 'Scarf \u2022 windward')
ARM = ('Shoulder Move.L', 'Upper FK.L', 'Bend FK.L', 'Forearm Roll.L', 'Wrist FK.L')
HEAD = ('Neck', 'Head')
JOINTS = ('Head', 'Shoulder.L', 'Elbow.L', 'Hand.L')

F = list(range(S['frames'][0], S['frames'][1] + 1))
H = S['hand']
HEAD_CLOCK, BODY_CLOCK = S['head']['clock'], S['body']['clock']
START, TOP, RAMP = H['lift_start'], H['turn_per_frame'], H['ramp_frames']
DIP, OVER, EARLY, LATE = H['dip'], H['overshoot'], H['roll_before'], H['roll_after']
HIPS_X, TILT, NOD, EYES = S['body']['lean'], S['head']['level'], S['head']['nod'], S['eyes']
WAVE = [(w['tail'], w['bend'], w['lag']) for w in S['scarf']['tails']]
PERIOD, TRAVEL = S['scarf']['period'], S['scarf']['travel']


def pchip(x, y, xs, ends=(None, None)):
    """Shape-preserving cubic: no wobble between keys, flat at turning points."""
    x, y = np.array(x, float), np.array(y, float)
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    m[0] = d[0] if ends[0] is None else ends[0]
    m[-1] = d[-1] if ends[1] is None else ends[1]
    out = []
    for v in xs:
        i = min(max(int(np.searchsorted(x, v, 'right')) - 1, 0), len(h) - 1)
        t = (v - x[i]) / h[i]
        out.append((2*t**3-3*t*t+1)*y[i] + (t**3-2*t*t+t)*h[i]*m[i] + (3*t*t-2*t**3)*y[i+1] + (t**3-t*t)*h[i]*m[i+1])
    return out


def rewrite(curve, frames, values):
    curve.keyframe_points.clear()
    curve.keyframe_points.add(len(frames))
    curve.keyframe_points.foreach_set('co', [v for pair in zip(frames, values) for v in pair])
    for p in curve.keyframe_points:
        p.interpolation = 'LINEAR'
    curve.update()


def cache(scene, names, frames):
    for name in names:
        shape = scene.objects[name].data.shape_keys
        assert not shape.use_relative
        for frame in frames:
            shape.eval_time = 10 * frame
            shape.keyframe_insert('eval_time', frame=frame)
        for p in shape.animation_data.action.fcurves.find('eval_time').keyframe_points:
            p.interpolation = 'LINEAR'


def wave(scene, frames):
    """Bend each tail in the picture plane without stretching it. Still at both joins, liveliest in the middle."""
    view = np.array(scene.camera.matrix_world)[:3, :3]
    up, axis = view[:, 1], view[:, 2] / np.linalg.norm(view[:, 2])
    smooth = lambda t: (lambda x: x**3 * (x * (6 * x - 15) + 10))(min(max(t, 0), 1))

    def turn(a, v):                              # rotate rows of v about the view axis by angles a
        c, s = np.cos(a)[:, None], np.sin(a)[:, None]
        return v * c + np.cross(axis, v) * s + axis * (v @ axis)[:, None] * (1 - c)

    for name, bend, lag in WAVE:
        obj = scene.objects[name]
        keys, n = obj.data.shape_keys.key_blocks, len(obj.data.vertices)
        travel = []
        for frame in frames:
            block = keys[frame]
            assert abs(block.frame - 10 * frame) < .1
            p = np.empty(n * 3)
            block.data.foreach_get('co', p)
            p = p.reshape(-1, 3)
            root = p[np.argsort(-p[:, 0])[:n // 20]].mean(0)
            reach = np.linalg.norm(p - root, axis=1)
            u = reach / reach.max()
            grid = np.linspace(0, 1, 25)
            mid = np.array([p[np.abs(u - g) < .05].mean(0) for g in grid])
            strength = smooth((frame - F[0]) / S['scarf']['fade_in']) * smooth((F[-1] - frame) / S['scarf']['fade_out'])
            phase = 2 * np.pi * (frame - F[0] - lag) / PERIOD

            def theta(v):                        # the tails point left, so a negative turn lifts the tip
                return -bend * strength * v**1.2 * (np.sin(phase - TRAVEL * v) + .2)

            steps = turn(theta((grid[1:] + grid[:-1]) / 2), np.diff(mid, axis=0))
            bent = np.vstack([mid[:1], mid[0] + np.cumsum(steps, 0)])
            along = lambda c: np.column_stack([np.interp(u, grid, c[:, i]) for i in range(3)])
            q = along(bent) + turn(theta(u), p - along(mid)) if strength else p
            block.data.foreach_set('co', q.ravel())
            tip = int(np.argmax(u))
            travel.append(float((q - p)[tip] @ up) * 448 / scene.camera.data.ortho_scale)
        print('WAVE', ascii(name), 'tip lift px', ' '.join(f'{t:.0f}' for t in travel), flush=True)


def raise_buckle(scene):
    """Lift the buckle off the strap so its inner ink line stays whole."""
    for block in scene.objects['Buckle'].data.shape_keys.key_blocks:
        p = np.array([x.co for x in block.data])
        n = np.linalg.svd(p - p.mean(0), full_matrices=False)[2][2]
        n *= -np.sign(n[1]) * S['buckle_raise']
        for x in block.data:
            x.co = np.array(x.co) + n
            if hasattr(x, 'handle_left'):
                x.handle_left, x.handle_right = np.array(x.handle_left) + n, np.array(x.handle_right) + n


ease = lambda t: (lambda x: x * x * (3 - 2 * x))(min(max(t, 0), 1))
track = lambda keys: np.array(pchip(*zip(*keys), F, (0, 0)))


bpy.ops.wm.open_mainfile(filepath=str((HERE / S['source']).resolve()))
scene = bpy.context.scene
rig = scene.objects[RIG]
action = rig.animation_data.action
named = lambda c, names: any(c.data_path.startswith(f'pose.bones["{b}"]') for b in names)
head_clock = pchip(*zip(*HEAD_CLOCK), F, (1, None))
body_clock = pchip(*zip(*BODY_CLOCK), F, (1, 1))

arms = {}
for c in action.fcurves:
    if named(c, ARM):
        arms.setdefault(c.data_path, []).append(c)
keyed = {}
for path, group in arms.items():
    pose = S['arm']['poses'][path.split('"')[1]]
    p = [np.array(v, float) for v in pose]
    for f, v in ((F[0], p[0]), (F[-1], p[-1])):   # the ends must meet the neighbouring clips
        assert np.allclose([c.evaluate(f) for c in group], v, atol=1e-5), ('end pose differs from the source', path, f)
    if 'quaternion' in path:
        for i in range(3):
            if p[i] @ p[i + 1] < 0:
                p[i + 1] *= -1
    free = 'Roll' not in path and 'Shoulder Move' not in path
    low, high = p[0] + free * DIP * (p[0] - p[1]), p[3] + free * OVER * (p[3] - p[2])
    keyed[path] = p, low, high, np.array([c.evaluate(F[-1]) - c.evaluate(F[-1] - 1) for c in group])


def turn_between(a, b):
    r = a.to_quaternion().rotation_difference(b.to_quaternion())
    return 2 * np.degrees(np.arccos(min(1, abs(r.w))))


def arm(path, sink, up, settle, roll):
    """Arm channels for one moment: how far sunk, how far along the lift, how far settled, how far rolled."""
    (p1, p2, p3, p4), low, high, _ = keyed[path]
    if 'Roll' in path:
        v = p1 + (p4 - p1) * roll
    elif up <= 0:
        v = p1 + (low - p1) * sink
    else:
        v = np.array([pchip(S['arm']['pose_places'], k, [up])[0] for k in zip(low, p2, p3, high)])
        v = v + (p4 - high) * settle
    return v / np.linalg.norm(v) if 'quaternion' in path else v


def pose_arm(*state):
    for path in arms:
        v = arm(path, *state)
        bone, prop = path.split('"')[1], path.split('.')[-1]
        if len(v) == len(getattr(rig.pose.bones[bone], prop)):
            setattr(rig.pose.bones[bone], prop, v)
        else:
            for c, x in zip(arms[path], v):
                getattr(rig.pose.bones[bone], prop)[c.array_index] = x
    bpy.context.view_layer.update()
    return [rig.pose.bones[b].matrix.copy() for b in ('Shoulder.L', 'Elbow.L', 'Hand.L')]


# Measure how far the joints turn along the lift, then play it at an even turning speed.
scene.frame_set((F[0] + F[-1]) // 2 - 1)
fine = np.linspace(0, 1, 121)
last, total = pose_arm(1, 1e-6, 0, EARLY), [0]
for u in fine[1:]:
    now = pose_arm(1, u, 0, EARLY + (1 - EARLY - LATE) * u)
    total.append(total[-1] + max(turn_between(a, b) for a, b in zip(last, now)))
    last = now
length = total[-1] / TOP + RAMP
print('SAVED lift turns %.0f degrees, takes %.1f frames from %d' % (total[-1], length, START), flush=True)


def lift(f):
    t, n = f - START, length
    if t <= 0 or t >= n:
        return float(t > 0)
    # Speed rises and falls smoothly over RAMP frames either side of an even middle.
    grid = np.linspace(0, n, 400)
    speed = np.array([ease(min(g, n - g) / RAMP) for g in grid])
    gone = np.concatenate([[0], np.cumsum((speed[1:] + speed[:-1]) / 2)])
    return float(np.interp(np.interp(t, grid, gone / gone[-1]) * total[-1], total, fine))


END = START + length
rows = {path: [] for path in arms}
for f in F:
    up = lift(f)
    settle = ease((f - END + 1) / H['settle_frames'])
    roll = EARLY * ease((f - H['roll_from']) / 12) + (1 - EARLY - LATE) * up + LATE * ease((f - END + 2) / 12)
    sink = .85 * ease((f - H['dip_from']) / 8) + .15 * ease((f - H['dip_from'] - 8) / 4)
    for path in arms:
        v = arm(path, sink, up, settle, roll if f < F[-1] else 1)
        rows[path].append(v + keyed[path][3] * (f - F[-1]) * ease((f - F[-1] + 6) / 6))
for path, group in arms.items():
    for j, c in enumerate(group):
        rewrite(c, F, [r[j] for r in rows[path]])

faces = list(scene.objects['22 | View correction'].animation_data.action.fcurves)
for obj in scene.objects:
    shape = getattr(obj.data, 'shape_keys', None)
    if shape and shape.animation_data and shape.animation_data.action:
        faces += [c for c in shape.animation_data.action.fcurves if c.data_path.startswith('key_blocks')]
faces += [c for c in action.fcurves if named(c, HEAD)]
body = [c for c in action.fcurves if not named(c, HEAD + ARM)] + list(scene.objects['Satchel'].animation_data.action.fcurves)
for curves, clock in ((faces, head_clock), (body, body_clock)):
    for c in curves:
        rewrite(c, F, [c.evaluate(t) for t in clock])

head = rig.pose.bones['Head']
for name, keys in EYES.items():
    path = f'pose.bones["Head"]["{name}"]'
    old = action.fcurves.find(path)
    if old:
        action.fcurves.remove(old)
    for f, v in zip(F, track(keys)):
        head[name] = float(min(max(v, -1), 1))
        head.keyframe_insert(f'["{name}"]', frame=f)

# The body leans away before the lift. Head levels to the viewer, dips, then tilts back.
view = scene.camera.matrix_world.to_3x3().normalized()
hips = rig.pose.bones['Root']
right, _, toward = (rig.matrix_world.to_3x3().inverted() @ view.col[i] for i in range(3))
extra = list(zip(track(HIPS_X), track(TILT), track(NOD)))
poses = {}
for f, (x, tilt, nod) in zip(F, extra):
    scene.frame_set(f)
    m = hips.matrix.copy()
    m.translation += right * x
    hips.matrix = m
    bpy.context.view_layer.update()
    m = head.matrix.copy()
    spot = Matrix.Translation(m.translation)
    turn = Matrix.Rotation(-radians(tilt), 4, toward) @ Matrix.Rotation(radians(nod), 4, right)
    if tilt or nod:
        head.matrix = spot @ turn @ spot.inverted() @ m
    poses[f] = tuple(hips.location), tuple(head.rotation_quaternion)
before = None
for f, (loc, q) in poses.items():
    if before is not None and np.dot(before, q) < 0:
        q = tuple(-v for v in q)
    before = q
    hips.location, head.rotation_quaternion = loc, q
    hips.keyframe_insert('location', frame=f)
    head.keyframe_insert('rotation_quaternion', frame=f)


def middle(obj):
    e = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh()
    v = np.mean([e.matrix_world @ p.co for p in m.vertices], 0); e.to_mesh_clear()
    return v


# Baked cloth is stored in scene space and ignores the added lean, so move those objects with the body.
scene.frame_set((F[0] + F[-1]) // 2 - 1)
cloth = [o for o in scene.objects if o.type in ('MESH', 'CURVE') and not o.hide_render and o.name.startswith(('Crossbody', 'Scarf', 'Buckle', 'Tunic', 'Satchel', 'Foldover', 'Pine hood', 'Boot'))]
was, there = {o: middle(o) for o in cloth}, hips.location.copy()
hips.location[0] += .1
bpy.context.view_layer.update()
fixed = [o for o in cloth if np.linalg.norm(middle(o) - was[o]) < .02]
hips.location = there
print('SAVED moved with the body:', [ascii(o.name) for o in fixed], flush=True)
for o in fixed:
    assert o.parent is None
    home = o.location.copy()
    for f, x in zip(F, track(HIPS_X)):
        o.location = home + rig.matrix_world.to_3x3() @ (right * x)
        o.keyframe_insert('location', frame=f)
for act in bpy.data.actions:
    for c in act.fcurves:
        for p in c.keyframe_points:
            p.interpolation = 'LINEAR'

cache(scene, SCARF, F)
wave(scene, F)
for name in BELT:                                # the belt shapes follow the retimed body
    shape = scene.objects[name].data.shape_keys
    rewrite(shape.animation_data.action.fcurves.find('eval_time'), F, [10 * t for t in body_clock])
raise_buckle(scene)
turns = []
for f in F:
    scene.frame_set(f)
    turns.append([rig.pose.bones[n].matrix.copy() for n in JOINTS])
steps = [(max((turn_between(p, q), n) for p, q, n in zip(x, y, JOINTS)), f) for x, y, f in zip(turns, turns[1:], F[1:])]
(fast, joint), at = max(steps)
print('SAVED fastest turn %.1f degrees a frame, %s at %d, limit %.1f' % (fast, joint, at, S['limits']['turn_per_frame']), flush=True)
assert fast < S['limits']['turn_per_frame'], 'too fast for the technical screen'
scene.frame_set(F[0])
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(TARGET), compress=True)
print('SAVED', len(body), 'body curves', len(faces), 'head curves', flush=True)
