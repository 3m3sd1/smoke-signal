"""Build Landed from its number sheet: poses visited in order, starting and ending in Quiet. Writes a new scene only.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P build_landed.py -- SHEET.json OUT.blend
See README.md. The desk lift keeps its own builder, build.py.
"""
import json
from math import radians
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Quaternion
import numpy as np

HERE = Path(__file__).resolve().parent
args = sys.argv[sys.argv.index('--') + 1:]
DRY = 'speed' in args                            # only report turning speeds, save nothing
sheet, target = map(Path, args[:2])
TARGET = target.resolve()
assert not TARGET.exists(), 'choose a new output file'
S = json.loads(sheet.read_text(encoding='utf8'))
ARM = ('Shoulder Move.L', 'Upper FK.L', 'Bend FK.L', 'Forearm Roll.L', 'Wrist FK.L')
JOINTS = ('Head', 'Shoulder.L', 'Elbow.L', 'Hand.L')
STRAP = ('Crossbody \u2022 front', 'Crossbody \u2022 rear')
F = list(range(S['frames'][0], S['frames'][1] + 1))
ease = lambda t: (lambda x: x * x * (3 - 2 * x))(min(max(t, 0), 1))


def track(keys):
    """Shape-preserving cubic through the keys: no wobble, flat at turning points and at both ends."""
    x, y = np.array(keys, float).T
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    out = []
    for v in F:
        i = min(max(int(np.searchsorted(x, v, 'right')) - 1, 0), len(h) - 1)
        t = (v - x[i]) / h[i]
        out.append((2*t**3-3*t*t+1)*y[i] + (t**3-2*t*t+t)*h[i]*m[i] + (3*t*t-2*t**3)*y[i+1] + (t**3-t*t)*h[i]*m[i+1])
    return np.array(out)


bpy.ops.wm.open_mainfile(filepath=str((HERE / S['source']).resolve()))
scene = bpy.context.scene
rig = scene.objects['22 | Body rig']
P = rig.pose.bones
action = rig.animation_data.action
update = bpy.context.view_layer.update
scene.frame_start, scene.frame_end = F[0], F[-1]
shown = [o for o in scene.objects if o.type in ('MESH', 'CURVE') and o.name != 'Tunic' and not o.name.startswith('Calm eye') and not o.hide_viewport]
for o in shown:                                  # not needed while posing; four times quicker without them
    o.hide_viewport = True


def evaluated(obj):
    e = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = e.to_mesh()
    v = np.empty(len(m.vertices) * 3, np.float32)
    m.vertices.foreach_get('co', v)
    w = np.array(e.matrix_world)
    e.to_mesh_clear()
    return v.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]


def turn_between(a, b):
    return np.degrees(2 * np.arccos(min(1, abs(a.to_quaternion().rotation_difference(b.to_quaternion()).w))))


# --- Quiet underneath: skip its glance, which would fight the smile.
a, b = S['head']['skip_glance']
for c in action.fcurves:
    if any(c.data_path.startswith(f'pose.bones["{n}"]') for n in ('Neck', 'Head')):
        va, vb = c.evaluate(a), c.evaluate(b)
        for p in c.keyframe_points:
            if a < p.co[0] < b:
                p.co[1] = va + (vb - va) * ease((p.co[0] - a) / (b - a))
        c.update()


def channels():
    out = {}
    for n in ARM:
        b = P[n]
        out[n] = np.array(b.location if 'Move' in n else b.rotation_quaternion if n in ('Upper FK.L', 'Wrist FK.L') else b.rotation_euler)
    return out


def blend(p, q, t):
    """Between two arm poses. t may pass 1 for the overshoot."""
    out = {}
    for n in ARM:
        x, y = p[n], q[n]
        if len(x) == 4:
            x, y = Quaternion(x).normalized(), Quaternion(y).normalized()
            if x.dot(y) < 0:
                y = -y
            axis, angle = (x.inverted() @ y).to_axis_angle()
            out[n] = np.array(x @ Quaternion(axis, angle * t))
        else:
            v = x + (y - x) * t
            if 'Move' in n:
                v = v * min(1, .149 / max(np.linalg.norm(v), 1e-9))     # the shoulder's own limit
            out[n] = v
    return out


