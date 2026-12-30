"""As render.py, for a motion the user has accepted: its own recorded speeds are its limit (body_checks/approved.py). Anything else refuses.

blender -b --factory-startup --disable-autoexec SCENE.blend -P render_approved.py -- ROUTE MOTION CAPTURE.json FOLDER [wide=864] frame [frame ...]
wide: a wider picture at the same scale, the same amount more on both sides, for moves where the scarf leaves the usual 784. Paste it at (1176 - width) / 2.
"""
from pathlib import Path
import shutil
import sys
import time

import bpy
import numpy as np

OUT = Path(__file__).resolve().parent
HUSH = OUT.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HUSH))
from body_checks.approved import check

job, motion, capture, folder, *frames = sys.argv[sys.argv.index('--') + 1:]
blocked = check(motion, OUT / 'work' / capture, Path(bpy.data.filepath))
assert not blocked, blocked
wide = frames.pop(0)[5:] if frames[0].startswith('wide=') else None
out = OUT / folder / f'{job}-layers'
FR = [f for f in map(int, frames) if not all((out / d / f'{f:03d}.png').exists() for d in ('art', 'ink'))]
q = {}
T0 = time.time()
source = (HUSH / 'layers/ink/desk_render.py').read_text(encoding='utf8')
if wide:
    usual = 'r.resolution_x, r.resolution_y = 784, 896'
    assert source.count(usual) == 1 and 784 < int(wide) <= 896      # up to 896 the height still sets the scale
    source = source.replace(usual, f'r.resolution_x, r.resolution_y = {int(wide)}, 896')
exec(compile(source[source.index('s = bpy.context.scene; r ='):], 'desk_render', 'exec'))
