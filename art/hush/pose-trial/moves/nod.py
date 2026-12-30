"""Nodding off at the desk, laid over any part of the Quiet loop, on the current arms and eyes.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P nod.py -- [wake] NNN
With `wake`: waking up, from the last slump back into Quiet (work/working/wake-NNN.blend).
Begins on loop frame NNN + 1 and writes work/working/nod-NNN.blend. Rough 2, after the user: "nodding off cannot be jerky and jumpy since falling
asleep has less energy". He sinks slowly under his own weight, drifts back up a little, and sinks again. No hop, no start, no bounce. Quiet's own sway and breathing carry on underneath, so straps and satchel stay right.
"""
from math import degrees, exp, pi, radians, sin
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

HERE = Path(__file__).resolve().parent
HUSH = HERE.parents[1]
W = HERE / 'work/working'
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HUSH / 'landed/arm-match/work')]
from transfer import controls, solve

WAKE = 'wake' in sys.argv
START, LAST = int(sys.argv[-1]) + 1, 170 if WAKE else 254         # asleep from 224; the rest is for the gust to pass over
wrap = lambda f: (f - 1) % 298 + 1
SIDES = ('.L', '.R')
JOINTS = ('Shoulder', 'Elbow', 'Hand')
FK = ('Shoulder Move', 'Upper FK', 'Bend FK', 'Forearm Roll', 'Wrist FK')
STRAPS = ('Crossbody \u2022 front', 'Crossbody \u2022 rear')
TAILS = ('Scarf \u2022 windward', 'Scarf \u2022 fold')

# (tip forward, tilt, turn) in degrees, then a move in scene units, on top of Quiet
POSE = {
    'small': {'Torso': ((2, .5, 0), (0, 0, 0)), 'Neck': ((12, 2, 0), (-.04, -.12, .09)), 'Head': ((6, 5, 0), (0, 0, 0)),
              'Shoulder': ((0, 0, 0), (0, 0, -.05)), 'dip': -.03},
    'deep': {'Torso': ((4, 1, 0), (0, 0, 0)), 'Neck': ((29.9, 5.6, .8), (-.116, -.242, .211)), 'Head': ((-11.7, 5.8, -3), (0, 0, 0)),
             'Shoulder': ((0, 0, 0), (0, 0, -.07)), 'dip': -.045},
    'droop': {'Torso': ((4, 0, 0), (0, 0, 0)), 'Neck': ((6, -2, 0), (-.1, -.3, .23)), 'Head': ((16, -6, 0), (0, 0, 0)),
              'Shoulder': ((0, -5, 0), (0, 0, -.12)), 'dip': -.075},
}
# (from, to, pose, how far). Slow to begin, heavier as he goes, soft to stop. The body follows the head by the delays below.
MOVES = [(20, 52, 'small', 1), (62, 82, 'small', .25),               # the head sinks, drifts most of the way back
         (92, 130, 'deep', 1), (146, 168, 'small', .5),              # sinks further, stirs without really waking
         (172, 212, 'droop', 1)]                                     # gone
FIRST = None
if WAKE:
    FIRST = 'droop'
    POSE['stretch'] = {'Torso': ((-2, 0, 0), (0, 0, 0)), 'Neck': ((-2, 1, 0), (0, -.02, .04)), 'Head': ((-5, 3, 0), (0, 0, 0)),
                       'Shoulder': ((0, 9, 0), (0, 0, .08)), 'dip': .012}
    MOVES = [(34, 62, 'small', .7), (64, 82, 'small', 1), (92, 120, 'stretch', 1), (126, 156, None, 1)]    # up a little, sags, a soft stretch, awake
LATE = {'Neck': 0, 'Head': 3, 'Torso': 6, 'dip': 7, 'Shoulder.L': 9, 'Shoulder.R': 12}
LIDS = [(0, 1), (36, 1), (50, .55), (58, .6), (72, 1), (80, 1), (90, .5), (98, .55), (108, 1), (124, 1), (134, .25), (140, .25), (144, 1), (150, 0),
        (LAST, 0)] if WAKE else [(0, 0), (4, 0), (16, .5), (24, .42), (46, 1), (64, 1), (78, .45), (88, .5), (112, 1), (150, 1), (164, .6), (172, .65), (188, 1), (LAST, 1)]


def ease(t):
    t = min(1., max(0., t))
    return t * t * (3 - 2 * t)


def sink(t):
    """Slow to begin and soft to stop, fastest a little past the middle."""
    t = min(1., max(0., t)) ** 1.2
    return t * t * t * (10 + t * (6 * t - 15))


