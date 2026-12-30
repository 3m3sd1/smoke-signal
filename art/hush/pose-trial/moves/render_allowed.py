"""As render.py, but accepts fast left-arm frames the user allowed in the number sheet (allowed.py). Anything else still refuses.

blender -b --factory-startup --disable-autoexec LANDED.blend -P render_allowed.py -- ROUTE SCREEN.json FOLDER SHEET.json frame [frame ...]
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

job, screen, folder, sheet, *frames = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, str(OUT))
from allowed import check
passed, blocked = check(OUT / 'work' / screen, Path(bpy.data.filepath), OUT / sheet)
assert not blocked, blocked
out = OUT / folder / f'{job}-layers'
FR = [f for f in map(int, frames) if not all((out / d / f'{f:03d}.png').exists() for d in ('art', 'ink'))]
q = {}
T0 = time.time()
source = (HUSH / 'layers/ink/desk_render.py').read_text(encoding='utf8')
exec(compile(source[source.index('s = bpy.context.scene; r ='):], 'desk_render', 'exec'))
