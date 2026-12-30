"""Attention -> Quiet: he lowers the arm fast, turns back, and settles. Any start point.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P attention_quiet.py -- NNN
The move is LAST + 1 frames from loop frame NNN + 1. Writes work/working/attention-quiet-NNN.blend: the whole Quiet loop with the move laid over those
frames, so a move that crosses the loop's end needs nothing special (frame 299 is frame 1). The arm goes down the accepted lift's own path, backwards.
"""
from math import degrees, pi, sin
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
sys.path[:0] = [str(HERE), str(HUSH / 'landed/arm-match/work')]
from transfer import controls, solve

START, LAST = int(sys.argv[-1]) + 1, 34
wrap = lambda f: (f - 1) % 298 + 1
RIG = '22 | Body rig'
LEFT = [b + '.L' for b in ('Shoulder', 'Elbow', 'Hand')]
ARM = [b + '.L' for b in ('Shoulder Move', 'Upper FK', 'Bend FK', 'Forearm Roll', 'Wrist FK')]
STRAPS = ('Crossbody \u2022 front', 'Crossbody \u2022 rear')


def stored(key):
    """The loops, as read by attention_moves.py."""
    p = max(W.glob(key + '-*.pickle'), key=lambda p: p.stat().st_mtime)
    return pickle.loads(p.read_bytes())


def ease(t):
    t = min(1., max(0., t))
    return t * t * t * (10 + t * (-15 + 6 * t))


def burst(u, a, b):
    return ease(min(1., max(0., (u - a) / (b - a))) ** .85)


def mix(a, b, w):
    a, b = Matrix(a), Matrix(b)
    q, r = a.to_quaternion(), b.to_quaternion()
    return Matrix.Translation(a.translation.lerp(b.translation, w)) @ q.slerp(-r if q.dot(r) < 0 else r, w).to_matrix().to_4x4()


def part(q, w):
    return Quaternion().slerp(-q if q.w < 0 else q, w)


CALL, LIFT, HEADS = stored('readall-attention'), stored('readall-lift'), stored('headsall2')
bpy.ops.wm.open_mainfile(filepath=str(W / 'quiet-ends.blend'))
s = bpy.context.scene
rig = s.objects[RIG]
P = rig.pose.bones
rest = {b.name: b.bone.matrix_local.copy() for b in P}
hidden = [o for o in s.objects if o.type in ('MESH', 'CURVE', 'GREASEPENCIL') and not o.hide_viewport]
for o in hidden:
    o.hide_viewport = True


def lifted(g):
    a = min(161, int(g))
    return {b: mix(LIFT[a][b], LIFT[a + 1][b], g - a) for b in LEFT}