def set_arm(v):
    for n in ARM:
        b = P[n]
        if 'Move' in n:
            b.location = v[n]
        elif len(v[n]) == 4:
            b.rotation_quaternion = v[n]
        else:
            b.rotation_euler = v[n]


base_arm = {}
for f in F:
    scene.frame_set(f)
    base_arm[f] = channels()

# --- Arm: every move turns evenly, with soft or sharp ends, a small overshoot and a settle.
poses = {k: {n: np.array(v) for n, v in p.items()} for k, p in S['arm']['poses'].items()}
rows, before = {f: base_arm[f] for f in F}, None
for move in S['arm']['moves']:
    at = move['start']
    goal = lambda f: base_arm[f] if move['to'] == 'rest' else poses[move['to']]
    fine, total, last = np.linspace(0, 1, 81), [0], None
    scene.frame_set(at)
    for u in fine:
        set_arm(blend(before or base_arm[at], goal(at), u))
        update()
        now = [P[n].matrix.copy() for n in JOINTS[1:]]
        if last:
            total.append(total[-1] + max(turn_between(x, y) for x, y in zip(last, now)))
        last = now
    ri, ro = move['ramp_in'], move['ramp_out']
    n = total[-1] / move['turn_per_frame'] + (ri + ro) / 2
    grid = np.linspace(0, n, 400)
    speed = np.array([min(ease(g / ri), ease((n - g) / ro)) for g in grid])
    gone = np.concatenate([[0], np.cumsum((speed[1:] + speed[:-1]) / 2)])
    over = move['overshoot']
    print('MOVE to %s: turns %.0f degrees, frames %d to %.1f' % (move['to'], total[-1], at, at + n), flush=True)
    for f in F:
        if f >= at:
            t = f - at
            if 'steps' in move:                  # exact share of the turn on each frame after the start: no easing
                u = float(np.interp(move['steps'][min(max(t - 1, 0), len(move['steps']) - 1)] * total[-1], total, fine)) if t else 0.
            elif t < n:
                u = float(np.interp(np.interp(t, grid, gone / gone[-1]) * total[-1], total, fine)) * (1 + over)
            else:
                u = 1 + over * (1 - ease((t - n) / move['settle']))
            rows[f] = blend(before or base_arm[f], goal(f), u)
    before = None if move['to'] == 'rest' else poses[move['to']]

# --- Body, head and strap, laid over Quiet frame by frame.
view = (rig.matrix_world.to_3x3().inverted() @ scene.camera.matrix_world.to_3x3()).normalized()
across, _, toward = (view.col[i].copy() for i in range(3))
lean, pitch, drop = (track(S['body'][k]) for k in ('lean', 'pitch', 'drop'))
hop = np.zeros(len(F))
for a, b, height in S['body']['hops']:           # up and down like a thrown ball
    t = (np.array(F) - a) / (b - a)
    hop += np.where((t > 0) & (t < 1), 4 * height * t * (1 - t), 0)
assert drop.min() > -1e-6, 'hips above standing height lock the legs: use hop'
tilt, nod = (track(S['head'][k]) for k in ('tilt', 'nod'))


def about(bone, turn):
    m = bone.matrix.copy()
    t = Matrix.Translation(m.translation)
    bone.matrix = t @ turn @ t.inverted() @ m
    update()


if DRY:
    scene.objects['Tunic'].hide_viewport = True
