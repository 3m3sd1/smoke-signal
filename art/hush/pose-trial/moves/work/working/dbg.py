"""Quiet -> Working and back with a real reach: he leans and twists from the hips, feet planted. The user chose this on 28 December 2026 ("Lean and twist").

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P working_moves.py -- NAME [draft]
NAME is quiet-working-060 or working-quiet-060. Needs work/working/NAME.blend (working_base.py), working.blend and work/shine/quiet.blend.
Writes work/working/reach-NAME.blend. First and last frames are the two loops, unchanged. Nothing stretches: see SHORT in the output.
"""
from math import radians, sin, pi
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

HERE = Path('C:/Source/smoke-signal/art/hush/pose-trial/moves')
HUSH = HERE.parents[1]
W = HERE / 'work/working'
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HUSH / 'landed/arm-match/work'), str(HUSH / 'working-table')]
from table import NIB, WELL_AXIS
from transfer import controls, solve

name = sys.argv[sys.argv.index('--') + 1]
ENTER = name.startswith('quiet')
RIG, SCROLL, BRUSH = '22 | Body rig', 'Scroll | Paper centre', 'Brush | Ink tip'
SIDES = ('.L', '.R')

# hip shift x y z, then yaw, pitch, roll in degrees (working_pose.py, with a little to spare)
POT = np.array((-.215, -.185, -.185, 16., 16., 13.5))
DESK = np.array((.03, -.13, -.08, -17., 14., -6.))
UP = np.array((0., .03, 0., 0., -4., 0.))       # he springs a little past upright

# Time runs in frames from 0 to 54. Each pair is start and end of one quick change; between them he holds.
T = dict(pot=(2, 9), pot_off=(13, 20), desk=(14, 21), desk_off=(24, 30), up=(25, 30), up_off=(31, 40),
         handR=(2, 10), rise=(12, 16), carry=(14, 24), lower=(35, 46), handL=(12, 21), take=(24, 32),
         look_pot=(0, 5), look_pot_off=(12, 17), look_desk=(13, 18), look_desk_off=(26, 33)) if ENTER else \
    dict(desk=(8, 15), desk_off=(18, 25), pot=(19, 27), pot_off=(32, 40), up=(33, 39), up_off=(40, 50),
         lift=(0, 9), carry=(17, 27), dip=(26, 31), handR=(33, 45), take=(7, 16), handL=(18, 29),
         look_desk=(5, 10), look_desk_off=(17, 22), look_pot=(16, 21), look_pot_off=(31, 38))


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


def posed(x):
    q = Quaternion((0, 0, 1), radians(x[3])) @ Quaternion((1, 0, 0), radians(x[4])) @ Quaternion((0, 1, 0), radians(-x[5]))
    hip = Vector((0, 0, 1.42))
    return Matrix.Translation(hip + Vector(x[:3])) @ q.to_matrix().to_4x4() @ Matrix.Translation(-hip), q


def read(path, frames):
    """Arms and tools of a finished loop, relative to the chest."""
    bpy.ops.wm.open_mainfile(filepath=str(path))
    s = bpy.context.scene
    bones = s.objects[RIG].pose.bones
    rest = bones['Torso'].bone.matrix_local.inverted()
    out = {}
    for f in frames:
        s.frame_set(f)
        inv = (bones['Torso'].matrix @ rest).inverted()
        out[f] = {b + d: inv @ bones[b + d].matrix for b in ('Shoulder', 'Elbow', 'Hand') for d in SIDES}
        out[f].update({o: inv @ s.objects[o].matrix_world for o in (SCROLL, BRUSH)})
        out[f].update({'world ' + o: s.objects[o].matrix_world.copy() for o in (SCROLL, BRUSH)})
    return out


FR = range(61, 116)
QUIET, WORK = read(HERE / 'work/shine/quiet.blend', FR), read(W / 'working.blend', FR)
bpy.ops.wm.open_mainfile(filepath=str(W / f'{name}.blend'))
s = bpy.context.scene
rig = s.objects[RIG]
P = rig.pose.bones
rest = {b.name: b.bone.matrix_local.copy() for b in P}
scroll, brush = s.objects[SCROLL], s.objects[BRUSH]
ARM = [b + d for d in SIDES for b in ('Shoulder Move', 'Upper FK', 'Bend FK', 'Forearm Roll', 'Wrist FK')]
base = {}
for f in FR:
    s.frame_set(f)
    base[f] = dict(pelvis=P['Pelvis'].matrix.copy(), torso=P['Torso'].matrix.copy(), head=P['Head'].matrix.copy(),
                   neck=P['Neck'].matrix_basis.copy(), gaze=(P['Head']['Gaze X'], P['Head']['Gaze Y']))
DOCK = QUIET[61]['world ' + BRUSH].to_quaternion()
REST = QUIET[61]['world ' + SCROLL].copy()


def dock_turn(grips, shoulder):
    """The brush is round, so it may stand in the pot turned any way: pick the turn that puts the palm nearest him."""
    best = min(np.arange(0, 360, 3), key=lambda a: ((NIB_AT @ DOCKED(a) @ grips).translation - shoulder).length)
    return DOCKED(best)


NIB_AT = Matrix.Translation(NIB)
UPRIGHT = WELL_AXIS.to_track_quat('Z', 'Y')
DOCKED = lambda a: (UPRIGHT @ Quaternion((0, 0, 1), radians(a))).to_matrix().to_4x4()

