"""Find arm poses for Landed with small turns between them. Prints control values; saves quick stills.

blender -b --factory-startup --disable-autoexec work/quiet-context.blend -P pose_finder.py
Hand and elbow goals are in 588 x 448 clip pixels, plus depth toward the viewer in scene units from the shoulder.
"""
import json
import math
from pathlib import Path
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Quaternion, Vector
import numpy as np

HERE = Path(__file__).resolve().parent
HUSH = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HUSH / 'landed/arm-match/work'), str(HUSH / 'body_checks')]
from transfer import controls
import upper
sys.path.insert(0, str(HERE))
import palm

s = bpy.context.scene
s.frame_set(120)
rig = s.objects['22 | Body rig']
rest = {b.name: b.bone.matrix_local.copy() for b in rig.pose.bones}
P = rig.pose.bones
for o in [*s.objects, *(o.data.shape_keys for o in s.objects if getattr(o.data, 'shape_keys', None))]:
    if o.animation_data:                         # a render would otherwise play the clip over the test pose
        o.animation_data.action = None
UP, FORE = ((rest[b].translation - rest[a].translation).length for a, b in (('Shoulder.L', 'Elbow.L'), ('Elbow.L', 'Hand.L')))
update = bpy.context.view_layer.update
base_torso = P['Torso'].matrix.copy()
base_pelvis = P['Pelvis'].matrix.copy()
base_basis = P['Torso'].matrix_basis.copy()
view = (rig.matrix_world.to_3x3().inverted() @ s.camera.matrix_world.to_3x3()).normalized()
RIGHT, UPWARD, TOWARD = (view.col[i].copy() for i in range(3))
s.objects['Glove.001'].data.shape_keys.key_blocks['Closed fist'].value = 1


def px(p):
    v = world_to_camera_view(s, s.camera, rig.matrix_world @ p)
    return Vector((98 + 392 * v.x, 448 * (1 - v.y)))


def body(lean=0, pitch=0, drop=0):
    """lean + = to screen right, pitch + = bow toward the viewer, drop in scene units."""
    m = base_pelvis.copy()
    m.translation += Vector((0, 0, -drop))
    P['Pelvis'].matrix = m
    P['Torso'].matrix_basis = base_basis
    update()
    m = P['Torso'].matrix.copy()
    t = Matrix.Translation(m.translation)
    P['Torso'].matrix = t @ Matrix.Rotation(math.radians(lean), 4, 'Y') @ Matrix.Rotation(math.radians(pitch), 4, 'X') @ t.inverted() @ m
    update()


def direction(right, up, toward):
    return (RIGHT * right + UPWARD * up + TOWARD * toward).normalized()


def arm(shoulder, upper_dir, fore_dir, hand_from=None, twist=0):
    """Set the arm from directions in the camera view. The hand follows the forearm, with its roll taken from hand_from."""
    torso = P['Torso'].matrix @ rest['Torso'].inverted()
    piv = torso @ rest['Shoulder.L'].translation
    a = piv + direction(*shoulder[:3]) * shoulder[3]
    e = a + direction(*upper_dir) * UP
    w = e + direction(*fore_dir) * FORE
    v = (w - e).normalized()
    q = hand_from.copy()
    q = (q @ Vector((0, 1, 0))).rotation_difference(v) @ q
    q = Quaternion(v, math.radians(twist)) @ q
    k = dict(torso=torso, piv=piv, a=a, e=e, w=w, X={'Elbow': q.to_matrix().to_4x4(), 'Hand': q.to_matrix().to_4x4()})
    controls(rig, rest, k, '.L')
    update()


def state():
    c = {'Shoulder Move.L': list(P['Shoulder Move.L'].location), 'Upper FK.L': list(P['Upper FK.L'].rotation_quaternion),
         'Bend FK.L': list(P['Bend FK.L'].rotation_euler), 'Forearm Roll.L': list(P['Forearm Roll.L'].rotation_euler), 'Wrist FK.L': list(P['Wrist FK.L'].rotation_quaternion)}
    return {k: [round(x, 5) for x in v] for k, v in c.items()}


