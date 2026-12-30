"""Working with a human grip on the brush. The tip still draws every stroke exactly where it did; hand, arm and handle angle change.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P working_grip.py -- OUT.blend PATH.json   (from working_path.py)   or   OUT.blend GX GY GZ HEIGHT
Reads work/working/working.blend. (GX GY GZ) is the point, fixed to the chest, that the handle leans to. HEIGHT is where on the handle he holds.
"""
import json
import os
from math import degrees
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parents[1] / 'landed/arm-match/work')]
import brush_grip
from transfer import controls, solve


def grip_arm(arm, rest, brush, height, tilt=brush_grip.TILT):
    """Hand on the brush with the fingers running on from the forearm. Returns the hand matrix and the solved arm."""
    e = arm['Elbow.R'].translation
    hold = brush.translation + brush.to_quaternion() @ Vector((0, 0, height))
    for _ in range(4):
        hand = brush_grip.hand_on(brush, height, hold - e, tilt)
        k = solve({**arm, 'Hand.R': hand}, rest, '.R')
        e = k['e']
    return hand, k


def forearm(hand, k, rest):
    """The forearm rolls with the hand, so the cuff sits square on the glove."""
    fore = (k['w'] - k['e']).normalized()
    q = hand.to_quaternion() @ (rest['Hand.R'].to_quaternion().inverted() @ rest['Elbow.R'].to_quaternion())
    return ((q @ Vector((0, 1, 0))).rotation_difference(fore) @ q).to_matrix().to_4x4()


if __name__ == '__main__':
    out, *g = sys.argv[sys.argv.index('--') + 1:]
    poke = Vector((-.16, .10, -.16)) * float(os.environ.get('POKE', 2))      # out, back, down: keeps the elbow off the shoulder-hand line, where it would flip sides
    path = json.loads((HERE / 'work/working' / g[0]).read_text()) if len(g) == 1 else None
    lean, height = (None, path['height']) if path else (Vector(map(float, g[:3])), float(g[3]))
    bpy.ops.wm.open_mainfile(filepath=str(HERE / 'work/working/working.blend'))
    s = bpy.context.scene
    rig, brush = s.objects['22 | Body rig'], s.objects['Brush | Ink tip']
    P = rig.pose.bones
    rest = {b.name: b.bone.matrix_local.copy() for b in P}
    ARM = [b + '.R' for b in ('Shoulder Move', 'Upper FK', 'Bend FK', 'Forearm Roll', 'Wrist FK')]
    hidden = [o for o in s.objects if o.type in ('MESH', 'CURVE') and not o.hide_viewport]
    for o in hidden:
        o.hide_viewport = True
    upper, fores = [], []
    keys, short, bend, wrist, last = {}, [], [], [], {}
    FR = range(s.frame_start, s.frame_end + 1)
    for f in FR:
        s.frame_set(f)
        arm = {n + '.R': P[n + '.R'].matrix.copy() for n in ('Shoulder', 'Elbow', 'Hand')}
        arm['Torso'] = P['Torso'].matrix.copy()
        tip = brush.matrix_world.translation.copy()
        chest = P['Torso'].matrix @ rest['Torso'].inverted()
        arm['Elbow.R'].translation += chest.to_3x3() @ poke
        pen = Matrix.Translation(tip) @ (Vector(path['frames'][str(f)][:3]) if path else chest @ lean - tip).to_track_quat('Z', 'Y').to_matrix().to_4x4()
        if path:
            height = path['frames'][str(f)][3]
        hand, k = grip_arm(arm, rest, pen, height)
        k['X']['Elbow'], k['X']['Hand'] = forearm(hand, k, rest), hand
        bend.append(controls(rig, rest, k, '.R')[0])
        upper.append((k['e'] - k['a']).normalized())
        fores.append((k['w'] - k['e']).normalized())
        short.append(k['short'])
        wrist.append(degrees((hand.to_quaternion() @ Vector((0, 1, 0))).angle(k['w'] - k['e'])))
        brush.matrix_world = pen
        bpy.context.view_layer.update()
        keys[f] = ({b: (P[b].location.copy(), P[b].rotation_euler.copy() if P[b].rotation_mode == 'XYZ' else P[b].rotation_quaternion.copy()) for b in ARM},
                   brush.matrix_basis.to_translation(), brush.matrix_basis.to_quaternion())
    for what, v in (('upper arm', upper), ('forearm', fores)):
        speed = [degrees(v[i].angle(v[i - 1])) * s.render.fps for i in range(len(v))]
        print('GRIP', what, 'swings fastest', sorted(((round(x), FR[i]) for i, x in enumerate(speed)), reverse=True)[:8])
    act, act2 = rig.animation_data.action, brush.animation_data.action
    for c in [c for c in act.fcurves if any(c.data_path.startswith(f'pose.bones["{b}"].') and ('rotation' in c.data_path or 'location' in c.data_path) for b in ARM)]:
        act.fcurves.remove(c)
    for c in [c for c in act2.fcurves if c.data_path in ('location', 'rotation_quaternion')]:
        act2.fcurves.remove(c)

    def near(n, q):
        if n in last and last[n].dot(q) < 0:
            q = -q
        last[n] = q.copy()
        return q

    for f in FR:
        row, loc, q = keys[f]
        for b, (l, r) in row.items():
            P[b].location = l
            P[b].keyframe_insert('location', frame=f)
            if P[b].rotation_mode == 'XYZ':
                P[b].rotation_euler = r
                P[b].keyframe_insert('rotation_euler', frame=f)
            else:
                P[b].rotation_quaternion = near(b, r)
                P[b].keyframe_insert('rotation_quaternion', frame=f)
        brush.location, brush.rotation_quaternion = loc, near('brush', q)
        brush.keyframe_insert('location', frame=f)
        brush.keyframe_insert('rotation_quaternion', frame=f)
    for a in (act, act2):
        for c in a.fcurves:
            for p in c.keyframe_points:
                p.interpolation = 'LINEAR'
    for o in hidden:
        o.hide_viewport = False
    print('DENT', brush_grip.dent(s, rig))
    s.objects['Glove'].data.shape_keys.key_blocks[brush_grip.KEY].value = 1.
    v = np.diff([*bend, bend[0]]) * 30
    print('GRIP short', round(max(short), 3), 'at', [f for f, x in zip(FR, short) if x > .003], 'bend', round(min(bend)), round(max(bend)),
          'wrist up to', round(max(wrist)), 'elbow speed', round(abs(v).max()), 'at', int(abs(v).argmax()) + 1,
          'acc over at', [i + 1 for i, x in enumerate(np.diff(v) * 30) if abs(x) > 9000])
    s.frame_set(FR[0])
    import roll_ends
    print('ROLL', roll_ends.install())
    bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'work/working' / out), compress=True)
