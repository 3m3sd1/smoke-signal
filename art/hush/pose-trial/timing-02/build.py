"""Version 2 of the livelier lift: body moves in bursts, smooth fast hand, acting eyes. Writes a new copy only.

blender -b --factory-startup --disable-autoexec -P build.py -- bridge
"""
from math import radians
from pathlib import Path

import bpy
from mathutils import Matrix
import numpy as np

OUT = Path(__file__).resolve().parent
first = OUT.parent / 'timing-01/build.py'
exec(compile(first.read_text(encoding='utf8').split('route = sys.argv[')[0], str(first), 'exec'))   # pchip, rewrite, cache, wave
OUT = Path(__file__).resolve().parent

F = list(range(120, 163))
HEAD_CLOCK = ((120, 120), (123, 121.5), (131, 137), (162, 162))
BODY_CLOCK = ((120, 120), (123, 121), (131, 136), (139, 139), (149, 158), (162, 162))   # burst, hold, burst, settle
START = 135                                      # the lift begins here and lasts as long as the turning limit needs
TOP, RAMP = 14.0, 2.8                            # degrees per frame at full speed (screen limit 15), frames to reach it
DIP, OVER, EARLY, LATE = .8, .2, .2, .22         # hand dip, small rise past the end, wrist roll moved before and after the lift
HIPS_X = ((120, 0), (124, 0), (131, -.05), (138, -.07), (146, .015), (154, 0), (162, 0))
TILT = ((120, 0), (123, 0), (131, 7), (139, 7.5), (148, -1.5), (156, 0), (162, 0))       # face level to the viewer, then back
NOD = ((120, 0), (134, 0), (139, 4), (147, -2), (155, 0), (162, 0))                       # small dip before the lift
EYES = {
    'Blink': ((120, 0), (122, 0), (124, .75), (125, 1), (127, 1), (129, .5), (131, 0), (138, 0), (140, .85), (141, 1), (142, 1), (144, .35), (146, 0), (162, 0)),
    'Surprise': ((120, 0), (125, 0), (128, .5), (132, 1), (136, .95), (140, .5), (143, .5), (147, 1), (153, 1), (162, .975)),
    'Squint': ((120, 0), (134, 0), (138, .35), (143, .3), (146, 0), (162, 0)),
    'Gaze X': ((120, 0), (132, 0), (135, .5), (140, .5), (143, 0), (162, 0)),               # glance at the hand, back to the viewer in the blink
    'Gaze Y': ((120, 0), (125, 0), (131, .1), (133, .1), (136, -.3), (140, -.3), (145, .15), (152, .1), (162, .1)),
}
ease = lambda t: (lambda x: x * x * (3 - 2 * x))(min(max(t, 0), 1))
track = lambda keys: np.array(pchip(*zip(*keys), F, (0, 0)))


bpy.ops.wm.open_mainfile(filepath=str(SRC / 'bridge-context.blend'))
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
    p = [np.array([c.evaluate(f) for c in group]) for f in (P1, P2, P3, P4)]
    if 'quaternion' in path:
        for i in range(3):
            if p[i] @ p[i + 1] < 0:
                p[i + 1] *= -1
    free = 'Roll' not in path and 'Shoulder Move' not in path
    low, high = p[0] + free * DIP * (p[0] - p[1]), p[3] + free * OVER * (p[3] - p[2])
    keyed[path] = p, low, high, np.array([c.evaluate(P4) - c.evaluate(P4 - 1) for c in group])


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
        v = np.array([pchip((0, .22, .72, 1), k, [up])[0] for k in zip(low, p2, p3, high)])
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
scene.frame_set(140)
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
    settle = ease((f - END + 1) / 9)
    roll = EARLY * ease((f - 126) / 12) + (1 - EARLY - LATE) * up + LATE * ease((f - END + 2) / 12)
    sink = .85 * ease((f - 123) / 8) + .15 * ease((f - 131) / 4)
    for path in arms:
        v = arm(path, sink, up, settle, roll if f < P4 else 1)
        rows[path].append(v + keyed[path][3] * (f - P4) * ease((f - 156) / 6))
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
scene.frame_set(140)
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
scene.frame_set(120)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'bridge-context.blend'), compress=True)
print('SAVED', len(body), 'body curves', len(faces), 'head curves', flush=True)
