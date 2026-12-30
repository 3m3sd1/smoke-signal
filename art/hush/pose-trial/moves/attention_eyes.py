"""The accepted lift and Attention (../timing-03) with round eyes and the clear right collar. Bodies are untouched. New files only.

blender -b --factory-startup --disable-autoexec ../timing-03/NAME-context.blend --python-exit-code 1 -P attention_eyes.py -- NAME      NAME is bridge or attention
"""
from pathlib import Path
import sys

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import collar_clearance
import kling_eyes

name = sys.argv[-1]
s = bpy.context.scene
rig = s.objects['22 | Body rig']
curves = rig.animation_data.action.fcurves
F = range(s.frame_start, s.frame_end + 1)
REST = .25       # Surprise is only a pop on round eyes, so it settles instead of staying at full
# share of the old Surprise kept: a pop on each opening, then the settled size
share = (lambda f: np.interp(f, (133, 137, 143, 145, 150, 155), (1, REST, REST, 1, 1, REST))) if name == 'bridge' else (lambda f: REST)
for prop, new in (('Surprise', lambda f, v: v * share(f)), ('Squint', lambda f, v: 0.)):
    c = curves.find(f'pose.bones["Head"]["{prop}"]')
    head = rig.pose.bones['Head']
    old = [c.evaluate(f) if c else head[prop] for f in F]
    if c:
        curves.remove(c)
    for f, v in zip(F, old):
        head[prop] = float(new(f, v))
        head.keyframe_insert(f'["{prop}"]', frame=f)
kling_eyes.install(s)
collar_clearance.install(s)
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / f'work/attention/{name}.blend'), compress=True)
print('SAVED', name, F[0], F[-1])