def report(name):
    g = bpy.context.evaluated_depsgraph_get()
    m = upper.measure(s, g)
    hits = [k.split('intersects.')[1] for k, v in m.items() if k.startswith('upper.hand.L.intersects.') and v == 1]
    glove = s.objects['Glove.001'].evaluated_get(g)
    me = glove.to_mesh()
    c = np.mean([px(rig.matrix_world.inverted() @ glove.matrix_world @ v.co) for v in me.vertices], 0)
    glove.to_mesh_clear()
    hits += ['R:' + k.split('intersects.')[1] for k, v in m.items() if k.startswith('upper.hand.R.intersects.') and v == 1]
    mine = upper._Surface(glove, glove.data, g)
    scroll = s.objects['Scroll | Paper centre']
    for o in [scroll, *scroll.children_recursive, s.objects['Buckle']]:
        e = o.evaluated_get(g)
        if e.type == 'MESH' and not o.hide_render and e.data.polygons and mine.intersects(upper._Surface(e, e.data, g)):
            hits.append(o.name)
    print('POSE', name, 'fist', c.round().astype(int).tolist(), 'elbow', [round(x) for x in px(P['Elbow.L'].head)], 'touches', hits, flush=True)
    return {b: P[b].matrix.to_quaternion() for b in ('Torso', 'Shoulder.L', 'Elbow.L', 'Hand.L')}


def shot(name):
    r = s.render
    r.engine = 'BLENDER_WORKBENCH'
    r.use_freestyle = r.use_compositing = r.use_sequencer = False
    r.resolution_x, r.resolution_y, r.resolution_percentage = 392, 448, 200
    s.display.shading.light = 'STUDIO'
    s.display.shading.color_type = 'MATERIAL'
    r.filepath = str(HERE / f'work/pose-{name}.png')
    bpy.ops.render.render(write_still=True)


UPB, LOW = dict(lean=-7, pitch=-4, drop=0), dict(lean=2, pitch=11, drop=.32)
# name: hand roll taken from, body, shoulder shift, upper arm, forearm, fist roll (palm.py: 0 = thumb up)
TRIALS = (
    ('raised', 'rest', UPB, (.8, .6, .1, .148), (.95, .24, .2), (.42, .8, .43), 15),
    ('pull-g', 'raised', LOW, (.25, -.6, .8, .148), (.62, -.7, .36), (-.38, -.14, .92), 5),
    ('kick', 'pull-g', dict(lean=2, pitch=7, drop=.24), (.25, -.5, .8, .145), (.64, -.68, .36), (-.24, .26, .93), 10),
    ('out-b', 'pull-g', dict(lean=-1, pitch=-5, drop=-.2), (.3, .3, 0, .04), (.88, -.45, .15), (.75, -.25, .6), 5),
    ('pull-30', 'raised', LOW, (.25, -.6, .8, .148), (.62, -.7, .36), (-.38, -.14, .92), 30),
    ('pull-20', 'raised', LOW, (.25, -.6, .8, .148), (.62, -.7, .36), (-.38, -.14, .92), -20),
)

if __name__ == '__main__':
    start = P['Hand.L'].matrix.to_quaternion()
    body()
    q0 = {b: P[b].matrix.to_quaternion() for b in ('Torso', 'Shoulder.L', 'Elbow.L', 'Hand.L')}
    turns, saved, before = {}, {}, q0
    # name: hand roll taken from, body, shoulder shift, upper arm direction, forearm direction, extra twist
    hands = {'rest': start}
    thumb, _ = palm.thumb_axis(rig, s.objects['Glove.001'])
    for name, near, b, sh, u, v, tw in TRIALS:
        body(**b)
        arm(sh, u, v, hands[near], 0)
        now = palm.roll(rig, thumb)
        arm(sh, u, v, hands[near], 1)            # which way a twist rolls the fist
        way = 1 if (palm.roll(rig, thumb) - now + 180) % 360 > 180 else -1
        arm(sh, u, v, hands[near], way * ((tw - now + 180) % 360 - 180))
        print('ROLL', name, round(palm.roll(rig, thumb)), 'forearm', round(math.degrees(P['Forearm Roll.L'].rotation_euler[1])))
        hands[name] = P['Hand.L'].matrix.to_quaternion()
        saved[name] = state()
        now = report(name)
        shot(name)
        for other, q in (('rest', q0), ('raised', turns.get('raised')), ('pull-g', turns.get('pull-g'))):
            if q:
                print('  from', other, {k: round(math.degrees(2 * math.acos(min(1, abs(q[k].rotation_difference(now[k]).w))))) for k in now})
        turns[name] = now
    (HERE / 'work/poses.json').write_text(json.dumps(saved, indent=1))
