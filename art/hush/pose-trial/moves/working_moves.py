"""Quiet -> Working and back with a real reach: he leans and twists from the hips, feet planted. The user chose this on 28 December 2026 ("Lean and twist").

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P working_moves.py -- NAME [draft]
NAME is quiet-working-060 or working-quiet-060. Needs work/working/NAME.blend (working_base.py), working.blend and work/shine/quiet.blend.
Writes work/working/reach-NAME.blend. First and last frames are the two loops, unchanged. Nothing stretches: see SHORT in the output.
"""
import json
from math import degrees, exp, radians, sin, pi
from pathlib import Path
import pickle
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

HERE = Path(__file__).resolve().parent
HUSH = HERE.parents[1]
W = HERE / 'work/working'
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HUSH / 'landed/arm-match/work'), str(HUSH / 'working-table')]
from table import NIB, WELL_AXIS
from transfer import controls, solve
import brush_grip
from working_grip import forearm, grip_arm

name = sys.argv[sys.argv.index('--') + 1]
ENTER = name.startswith('quiet')
RIG, SCROLL, BRUSH = '22 | Body rig', 'Scroll | Paper centre', 'Brush | Ink tip'
SIDES = ('.L', '.R')

# hip shift x y z, then yaw, pitch, roll in degrees (working_pose.py, with a little to spare)
POT = np.array((-.38, -.22, -.15, 20., 19., 12.))
DESK = np.array((.09, -.12, -.10, -24., 20., -4.))
UP = np.array((0., .03, 0., 0., -4., 0.))       # he springs a little past upright

# Time runs in frames from 0 to 54. Each pair is start and end of one quick change; between them he holds.
T = dict(slide=(25, 39), pot=(1, 15), pot_off=(20, 29), desk=(20, 30), desk_off=(31, 41), up=(33, 39), up_off=(39, 49),
         handR=(1, 17), rise=(18, 23), carry=(20, 32), lower=(42, 52), handL=(17, 31), take=(31, 42),      # slower grabs: the user's wish, 28 December
         look_pot=(0, 5), look_pot_off=(18, 23), look_desk=(19, 24), look_desk_off=(34, 41)) if ENTER else \
    dict(slide=(8, 22), desk=(4, 17), desk_off=(20, 27), pot=(19, 27), pot_off=(34, 42), up=(35, 41), up_off=(41, 51),
         lift=(0, 9), carry=(17, 27), dip=(26, 31), handR=(32, 45), take=(6, 17), handL=(18, 31),
         look_desk=(5, 10), look_desk_off=(17, 22), look_pot=(16, 21), look_pot_off=(31, 38))

LSOFT = (.5 if ENTER else 1.,)
if 'draft' in sys.argv and len(sys.argv) > sys.argv.index('draft') + 1:      # trial timings: draft '{"take": [6, 17], "DESK": [...]}'
    for k, v in json.loads(sys.argv[sys.argv.index('draft') + 1]).items():
        if k in T:
            T[k] = tuple(v)
        else:
            globals()[k] = np.array(v, float)


def ease(t):
    t = min(1., max(0., t))
    return t * t * t * (10 + t * (-15 + 6 * t))


def burst(u, key):
    """0 to 1, quick off the mark and softer into the hold."""
    a, b = T[key]
    t = min(1., max(0., (u - a) / (b - a)))
    return ease(t ** .85)


def window(u, key):
    return burst(u, key) - burst(u, key + '_off')


def at(m):
    return m.translation.copy(), m.to_quaternion()


def mix(a, b, w):
    p, q = at(a)
    r, s = at(b)
    if q.dot(s) < 0:
        s = -s
    return Matrix.Translation(p.lerp(r, w)) @ q.slerp(s, w).to_matrix().to_4x4()


PALM = {'.L': Vector((1.33, -.072, 1.435)), '.R': Vector((-1.33, -.072, 1.435))}
def hood():
    """The hood as an ellipsoid in the head bone's own space: centre and half sizes."""
    o = s.objects['Pine hood']
    m = np.array(rest['Head'].inverted() @ rig.matrix_world.inverted() @ o.matrix_world)
    v = np.empty(len(o.data.vertices) * 3)
    o.data.vertices.foreach_get('co', v)
    v = v.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
    return Vector((v.max(0) + v.min(0)) / 2), Vector((v.max(0) - v.min(0)) / 2)