keys, bends, last = {}, [], {}
for u in range(LAST + 1):
    f = wrap(START + u)
    s.frame_set(f)
    torso, root = P['Torso'].matrix.copy(), P['Root'].matrix.copy()
    quiet = {b: (torso @ rest['Torso'].inverted()).inverted() @ P[b].matrix for b in LEFT}
    base = {b: P[b].matrix.to_quaternion() for b in ('Neck', 'Head')}
    props = {k: float(P['Head'].get(k, 0)) for k in ('Gaze X', 'Gaze Y', 'Surprise', 'Concerned', 'Blink')}
    # a small lift, then the arm drops and the body gives with it
    dip = -.055 * burst(u, 5, 11) * (1 - burst(u, 13, 25)) + .018 * burst(u, 0, 3) * (1 - burst(u, 4, 8))
    P['Root'].matrix = Matrix.Translation((0, 0, dip)) @ root
    bpy.context.view_layer.update()
    chest = P['Torso'].matrix @ rest['Torso'].inverted()
    down, up = burst(u, 3, 11), burst(u, 0, 3)
    path = lifted(150 - 14 * down)
    settle = sin(pi * min(1., max(0., (u - 9) / 13))) * (1 - burst(u, 12, 22))      # the hand swings a little past its rest
    arm = {}
    for b in LEFT:
        m = mix(mix(CALL[f][b], path[b], up), quiet[b], ease((u - 5) / 7))
        arm[b] = chest @ m
    arm['Hand.L'].translation += Vector((.045, .03, .012)) * settle
    arm['Shoulder.L'].translation.z += .0003 if 0 < u < LAST else 0
    arm['Torso'] = P['Torso'].matrix.copy()
    k = solve(arm, rest, '.L')
    eq = arm['Elbow.L'].to_quaternion()
    k['X']['Elbow'] = ((eq @ Vector((0, 1, 0))).rotation_difference((k['w'] - k['e']).normalized()) @ eq).to_matrix().to_4x4()
    controls(rig, rest, k, '.L')
    face = 1 - burst(u, 5, 11)      # the head follows the hand
    for b in ('Neck', 'Head'):
        want = part(Matrix(HEADS[f][b]).to_quaternion() @ base[b].inverted(), face) @ base[b]
        P[b].matrix = Matrix.Translation(P[b].matrix.translation) @ want.to_matrix().to_4x4()
        bpy.context.view_layer.update()
    eyes = {n: props[n] * (1 - face) + HEADS[f][n] * face for n in props}
    if not any(HEADS[wrap(START + i)]['Blink'] > .5 for i in range(14)):
        eyes['Blink'] = max(eyes['Blink'], 1 - abs(u - 8) / 3)
    a, b, c = (P[n].matrix.translation.copy() for n in LEFT)
    bends.append((degrees((b - a).angle(c - b)), degrees((c - b).angle(P['Hand.L'].matrix.to_quaternion() @ Vector((0, 1, 0)))), (c - last.get('hand', c)).length, dip))
    last['hand'] = c
    keys[f] = dict(bones={b: P[b].matrix_basis.copy() for b in ('Root', 'Neck', 'Head', *ARM)}, euler={b: P[b].rotation_euler.copy() for b in ARM if P[b].rotation_mode == 'XYZ'}, eyes=eyes, dip=dip)
    if u in (0, LAST):
        goal = {b: chest @ Matrix(CALL[f][b]) for b in LEFT} if u == 0 else {b: chest @ quiet[b] for b in LEFT}
        print('JOIN', f, 'left arm off by', round(max((P[b].matrix.translation - goal[b].translation).length for b in LEFT), 4), 'dip', round(dip, 4))
for path, names in (('BEND', 0), ('WRIST', 1)):
    print(path, ' '.join(f'{x[names]:.0f}' for x in bends))
print('HAND moves', ' '.join(f'{100 * x[2]:.0f}' for x in bends))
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
for n in STRAPS:                                  # baked in scene space: they go down with him, as in the accepted lift
    o = s.objects[n]
    home = o.location.copy()
    for f in range(1, 299):
        o.location = home + Vector((0, 0, keys[f]['dip'] if f in keys else 0))
        o.keyframe_insert('location', frame=f)
# the scarf tails wave as in the accepted lift, squeezed into this shorter move; still at both ends
raised, calm = stored('overlay-lift')['shapes'], stored('overlay-quiet')['shapes']
for n in ('Scarf \u2022 fold', 'Scarf \u2022 windward'):
    wave = np.array([raised[n][g] - calm[n][g] for g in range(120, 163)])
    for u in range(1, LAST):
        g = 42 * u / LAST
        d = wave[int(g)] + (wave[min(42, int(g) + 1)] - wave[int(g)]) * (g % 1)
        block = s.objects[n].data.shape_keys.key_blocks[wrap(START + u)]
        assert abs(block.frame - 10 * wrap(START + u)) < .1
        v = np.empty(len(block.data) * 3, np.float32)
        block.data.foreach_get('co', v)
        block.data.foreach_set('co', v + d)
for a in (rig, *(s.objects[n] for n in STRAPS)):
    for c in a.animation_data.action.fcurves:
        for p in c.keyframe_points:
            p.interpolation = 'LINEAR'
        c.update()
for o in hidden:
    o.hide_viewport = False
s.frame_set(START)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(W / f'attention-quiet-{START - 1:03d}.blend'), compress=True)
print('SAVED', START - 1)