tunic, straps = scene.objects['Tunic'], [scene.objects[n] for n in STRAP]
near, keep, turns = {}, {}, []
for i, f in enumerate(F):
    scene.frame_set(f)
    moved = not DRY and max(abs(lean[i]) / 10, abs(pitch[i]) / 10, abs(drop[i]), abs(hop[i])) > 1e-5
    old = evaluated(tunic) if moved else None
    root = P['Root'].matrix.copy()               # a hop lifts the whole body, feet too
    root.translation.z += hop[i]
    P['Root'].matrix = root
    update()
    pelvis = P['Pelvis'].matrix.copy()
    pelvis.translation.z -= drop[i]
    P['Pelvis'].matrix = pelvis
    update()
    about(P['Torso'], Matrix.Rotation(radians(lean[i]), 4, 'Y') @ Matrix.Rotation(radians(pitch[i]), 4, 'X'))
    about(P['Head'], Matrix.Rotation(-radians(tilt[i]), 4, toward) @ Matrix.Rotation(radians(nod[i]), 4, across))
    if moved:                                    # the strap is baked in scene space: carry it on the tunic under it
        shift = evaluated(tunic) - old
        for o in straps:
            block = o.data.shape_keys.key_blocks[f]
            assert abs(block.frame - 10 * f) < .1
            v = np.empty(len(o.data.vertices) * 3)
            block.data.foreach_get('co', v)
            v = v.reshape(-1, 3)
            w = np.array(o.matrix_world)
            world = v @ w[:3, :3].T + w[:3, 3]
            if o not in near:                    # the same tunic points every frame, so it cannot flicker
                spots = old[::3]
                idx, g = [], []
                for x in world:
                    d = np.linalg.norm(spots - x, axis=1)
                    k = np.argpartition(d, 24)[:24]
                    idx.append(k * 3)
                    g.append(1 / (d[k] + .03) ** 2)
                g = np.array(g)
                near[o] = np.array(idx), g / g.sum(1, keepdims=True)
            idx, g = near[o]
            world = world + (shift[idx] * g[:, :, None]).sum(1)
            block.data.foreach_set('co', ((world - w[:3, 3]) @ np.linalg.inv(w[:3, :3]).T).ravel())
    set_arm(rows[f])
    update()
    turns.append([P[n].matrix.copy() for n in JOINTS])
    keep[f] = {n: P[n].matrix_basis.copy() for n in ('Root', 'Pelvis', 'Torso', 'Head')}

steps = [(max((turn_between(p, q), n) for p, q, n in zip(x, y, JOINTS)), f) for x, y, f in zip(turns, turns[1:], F[1:])]
print('TURNS', ' '.join(f'{f}:{v:.0f}{n[0]}' for (v, n), f in steps if v > 5), flush=True)
(fast, joint), at = max(steps)
print('SAVED fastest turn %.1f degrees a frame, %s at %d' % (fast, joint, at), flush=True)
if DRY:
    sys.stdout.flush()
    raise SystemExit

for n in ('Root', 'Pelvis', 'Torso', 'Head', *ARM):
    b, last = P[n], None
    props = ['location'] if 'Move' in n else ['rotation_quaternion' if b.rotation_mode == 'QUATERNION' else 'rotation_euler']
    if n in ('Root', 'Pelvis', 'Torso'):
        props.append('location')
    for f in F:
        for prop in props:
            if n in ARM:
                v = rows[f][n]
            elif prop == 'location':
                v = keep[f][n].translation
            else:
                v = keep[f][n].to_quaternion() if 'quat' in prop else keep[f][n].to_euler(b.rotation_mode)
            if prop == 'rotation_quaternion':
                v = np.array(v)
                if last is not None and last @ v < 0:
                    v = -v
                last = v
            setattr(b, prop, v)
            b.keyframe_insert(prop, frame=f)

# --- Eyes over Quiet's own. A smile leaves no room for its blink or gaze.
head = P['Head']
eyes = {k: track(v) for k, v in S['eyes'].items()}
base = {}
for k in (*eyes, 'Blink', 'Gaze X', 'Gaze Y'):
    c = action.fcurves.find(f'pose.bones["Head"]["{k}"]')
    base[k] = [c.evaluate(f) if c else head[k] for f in F]
for k, own in base.items():
    for i, f in enumerate(F):
        free = 1 if k in eyes else 1 - eyes['Happy'][i]
        head[k] = float(min(max(own[i] * free + (eyes[k][i] if k in eyes else 0), -1), 1))
        head.keyframe_insert(f'["{k}"]', frame=f)

