"""How far the arm has turned and where the fist is, along the way from rest to raised. One frame only.
-b quiet-context.blend -P probe.py -- SHEET.json"""
from pathlib import Path
import sys
import bpy

M = Path(__file__).resolve().parents[1]
text = (M / 'build_landed.py').read_text(encoding='utf8')
sheet = sys.argv[sys.argv.index('--') + 1]
sys.argv = ['x', '--', sheet, str(M / 'work/none.blend'), 'speed']
__file__ = str(M / 'build_landed.py')
head = text[:text.index('base_arm = {}')]
exec(compile(head, 'build_landed', 'exec'))
from bpy_extras.object_utils import world_to_camera_view as view
scene.objects['Tunic'].hide_viewport = True
scene.frame_set(128)
rest = channels()
poses = {k: {n: np.array(v) for n, v in p.items()} for k, p in S['arm']['poses'].items()}


def walk(a, b, label):
    last, total = None, 0
    for i in range(41):
        set_arm(blend(a, b, i / 40))
        update()
        now = [P[n].matrix.copy() for n in JOINTS[1:]]
        if last:
            total += max(turn_between(x, y) for x, y in zip(last, now))
        last = now
        if i % 4 == 0:
            v = view(scene, scene.camera, rig.matrix_world @ P['Hand.L'].tail)
            print('PROBE', label, i / 40, 'turned', round(total), 'fist', round(98 + v.x * 392), round((1 - v.y) * 448), flush=True)


walk(rest, poses['raised'], 'rest>raised')
for k in ('kick', 'out', 'pulled'):
    walk(rest, poses[k], 'rest>' + k)
    walk(poses[k], poses['raised'], k + '>raised')
