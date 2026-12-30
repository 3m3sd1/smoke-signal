"""The whole 298-frame Quiet loop on the v6 arms, first with its old eyes, then with the round ones. New files only.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P quiet_loop.py -- quiet
Writes work/quiet-loop/quiet-context.blend (old eyes) and work/quiet-loop/Quiet-round.blend, then the same with a clear collar as Quiet-round-2.blend.
"""
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
base = HERE / 'quiet_base.py'
text = base.read_text(encoding='utf8')
for old, new in (("{str(HERE / 'work')!r}", "{str(HERE / 'work/quiet-loop')!r}"), ("'Quiet-119', 105, 235, 120)", "'Quiet-119', 1, 298, 120)"),
                 ("path = HERE / 'work/quiet-context.blend'", "path = HERE / 'work/quiet-loop/quiet-context.blend'")):
    assert text.count(old) == 1, old
    text = text.replace(old, new)
exec(compile(text, str(base), 'exec'), {'__name__': 'quiet_loop', '__file__': str(base)})

from kling_eyes import install
install(bpy.context.scene)
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'work/quiet-loop/Quiet-round.blend'), compress=True)
import collar_clearance
collar_clearance.install(bpy.context.scene)
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'work/quiet-loop/Quiet-round-2.blend'), compress=True)
print('LOOP saved', flush=True)
