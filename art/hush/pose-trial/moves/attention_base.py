"""The whole 298-frame Attention loop on the v6 arms, with the belt timing and buckle raise. New files only.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P attention_base.py -- attention
Uses the approved conversion in ../v6/context/build.py. Writes work/attention/attention-context.blend.
"""
from pathlib import Path

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
script = HERE.parent / 'v6/context/build.py'
text = script.read_text(encoding='utf8')
for old, new in (("OUT = Path(__file__).resolve().parent\n", f"OUT = Path({str(HERE / 'work/attention')!r})\n"),
                 ("V6 = OUT.parent\n", f"V6 = Path({str(HERE.parent / 'v6')!r})\n"),
                 ("HUSH = OUT.parents[2]\n", f"HUSH = Path({str(HERE.parents[1])!r})\n"),
                 ("'Attention-161', 162, 251, 162)", "'Attention-161', 1, 298, 162)")):
    assert text.count(old) == 1, old
    text = text.replace(old, new)
exec(compile(text, str(script), 'exec'), {'__name__': 'attention_base', '__file__': str(script)})

path = HERE / 'work/attention/attention-context.blend'
bpy.ops.wm.open_mainfile(filepath=str(path))
scene = bpy.context.scene
for name in ('Crossbody \u2022 front', 'Crossbody \u2022 rear', 'Buckle'):
    shape = scene.objects[name].data.shape_keys
    for f in range(scene.frame_start, scene.frame_end + 1):
        shape.eval_time = 10 * f
        shape.keyframe_insert('eval_time', frame=f)
    for p in shape.animation_data.action.fcurves.find('eval_time').keyframe_points:
        p.interpolation = 'LINEAR'
for block in scene.objects['Buckle'].data.shape_keys.key_blocks:
    p = np.array([x.co for x in block.data])
    n = np.linalg.svd(p - p.mean(0), full_matrices=False)[2][2]
    n *= -np.sign(n[1]) * .012
    for x in block.data:
        x.co = np.array(x.co) + n
        if hasattr(x, 'handle_left'):
            x.handle_left, x.handle_right = np.array(x.handle_left) + n, np.array(x.handle_right) + n
bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
print('BASE', scene.frame_start, scene.frame_end, flush=True)
