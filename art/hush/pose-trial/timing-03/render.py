"""Render listed frames with the desk ink recipe. Refuses a scene whose technical screen is blocked.

blender -b --factory-startup --disable-autoexec ROUTE-context.blend -P render.py -- ROUTE SCREEN.json FOLDER frame [frame ...]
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
from body_checks.screen import validate_screen

job, screen, folder, *frames = sys.argv[sys.argv.index('--') + 1:]
validate_screen(OUT / 'work' / screen, Path(bpy.data.filepath))
out = OUT / folder / f'{job}-layers'
FR = [f for f in map(int, frames) if not all((out / d / f'{f:03d}.png').exists() for d in ('art', 'ink'))]
q = {}
T0 = time.time()
source = (HUSH / 'layers/ink/desk_render.py').read_text(encoding='utf8')
exec(compile(source[source.index('s = bpy.context.scene; r ='):], 'desk_render', 'exec'))