grip_frame = FR[0] + (T['rise'][0] if ENTER else T['dip'][1])
pot_chest = posed(POT)[0]
turned = dock_turn(WORK[grip_frame][BRUSH].inverted() @ WORK[grip_frame]['Hand.R'], pot_chest @ rest['Shoulder.R'].translation)

keys, short = {}, {d: [] for d in SIDES}
for f in FR:
    u = f - FR[0]
    q0, w0, b0 = QUIET[f], WORK[f], base[f]
    s.frame_set(f)
    x = POT * window(u, 'pot') + DESK * window(u, 'desk') + UP * window(u, 'up')
    move, turn = posed(x)
    P['Pelvis'].matrix = move @ b0['pelvis']
    bpy.context.view_layer.update()
    # The face stays readable: the head takes back most of the lean, and looks at what he reaches for.
    lp, ld = window(u, 'look_pot'), window(u, 'look_desk')
    level = Quaternion().slerp(turn.inverted(), .62)
    look = Quaternion((0, 0, 1), radians(-15 * lp + 5 * ld)) @ Quaternion((1, 0, 0), radians(5 * lp + 8 * ld))
    now = P['Head'].matrix.copy()
    p, q = at(now)
    P['Head'].matrix = Matrix.Translation(p) @ (look @ level @ q).to_matrix().to_4x4()
    gx, gy = b0['gaze']
    free = max(lp, ld)
    P['Head']['Gaze X'] = float(gx * (1 - free) - .95 * lp + .25 * ld)
    P['Head']['Gaze Y'] = float(gy * (1 - free) - .75 * lp - .9 * ld)
    bpy.context.view_layer.update()
    chest = P['Torso'].matrix @ rest['Torso'].inverted()

    # tools
    take = burst(u, 'take') if ENTER else 1 - burst(u, 'take')
    sheet = mix(REST, chest @ w0[SCROLL], take)
    sheet.translation.z += .13 * sin(pi * take)
    if ENTER:
        rise, carry, hover, held = burst(u, 'rise'), burst(u, 'carry'), 1 - burst(u, 'lower'), u >= T['rise'][0]
    else:
        rise, carry, hover, held = 1 - burst(u, 'dip'), 1 - burst(u, 'carry'), burst(u, 'lift'), u <= T['dip'][1]
    docked = Matrix.Translation(NIB + WELL_AXIS * (.5 * rise)) @ turned
    ready = w0[BRUSH].copy()
    ready.translation += Vector((-.06, -.02, .16)) * hover
    pen = mix(docked, chest @ ready, carry)
    pen.translation += Vector((-.06, -.1, .16)) * sin(pi * carry)
    if not held:
        pen = q0['world ' + BRUSH].copy()

    # hands: with the quiet body, then on the tool
    hands = {}
    onL = burst(u, 'handL') if ENTER else 1 - burst(u, 'handL')
    onR = burst(u, 'handR') if ENTER else 1 - burst(u, 'handR')
    gripL = sheet @ w0[SCROLL].inverted() @ w0['Hand.L']
    gripR = (pen if held else NIB_AT @ turned) @ w0[BRUSH].inverted() @ w0['Hand.R']
    for d, on, grip, out in (('.L', onL, gripL, Vector((.12, -.03, .22))), ('.R', onR, gripR, Vector((-.10, -.02, .26)))):
        m = mix(chest @ q0['Hand' + d], grip, on)
        m.translation += out * sin(pi * on) * .8
        e = mix(chest @ q0['Elbow' + d], chest @ w0['Elbow' + d], on)
        e.translation.x += (.10 if d == '.L' else -.10) * sin(pi * on)
        e.translation.z += .06 * on * window(u, 'pot') if d == '.R' else 0
        S = mix(chest @ q0['Shoulder' + d], chest @ w0['Shoulder' + d], on)
        arm = {'Shoulder' + d: S, 'Elbow' + d: e, 'Hand' + d: m, 'Torso': P['Torso'].matrix.copy()}
        k = solve(arm, rest, d)
        k['w'] = k['w'] if not k['exact'] else m.translation.copy()
        fore = (k['w'] - k['e']).normalized()
        eq = e.to_quaternion()
        k['X']['Elbow'] = ((eq @ Vector((0, 1, 0))).rotation_difference(fore) @ eq).to_matrix().to_4x4()
        controls(rig, rest, k, d)
        short[d].append(k['short'])
        if d=='.R' and u%3==0: print('R',u,'on',round(on,2),'short',round(k['short'],3),'socket',[round(v,2) for v in k['piv']],'wrist',[round(v,2) for v in m.translation],'dist',round((m.translation-k['piv']).length,2),'pen',[round(v,2) for v in pen.translation],'palm',[round(v,2) for v in m@(rest['Hand.R'].inverted()@Vector((-1.33,-.072,1.435)))])
    scroll.matrix_world, brush.matrix_world = sheet, pen
    bpy.context.view_layer.update()
    keys[f] = dict(bones={b: P[b].matrix_basis.copy() for b in ('Pelvis', 'Head', *ARM)}, bend={b: P[b].rotation_euler.copy() for b in ARM if P[b].rotation_mode == 'XYZ'},
                   gaze=(P['Head']['Gaze X'], P['Head']['Gaze Y']), tools={o.name: at(o.matrix_basis) for o in (scroll, brush)})


w=WORK[61]; g=w[BRUSH].inverted()@w['Hand.R']; print('GRIP',[round(v,2) for v in g.translation],[round(v,2) for v in w[BRUSH].inverted()@(w['Hand.R']@(rest['Hand.R'].inverted()@Vector((-1.33,-.072,1.435))))])