def clear_of(point, room):
    """How far, and which way, a point must move to stay `room` away from the hood. Starts gently."""
    c, h = HOOD
    head = P['Head'].matrix
    d = head.inverted() @ point - c
    n = Vector(d[i] / h[i] for i in range(3))
    far = (n.length - 1) * min(h)
    need = room - far
    need = need if need > .06 else .06 * exp((need - .06) / .06) if need > -.3 else 0.
    return max(0., need), (head.to_3x3() @ Vector(d[i] / h[i] ** 2 for i in range(3))).normalized()


POKE = (-.16, .10, -.16)      # out, back and down
ROOM = (.31, .09)       # hand and handle: how far each stays from the hood while the brush is in the air
HOLD = .84      # where he takes the handle in the pot, up from its tip; the loop's own height (pB.json) takes over on the way to the page
PAGE = json.loads((W / 'pB.json').read_text())['frames']


def reaching(m, d, socket, w):
    """Turn the hand about its palm so the wrist points back to the shoulder."""
    palm = m @ (rest['Hand' + d].inverted() @ PALM[d])
    q = Quaternion().slerp((m.translation - palm).rotation_difference(socket - palm), w)
    return Matrix.Translation(palm) @ q.to_matrix().to_4x4() @ Matrix.Translation(-palm) @ m


def posed(x):
    q = Quaternion((0, 0, 1), radians(x[3])) @ Quaternion((1, 0, 0), radians(x[4])) @ Quaternion((0, 1, 0), radians(-x[5]))
    hip = Vector((0, 0, 1.42))
    return Matrix.Translation(hip + Vector(x[:3])) @ q.to_matrix().to_4x4() @ Matrix.Translation(-hip), q


def light(s):
    """Hide the meshes while only bones matter. Returns what it hid."""
    out = [o for o in s.objects if o.type in ('MESH', 'CURVE', 'GREASEPENCIL') and not o.hide_viewport]
    for o in out:
        o.hide_viewport = True
    return out


def read(path, frames):
    """Arms and tools of a finished loop, relative to the chest."""
    store = W / f'read-{path.stem}-{path.stat().st_mtime_ns}.pickle'       # our own file, only to save time
    if store.exists():
        return {f: {k: Matrix(m) for k, m in v.items()} for f, v in pickle.loads(store.read_bytes()).items()}
    bpy.ops.wm.open_mainfile(filepath=str(path))
    s = bpy.context.scene
    light(s)
    bones = s.objects[RIG].pose.bones
    rest = bones['Torso'].bone.matrix_local.inverted()
    out = {}
    for f in frames:
        s.frame_set(f)
        inv = (bones['Torso'].matrix @ rest).inverted()
        out[f] = {b + d: inv @ bones[b + d].matrix for b in ('Shoulder', 'Elbow', 'Hand') for d in SIDES}
        out[f].update({o: inv @ s.objects[o].matrix_world for o in (SCROLL, BRUSH)})
        out[f].update({'world ' + o: s.objects[o].matrix_world.copy() for o in (SCROLL, BRUSH)})
    store.write_bytes(pickle.dumps({f: {k: [list(row) for row in m] for k, m in v.items()} for f, v in out.items()}))
    return out


FR = range(61, 116)
QUIET, WORK = read(HERE / 'work/shine/quiet.blend', FR), read(W / 'grip-B4.blend', FR)
bpy.ops.wm.open_mainfile(filepath=str(W / f'{name}.blend'))
s = bpy.context.scene
rig = s.objects[RIG]
hidden = light(s)
P = rig.pose.bones
rest = {b.name: b.bone.matrix_local.copy() for b in P}
HOOD = hood()
scroll, brush = s.objects[SCROLL], s.objects[BRUSH]
ARM = [b + d for d in SIDES for b in ('Shoulder Move', 'Upper FK', 'Bend FK', 'Forearm Roll', 'Wrist FK')]
base = {}
for f in FR:
    s.frame_set(f)
    base[f] = dict(satchel=P['Satchel'].matrix.copy(), pelvis=P['Pelvis'].matrix.copy(), torso=P['Torso'].matrix.copy(), head=P['Head'].matrix.copy(),
                   neck=P['Neck'].matrix_basis.copy(), gaze=(P['Head']['Gaze X'], P['Head']['Gaze Y']))