def line(u, knots):
    if u <= knots[0][0]:
        return knots[0][1]
    for (a, x), (b, y) in zip(knots, knots[1:]):
        if u <= b:
            return x + (y - x) * ease((u - a) / (b - a))
    return knots[-1][1]


def value(part, u):
    """The pose offset of one part at frame u: (turn, move), or a number for the dip."""
    name = part[:-2] if part.endswith(SIDES) else part
    zero = 0. if part == 'dip' else np.zeros((2, 3))
    now = zero if FIRST is None else np.array(POSE[FIRST][name], float)
    for a, b, pose, far in MOVES:
        t = sink((u - a - LATE[part]) / (b - a))
        goal = zero if pose is None else np.array(POSE[pose][name], float) * far
        now = now + (goal - now) * t
    return now


def turn(v, side=1):
    x, y, z = v
    return Quaternion((0, 0, 1), radians(z)) @ Quaternion((1, 0, 0), radians(x)) @ Quaternion((0, 1, 0), radians(y * side))


bpy.ops.wm.open_mainfile(filepath=str(W / 'quiet-ends.blend'))
s = bpy.context.scene
rig = s.objects['22 | Body rig']
P = rig.pose.bones
rest = {b.name: b.bone.matrix_local.copy() for b in P}
hidden = [o for o in s.objects if o.type in ('MESH', 'CURVE', 'GREASEPENCIL') and not o.hide_viewport]
for o in hidden:
    o.hide_viewport = True
keys, deltas, told, last = {}, {}, [], {}
BONES = ('Pelvis', 'Torso', 'Neck', 'Head', *(b + d for d in SIDES for b in FK))
s.frame_set(START)
own = {b: P[b].location.copy() for b in ('Pelvis', 'Torso', 'Neck', 'Head') if not rig.animation_data.action.fcurves.find(f'pose.bones["{b}"].location')}
for u in range(LAST + 1):
    f = wrap(START + u)
    s.frame_set(f)
    for b, x in own.items():                         # Quiet has no keys for these, so the last frame's move would stay
        P[b].location = x
    bpy.context.view_layer.update()
    old = {b: P[b].matrix.copy() for b in ('Root', 'Torso', 'Neck', 'Head', *(j + d for d in SIDES for j in JOINTS))}
    props = {k: float(P['Head'].get(k, 0)) for k in ('Blink', 'Surprise', 'Gaze X')}
    asleep = 1 - ease((u - 20) / 20) if WAKE else ease((u - 200) / 20)
    breath = asleep * sin(2 * pi * (u - 200) / 70)
    P['Pelvis'].matrix = Matrix.Translation((0, 0, value('dip', u))) @ P['Pelvis'].matrix      # the knees take the rest: feet stay down
    bpy.context.view_layer.update()
    m, (t, _) = P['Torso'].matrix.copy(), value('Torso', u)
    P['Torso'].matrix = Matrix.Translation(m.translation) @ (turn(t) @ m.to_quaternion()).to_matrix().to_4x4()
    bpy.context.view_layer.update()
    delta = P['Torso'].matrix @ old['Torso'].inverted()
    for b in ('Neck', 'Head'):                       # carried by the body, then turned and moved from Quiet's own pose
        t, move = value(b, u)
        here = P[b].matrix.copy()
        place = here.translation + Vector(move) + Vector((0, 0, .02 * breath if b == 'Neck' else 0))
        P[b].matrix = Matrix.Translation(place) @ (turn(t) @ here.to_quaternion()).to_matrix().to_4x4()
        bpy.context.view_layer.update()
    row = []
    for d, side in zip(SIDES, (1, -1)):
        t, move = value('Shoulder' + d, u)
        hinge = old['Shoulder' + d].translation
        lift = Vector(move) + Vector((0, 0, .025 * breath))
        swing = delta @ Matrix.Translation(lift + hinge) @ turn(t, -side).to_matrix().to_4x4() @ Matrix.Translation(-hinge)
        arm = {j + d: swing @ old[j + d] for j in JOINTS}
        arm['Torso'] = P['Torso'].matrix.copy()
        k = solve(arm, rest, d)
        controls(rig, rest, k, d)
        bpy.context.view_layer.update()
        a, b, c = (P[j + d].matrix.translation.copy() for j in JOINTS)
        off = (c - arm['Hand' + d].translation).length
        row.append((degrees((b - a).angle(c - b)), off, (c - last.get(d, c)).length))
        last[d] = c
    told.append(row)
    lids = max(line(u, LIDS), props['Blink'] if (u > LAST - 15 if WAKE else u < 5) else 0)
    calm = ease((LAST - u) / 12) if WAKE else ease(u / 12)             # 0 where it meets Quiet
    keys[f] = dict(bones={b: P[b].matrix_basis.copy() for b in BONES}, euler={b: P[b].rotation_euler.copy() for b in BONES if P[b].rotation_mode == 'XYZ'},
                   eyes={'Blink': lids, 'Surprise': props['Surprise'] * (1 - calm), 'Gaze X': props['Gaze X'] * (1 - calm)})
    deltas[f] = (u, delta)
