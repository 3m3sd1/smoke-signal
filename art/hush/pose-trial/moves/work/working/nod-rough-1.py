"""Nodding off at the desk, laid over any part of the Quiet loop, on the current arms and eyes.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P nod.py -- NNN
Begins on loop frame NNN + 1 and writes work/working/nod-NNN.blend. The key poses are the ones from sleep-transition/nod (heavy eyes, jerk awake,
final droop). The timing is new: sudden drops and holds. Quiet's own sway and breathing carry on underneath, so straps and satchel stay right.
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

START, LAST = int(sys.argv[-1]) + 1, 174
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
    'jerk': {'Torso': ((-2.6, 0, 0), (0, 0, 0)), 'Neck': ((-2, 1, 0), (0, -.03, .055)), 'Head': ((-8.5, 3, 0), (0, 0, 0)),
             'Shoulder': ((0, 24, 0), (0, 0, .17)), 'dip': .02},
    'droop': {'Torso': ((4, 0, 0), (0, 0, 0)), 'Neck': ((6, -2, 0), (-.1, -.3, .23)), 'Head': ((16, -6, 0), (0, 0, 0)),
              'Shoulder': ((0, -5, 0), (0, 0, -.12)), 'dip': -.075},
}
# (from, to, pose, how far): each is a burst; between them he holds. The body follows the head by the delays below.
MOVES = [(20, 25, 'small', 1.1), (25, 29, 'small', 1), (39, 43, None, 1),                       # first nod, catches himself
         (57, 62, 'deep', 1.08), (62, 67, 'deep', 1),                                            # second nod, deeper
         (84, 87, 'jerk', 1.12), (87, 91, 'jerk', 1), (105, 111, None, 1),                       # starts awake, settles
         (126, 132, 'droop', 1.1), (132, 138, 'droop', .95), (138, 143, 'droop', 1)]             # gone, one small bounce
LATE = {'Neck': 0, 'Head': 1, 'Torso': 2, 'dip': 2, 'Shoulder.L': 3, 'Shoulder.R': 4}
QUICK = {'jerk': 0}                                                                               # the start takes the whole body at once
LIDS = [(0, 0), (5, 0), (8, .5), (13, .5), (15, 1), (22, 1), (39, 1), (42, .3), (49, .4), (52, .75), (57, .75), (60, 1), (84, 1), (86, 0),
        (94, 0), (96, 1), (98, 0), (108, 0), (111, .5), (119, .55), (122, .8), (126, .8), (129, 1), (LAST, 1)]
WIDE = [(84, 0), (86, 1), (88, 1), (91, .25), (97, .25), (98, .7), (101, .25), (104, .25), (109, 0)]      # only a pop: held wide, the round eyes turn oval
LOOK = [(98, 0), (100, .7), (104, .7), (106, 0)]


def ease(t):
    t = min(1., max(0., t))
    return t * t * (3 - 2 * t)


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
    now = zero
    for a, b, pose, far in MOVES:
        late = QUICK.get(pose, LATE[part])
        t = ease((u - a - late) / (b - a)) ** .8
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
BONES = ('Root', 'Pelvis', 'Torso', 'Neck', 'Head', *(b + d for d in SIDES for b in FK))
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
    asleep = ease((u - 143) / 12)
    breath = asleep * sin(2 * pi * (u - 143) / 62)
    hop = .1 * sin(pi * min(1, max(0, (u - 84) / 6)))        # one real hop on the start, feet and all
    P['Root'].matrix = Matrix.Translation((0, 0, hop)) @ old['Root']
    bpy.context.view_layer.update()
    P['Pelvis'].matrix = Matrix.Translation((0, 0, value('dip', u))) @ P['Pelvis'].matrix      # the knees take the rest: feet stay down
    bpy.context.view_layer.update()
    m, (t, _) = P['Torso'].matrix.copy(), value('Torso', u)
    P['Torso'].matrix = Matrix.Translation(m.translation) @ (turn(t) @ m.to_quaternion()).to_matrix().to_4x4()
    bpy.context.view_layer.update()
    delta = P['Torso'].matrix @ old['Torso'].inverted()
    for b in ('Neck', 'Head'):                       # carried by the body, then turned and moved from Quiet's own pose
        t, move = value(b, u)
        here = P[b].matrix.copy()
        shake = sin(pi * (u - 87) * .9) * exp(-(u - 87) / 4) * .012 if b == 'Head' and 87 < u < 100 else 0
        place = here.translation + Vector(move) + Vector((shake, 0, .02 * breath if b == 'Neck' else 0))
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
    lids = max(line(u, LIDS), props['Blink'] if u < 5 else 0)
    keys[f] = dict(bones={b: P[b].matrix_basis.copy() for b in BONES}, euler={b: P[b].rotation_euler.copy() for b in BONES if P[b].rotation_mode == 'XYZ'},
                   eyes={'Blink': lids, 'Surprise': line(u, WIDE), 'Gaze X': props['Gaze X'] * (1 - ease(u / 5)) + line(u, LOOK)})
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
    """Degrees a tail bends at x (0 knot, 1 tip), + lifts the tip: it trails each drop and whips on the start."""
    a = 0
    for at, size, beat, fade in ((22, 10, 15, 9), (41, -9, 14, 8), (59, 17, 16, 10), (85.5, -44, 13, 10), (107, 9, 18, 9), (128, 20, 18, 12)):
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
bpy.ops.wm.save_as_mainfile(filepath=str(W / f'nod-{START - 1:03d}.blend'), compress=True)
print('SAVED', START - 1)