DOCK = QUIET[61]['world ' + BRUSH].to_quaternion()
REST = QUIET[61]['world ' + SCROLL].copy()


NIB_AT = Matrix.Translation(NIB)
UPRIGHT = WELL_AXIS.to_track_quat('Z', 'Y')
turned = UPRIGHT.to_matrix().to_4x4()

BAG = Vector((-.59, -.64, 1.74))


def about_z(c, degrees):
    return Matrix.Translation(c) @ Quaternion((0, 0, 1), radians(degrees)).to_matrix().to_4x4() @ Matrix.Translation(-c)


hang = {}
for o in (s.objects['Crossbody \u2022 front'], s.objects['Crossbody \u2022 rear']):
    v = np.empty(len(o.data.vertices) * 3)
    o.data.shape_keys.key_blocks[FR[0]].data.foreach_get('co', v)
    v = v.reshape(-1, 3)
    away = np.linalg.norm(v - np.array((-.7, -.8, 1.62)), axis=1)      # 1 at the bag, 0 half a unit away
    k = np.clip((.75 - away) / .55, 0, 1)
    hang[o.name] = (k * k * (3 - 2 * k))[:, None]
bends, wrists = {d: [] for d in SIDES}, {d: [] for d in SIDES}
turns, lastq = {d: [] for d in SIDES}, {}
keys, short, moved = {}, {d: [] for d in SIDES}, {d: [] for d in SIDES}
for f in FR:
    u = f - FR[0]
    q0, w0, b0 = QUIET[f], WORK[f], base[f]
    s.frame_set(f)
    x = POT * window(u, 'pot') + DESK * window(u, 'desk') + UP * window(u, 'up')
    move, turn = posed(x)
    P['Pelvis'].matrix = move @ b0['pelvis']
    bpy.context.view_layer.update()
    # it hangs between chest and scroll: its hidden back may press into the soft robe, but it stays off the scroll and desk
    bag = Matrix.Translation(Vector((x[0] * .8, x[1] * .35, max(x[2], 0)))) @ about_z(BAG, x[3] * .35)
    P['Satchel'].matrix = bag @ b0['satchel']
    for o in (s.objects['Crossbody \u2022 front'], s.objects['Crossbody \u2022 rear']):     # baked in scene space: carry it with the hips
        block = o.data.shape_keys.key_blocks[f]
        assert abs(block.frame - 10 * f) < .1
        v = np.empty(len(o.data.vertices) * 3)
        block.data.foreach_get('co', v)
        v = v.reshape(-1, 3)
        both = [v @ w[:3, :3].T + w[:3, 3] for w in (np.array(o.matrix_world.inverted() @ m @ o.matrix_world) for m in (move, bag))]
        block.data.foreach_set('co', (both[0] + (both[1] - both[0]) * hang[o.name]).ravel())
    bpy.context.view_layer.update()
    # The face stays readable: the head takes back most of the lean, and looks at what he reaches for.
    lp, ld = window(u, 'look_pot'), window(u, 'look_desk')
    level = Quaternion().slerp(turn.inverted(), .62)
    look = Quaternion((0, 0, 1), radians(-15 * lp + 5 * ld)) @ Quaternion((1, 0, 0), radians(5 * lp + 8 * ld))
    p, q = at(P['Neck'].matrix)
    away = Quaternion((0, 1, 0), radians(13 * window(u, 'pot')))
    P['Neck'].matrix = Matrix.Translation(p) @ (away @ q).to_matrix().to_4x4()
    bpy.context.view_layer.update()
    now = P['Head'].matrix.copy()
    p, q = at(now)
    P['Head'].matrix = Matrix.Translation(p) @ (look @ level @ away.inverted().slerp(Quaternion(), .5) @ q).to_matrix().to_4x4()
    gx, gy = b0['gaze']
    free = max(lp, ld)
    P['Head']['Gaze X'] = float(gx * (1 - free) - .95 * lp + .25 * ld)
    P['Head']['Gaze Y'] = float(gy * (1 - free) - .75 * lp - .9 * ld)
    bpy.context.view_layer.update()
    chest = P['Torso'].matrix @ rest['Torso'].inverted()

    # tools
    take = burst(u, 'take') if ENTER else 1 - burst(u, 'take')
    sheet = mix(REST, chest @ w0[SCROLL], take)
    sheet.translation += Vector((0, -.05 if ENTER else -.08, .13 if ENTER else .16)) * sin(pi * take)
    if ENTER:
        rise, carry, hover, held = burst(u, 'rise'), burst(u, 'carry'), 1 - burst(u, 'lower'), u >= T['rise'][0]
    else:
        rise, carry, hover, held = 1 - burst(u, 'dip'), 1 - burst(u, 'carry'), burst(u, 'lift'), u <= T['dip'][1]
    docked = Matrix.Translation(NIB + WELL_AXIS * (.30 * rise)) @ turned
    ready = w0[BRUSH].copy()
    ready.translation += Vector((-.05, .02, .13)) * hover
    pen = mix(docked, chest @ ready, carry)
    pen.translation += Vector((-.2, -.26, -.06)) * sin(pi * carry) + Vector((-.2, -.03, .21)) * window(u, 'desk') * carry
    if not held:
        pen = q0['world ' + BRUSH].copy()

    # hands: with the quiet body, then on the tool
    hands = {}
    onL = burst(u, 'handL') if ENTER else 1 - burst(u, 'handL')
    onR = burst(u, 'handR') if ENTER else 1 - burst(u, 'handR')
    gripL = reaching(sheet @ w0[SCROLL].inverted() @ w0['Hand.L'], '.L', chest @ rest['Shoulder.L'].translation, .6 * (1 - take))
    armR = {n: mix(chest @ q0[n], chest @ w0[n], onR * carry) for n in ('Shoulder.R', 'Elbow.R')}
    hold = HOLD + (PAGE[str(f)][3] - HOLD) * (burst(u, 'slide') if ENTER else 1 - burst(u, 'slide'))
    armR['Shoulder.R'].translation.z += .0003
    poke = chest.to_3x3() @ Vector(POKE) * ease(min(u, 54 - u) / 10)        # keeps the elbow off the shoulder-hand line, where it would flip sides
    armR['Elbow.R'].translation += poke
    armR['Torso'] = P['Torso'].matrix.copy()
    air = min(1., 3 * rise) * min(1., 3 * hover) if held else 0.
    for _ in range(4):
        gripR, k = grip_arm(armR, rest, pen if held else NIB_AT @ turned, hold)
        hy, fore = gripR.to_quaternion() @ Vector((0, 1, 0)), k['w'] - k['e']
        bent = degrees(hy.angle(fore))
        if not air or bent <= 28:
            break
        # in the air the brush tilts with the hand, so the wrist stays easy
        back = (bent - 28 - 12 * (1 - exp(-(bent - 28) / 12))) / bent * air
        c = pen @ Vector((0, 0, hold))
        pen = Matrix.Translation(c) @ Quaternion().slerp(hy.rotation_difference(fore), back).to_matrix().to_4x4() @ Matrix.Translation(-c) @ pen
    if air:                                          # keep hand and handle off his head: move out, then tip the cap away
        for _ in range(3):
            c = pen @ Vector((0, 0, hold))
            need, way = clear_of(c, ROOM[0])
            pen = Matrix.Translation(way * need * air * hover) @ pen
            c = pen @ Vector((0, 0, hold))
            for z in (1.94, 1.7, 1.45):
                need, way = clear_of(pen @ Vector((0, 0, z)), ROOM[1])
                axis = (pen.to_quaternion() @ Vector((0, 0, 1))).cross(way)
                if need > 1e-4 and z > hold + .1 and axis.length > 1e-3:
                    tip = Quaternion(axis.normalized(), min(.7, need / (z - hold)) * air * hover).to_matrix().to_4x4()
                    pen = Matrix.Translation(c) @ tip @ Matrix.Translation(-c) @ pen
        gripR, k = grip_arm(armR, rest, pen, hold)
    close = ease((onR - .8) / .2)                    # thumb and fingers stay open until they are round the handle
    # he comes in from behind the handle, so it slides into the open hand instead of through it
    gripR = Matrix.Translation(gripR.to_quaternion() @ Vector((0, -.5 * (1 - onR), 0))) @ gripR
    for d, on, grip, out in (('.L', onL, gripL, Vector((.12, -.03, .22))), ('.R', onR, gripR, Vector((-.10, -.02, .26)))):
        m = mix(chest @ q0['Hand' + d], grip, on)
        m.translation += out * sin(pi * on) * (.8 if ENTER else .35)
        far = on * carry if d == '.R' else on      # his writing shoulder only counts once the brush is on its way there
        e = mix(chest @ q0['Elbow' + d], chest @ w0['Elbow' + d], far)
        e.translation.x += (.10 if d == '.L' else -.10) * sin(pi * on)
        e.translation += poke * on if d == '.R' else Vector()
        e.translation.z += .06 * on * window(u, 'pot') if d == '.R' else 0
        S = mix(chest @ q0['Shoulder' + d], chest @ w0['Shoulder' + d], far)
        if on > 0:              # solve() reuses the old elbow when the shoulder is exactly at rest; a hair off makes it solve
            S.translation.z += .0003
        arm = {'Shoulder' + d: S, 'Elbow' + d: e, 'Hand' + d: m, 'Torso': P['Torso'].matrix.copy()}
        for _ in range(0 if d == '.R' and held else 3):              # no wrist bends past about 42 degrees: turn the hand about its palm
            k = solve(arm, rest, d)
            hy, fore = m.to_quaternion() @ Vector((0, 1, 0)), k['w'] - k['e']
            bent = degrees(hy.angle(fore))
            if bent <= 30:
                break
            ends = ease(min(u, 54 - u) / 4)
            back = (bent - 30 - 12 * (1 - exp(-(bent - 30) / 12))) / bent * ends
            palm = m @ (rest['Hand' + d].inverted() @ PALM[d])
            spin = Matrix.Translation(palm) @ Quaternion().slerp(hy.rotation_difference(fore), back).to_matrix().to_4x4() @ Matrix.Translation(-palm)
            m = spin @ m
            arm['Hand' + d] = m
        loose = min(1., 3 * rise) * hover if d == '.R' and held else 4 * on * (1 - on) if not (d == '.L' and take > 0) else (4 * take * (1 - take)) ** LSOFT[0]
        if loose:
            gap = m.translation - S.translation
            soft = gap.length if gap.length < .56 else .56 + .15 * (1 - exp(-(gap.length - .56) / .15))
            arm['Hand' + d] = Matrix.Translation(gap.normalized() * (soft - gap.length) * loose) @ m
        k = solve(arm, rest, d)
        if loose and k['exact']:
            k['w'] = arm['Hand' + d].translation.copy()
        k['w'] = k['w'] if not k['exact'] else arm['Hand' + d].translation.copy()
        fore = (k['w'] - k['e']).normalized()
        eq = e.to_quaternion()
        k['X']['Elbow'] = ((eq @ Vector((0, 1, 0))).rotation_difference(fore) @ eq).to_matrix().to_4x4()
        if d == '.R':               # the cuff rolls with the hand once he has the brush
            k['X']['Elbow'] = mix(k['X']['Elbow'], forearm(arm['Hand.R'], k, rest), on)
            k['X']['Hand'] = arm['Hand.R']
        controls(rig, rest, k, d)
        gap = k['w'] - m.translation          # a carried tool follows the hand, never the other way round
        if d == '.R' and held and rise > 0:
            pen.translation += gap
        elif d == '.L' and take > 0:
            sheet.translation += gap
        else:
            short[d].append(gap.length)
        if len(short[d]) and gap.length > .004:
            moved[d].append((u, round(gap.length, 3)))
    scroll.matrix_world, brush.matrix_world = sheet, pen
    bpy.context.view_layer.update()
    for d in SIDES:
        a, b, c = (P[n + d].matrix.translation.copy() for n in ('Shoulder', 'Elbow', 'Hand'))
        q = P['Shoulder' + d].matrix.to_quaternion()
        spin = degrees(q.rotation_difference(lastq.get(d, q)).angle)
        turns[d].append(min(spin, 360 - spin) * 30)
        lastq[d] = q
        bends[d].append(degrees((b - a).angle(c - b)))
        wrists[d].append(degrees((c - b).angle(P['Hand' + d].matrix.to_quaternion() @ Vector((0, 1, 0)))))
    bpy.context.view_layer.update()
    keys[f] = dict(bones={b: P[b].matrix_basis.copy() for b in ('Pelvis', 'Neck', 'Head', 'Satchel', *ARM)}, bend={b: P[b].rotation_euler.copy() for b in ARM if P[b].rotation_mode == 'XYZ'},
                   grip=close, gaze=(P['Head']['Gaze X'], P['Head']['Gaze Y']), tools={o.name: at(o.matrix_basis) for o in (scroll, brush)})

