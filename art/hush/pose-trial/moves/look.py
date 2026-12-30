"""Quick stills for a first look, not a render. -b SCENE -P look.py -- OUTFOLDER frame [frame ...]"""
from pathlib import Path
import sys
import bpy
out, *frames = sys.argv[sys.argv.index('--') + 1:]
s = bpy.context.scene; r = s.render
r.engine = 'BLENDER_WORKBENCH'
r.use_freestyle = r.use_compositing = r.use_sequencer = False
r.resolution_x, r.resolution_y, r.resolution_percentage = 392, 448, 100
r.film_transparent = True
s.display.shading.light = 'STUDIO'; s.display.shading.color_type = 'MATERIAL'
for f in map(int, frames):
    s.frame_set(f); r.filepath = str(Path(out).resolve() / f'{f:03d}.png'); bpy.ops.render.render(write_still=True)