if S.get('eye_set') == 'kling':                   # round open eyes and Kling's smile, see kling_eyes.py
    sys.path.insert(0, str(HERE))
    from kling_eyes import install
    install(scene)
if S.get('collar') == 'clear':                    # shoulders give way under the scarf, see collar_clearance.py
    sys.path.insert(0, str(HERE))
    import collar_clearance
    collar_clearance.install(scene)

# The expression controls stop at 1, so size is added by scaling each eye about its own middle.
wide, tall, spots = track(S['eye_width']), track(S['eye_height']), {}
for i, f in enumerate(F):
    scene.frame_set(f)
    for n in ('Calm eye', 'Calm eye.001'):
        e = scene.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get())
        m = e.to_mesh()
        v = np.array([x.co for x in m.vertices])
        e.to_mesh_clear()
        spots[n, f] = (v.min(0) + v.max(0)) / 2
for (n, f), c in spots.items():
    x, z = wide[f - F[0]], tall[f - F[0]]
    o = scene.objects[n]
    o.scale = (x, 1, z)
    o.location = (c[0] * (1 - x), -.06 * max(x - 1, z - 1), c[2] * (1 - z))
    o.keyframe_insert('scale', frame=f)
    o.keyframe_insert('location', frame=f)

fist = scene.objects['Glove.001'].data.shape_keys.key_blocks['Closed fist']
for f, v in zip(F, track(S['fist'])):
    fist.value = v
    fist.keyframe_insert('value', frame=f)

# --- Scarf tails, as in the desk lift: bent in the picture plane without stretching.
cam = np.array(scene.camera.matrix_world)[:3, :3]
axis = cam[:, 2] / np.linalg.norm(cam[:, 2])
strength = track(S['scarf']['strength'])


def turn(a, v):
    c, s = np.cos(a)[:, None], np.sin(a)[:, None]
    return v * c + np.cross(axis, v) * s + axis * (v @ axis)[:, None] * (1 - c)


for tail in S['scarf']['tails']:
    obj = scene.objects[tail['tail']]
    for i, f in enumerate(F):
        if strength[i] < 1e-6:
            continue
        block = obj.data.shape_keys.key_blocks[f]
        p = np.empty(len(obj.data.vertices) * 3)
        block.data.foreach_get('co', p)
        p = p.reshape(-1, 3)
        root = p[np.argsort(-p[:, 0])[:len(p) // 20]].mean(0)
        reach = np.linalg.norm(p - root, axis=1)
        u, grid = reach / reach.max(), np.linspace(0, 1, 25)
        mid = np.array([p[np.abs(u - g) < .05].mean(0) for g in grid])
        phase = 2 * np.pi * (f - F[0] - tail['lag']) / S['scarf']['period']
        theta = lambda v: -tail['bend'] * strength[i] * v**1.2 * (np.sin(phase - S['scarf']['travel'] * v) + .2)
        bent = np.vstack([mid[:1], mid[0] + np.cumsum(turn(theta((grid[1:] + grid[:-1]) / 2), np.diff(mid, axis=0)), 0)])
        along = lambda c: np.column_stack([np.interp(u, grid, c[:, k]) for k in range(3)])
        block.data.foreach_set('co', (along(bent) + turn(theta(u), p - along(mid))).ravel())

for act in bpy.data.actions:
    for c in act.fcurves:
        for p in c.keyframe_points:
            p.interpolation = 'LINEAR'
for o in shown:
    o.hide_viewport = False
for (v, n), f in steps:                          # "fast": left-arm frames the user allowed above the usual limit
    windows = [w for w in S['limits'].get('fast', ()) if w['frames'][0] <= f <= w['frames'][1] and n != 'Head']
    top = max([S['limits']['turn_per_frame'], *(w['turn_per_frame'] for w in windows)])
    assert S['limits'].get('none') or v < top, f'too fast: {n} turns {v:.1f} degrees at {f}, limit {top}'
scene.frame_set(F[0])
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(TARGET), compress=True)