for i, d in enumerate(SIDES):
    print('ARM', d, 'bend', ' '.join(f'{r[i][0]:.0f}' for r in told[::6]), '| short', round(max(r[i][1] for r in told), 3), '| fastest', round(max(r[i][2] for r in told), 3))
for f, k in keys.items():
    for b, m in k['bones'].items():
        bone = P[b]
        bone.location = m.translation
        bone.keyframe_insert('location', frame=f)
        if b in k['euler']:
            bone.rotation_euler = k['euler'][b]
            bone.keyframe_insert('rotation_euler', frame=f)
        else:
            q = m.to_quaternion()
            c = [rig.animation_data.action.fcurves.find(f'pose.bones["{b}"].rotation_quaternion', index=i) for i in range(4)]
            before = Quaternion([x.evaluate(wrap(f - 1)) for x in c]) if all(c) else q
            bone.rotation_quaternion = -q if q.dot(before) < 0 else q
            bone.keyframe_insert('rotation_quaternion', frame=f)
    for n, v in k['eyes'].items():
        P['Head'][n] = float(v)
        P['Head'].keyframe_insert(f'["{n}"]', frame=f)
for n in STRAPS:                                     # baked in scene space, so they ride with the chest
    o = s.objects[n]
    o.rotation_mode = 'QUATERNION'
    for f in range(1, 299):
        m = deltas[f][1] if f in deltas else Matrix()
        o.location, o.rotation_quaternion = m.translation, m.to_quaternion()
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_quaternion', frame=f)


def bend(u, x, k):
    """Degrees a tail bends at x (0 knot, 1 tip), + lifts the tip: it floats a little behind each slow sink."""
    a = 0
    for at, size, beat, fade in ((40, -5, 44, 24), (96, -7, 46, 24), (130, 5, 34, 13)) if WAKE else ((30, 5, 44, 26), (66, -4, 40, 24), (104, 7, 48, 28), (150, -4, 40, 24), (184, 7, 50, 30)):
        t = u - at - 4 * x - k
        if t > 0:
            a += (size - 2 * k * (1 if size > 0 else -1)) * sin(2 * pi * t / (beat + 1.5 * k)) * exp(-t / fade)
    return a * x


for k, n in enumerate(TAILS):
    data = s.objects[n].data
    count = len(data.vertices)
    assert count == 57 * 44
    for f, (u, m) in deltas.items():
        block = data.shape_keys.key_blocks[f]
        assert abs(block.frame - 10 * f) < .1
        v = np.empty(count * 3, np.float32)
        block.data.foreach_get('co', v)
        v = v.reshape(57, 44, 3).astype('d')
        c = v.mean(1)
        axis = Vector(np.cross(c[-1] - c[0], (0, 0, 1))).normalized()
        out, centre = v.copy(), c[0].copy()
        for i in range(1, 57):
            spin = np.array(Matrix.Rotation(radians(bend(u, max(0, (i / 56 - .09) / .91), k)), 3, axis))
            centre = centre + spin @ (c[i] - c[i - 1])
            out[i] = centre + (v[i] - c[i]) @ spin.T
        g = np.array(m)
        block.data.foreach_set('co', (out.reshape(-1, 3) @ g[:3, :3].T + g[:3, 3]).astype(np.float32).ravel())
for a in (rig, *(s.objects[n] for n in STRAPS)):
    for c in a.animation_data.action.fcurves:
        for p in c.keyframe_points:
            p.interpolation = 'LINEAR'
        c.update()
for o in hidden:
    o.hide_viewport = False
s.frame_start, s.frame_end = START, START + LAST
s.frame_set(START)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(W / f'{"wake" if WAKE else "nod"}-{START - 1:03d}.blend'), compress=True)
print('SAVED', START - 1)