curves = rig.animation_data.action.fcurves
for c in [c for c in curves if any(c.data_path.startswith(f'pose.bones["{b}"].') for b in ('Pelvis', 'Neck', 'Head', 'Satchel', *ARM)) or 'Gaze' in c.data_path]:
    curves.remove(c)
for o in (scroll, brush):
    for c in [c for c in o.animation_data.action.fcurves if c.data_path in ('location', 'rotation_quaternion')]:
        o.animation_data.action.fcurves.remove(c)
last = {}


def near(key, q):
    if key in last and last[key].dot(q) < 0:
        q = -q
    last[key] = q.copy()
    return q


for f in FR:
    k = keys[f]
    for b, m in k['bones'].items():
        bone = P[b]
        bone.location = m.translation
        bone.keyframe_insert('location', frame=f)
        if bone.rotation_mode == 'XYZ':
            bone.rotation_euler = k['bend'][b]
            bone.keyframe_insert('rotation_euler', frame=f)
        else:
            bone.rotation_quaternion = near(b, m.to_quaternion())
            bone.keyframe_insert('rotation_quaternion', frame=f)
    for n, v in zip(('Gaze X', 'Gaze Y'), k['gaze']):
        P['Head'][n] = float(v)
        P['Head'].keyframe_insert(f'["{n}"]', frame=f)
    for o in (scroll, brush):
        o.location = k['tools'][o.name][0]
        o.rotation_quaternion = near(o.name, k['tools'][o.name][1])
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_quaternion', frame=f)
for a in {rig.animation_data.action, scroll.animation_data.action, brush.animation_data.action}:
    for c in a.fcurves:
        for p in c.keyframe_points:
            p.interpolation = 'LINEAR'
        c.update()
for d in SIDES:
    print('SHORT', d, 'grips miss by', round(max(short[d]), 3), 'tool follows hand by', moved[d])
for d in SIDES:
    v = np.diff(bends[d]) * 30
    print('BEND', d, ' '.join(f'{x:.0f}' for x in bends[d]))
    print('BEND', d, 'upper arm turning', ' '.join(f'{x:.0f}' for x in turns[d]))
    print('WRIST', d, ' '.join(f'{x:.0f}' for x in wrists[d]))
    print('BEND', d, 'speed', abs(v).max().round(), 'at', abs(v).argmax(), 'acc over 9000 at', [(int(i), int(abs(x))) for i, x in enumerate(np.diff(v) * 30) if abs(x) > 9000])
if 'draft' in sys.argv:
    raise SystemExit
for o in hidden:
    o.hide_viewport = False
print('DENT', brush_grip.dent(s, rig))
shape = s.objects['Glove'].data.shape_keys
for f in FR:
    shape.key_blocks[brush_grip.KEY].value = keys[f]['grip']
    shape.key_blocks[brush_grip.KEY].keyframe_insert('value', frame=f)
import scarf_give
import strap_ride
strap_ride.install(s, FR)
span = (3, 7, 28, 38) if ENTER else (5, 11, 36, 44)
scarf_give.install(s, FR, [ease((u - span[0]) / (span[1] - span[0])) * (1 - ease((u - span[2]) / (span[3] - span[2]))) for u in range(len(FR))])
s.frame_set(FR[0])
import roll_ends
print('ROLL', roll_ends.install())
bpy.ops.wm.save_as_mainfile(filepath=str(W / f'reach-{name}.blend'), compress=True)
# end poses against the loops
for f in (FR[0], FR[-1]):
    s.frame_set(f)
    loop = (QUIET if (f == FR[0]) == ENTER else WORK)[f]
    inv = (P['Torso'].matrix @ rest['Torso'].inverted()).inverted()
    print('JOIN', f, 'hands and tools off by', {k: round((inv @ m).translation.__sub__(loop[k].translation).length, 4) for k, m in
          (('Hand.L', P['Hand.L'].matrix), ('Hand.R', P['Hand.R'].matrix), (SCROLL, scroll.matrix_world), (BRUSH, brush.matrix_world))})
print('SAVED', name)
