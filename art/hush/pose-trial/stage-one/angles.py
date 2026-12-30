"""Key moments from 72 angles (every 15 degrees, from below, level and above). Diagnostic, -b SCENE -P angles.py -- NAME frame [frame ...]"""
from math import radians
from pathlib import Path
import sys
import bpy
from mathutils import Matrix, Vector
name, *F = sys.argv[sys.argv.index('--') + 1:]
out = Path(__file__).resolve().parent / 'angles'
s = bpy.context.scene; r, c = s.render, s.camera
r.engine = 'BLENDER_WORKBENCH'; r.use_freestyle = r.use_compositing = r.use_sequencer = False
r.film_transparent, r.resolution_percentage = True, 100
r.resolution_x, r.resolution_y = 300, 340
s.display.shading.light, s.display.shading.color_type, s.display.render_aa = 'STUDIO', 'MATERIAL', '8'
c.animation_data_clear(); c.parent = None; c.constraints.clear()
if c.data.animation_data: c.data.animation_data_clear()
c.data.type, c.data.ortho_scale = 'ORTHO', 5.6
c.data.shift_x = c.data.shift_y = 0
rig = s.objects['22 | Body rig']
for f in map(int, F):
    s.frame_set(f)
    a, b = (rig.matrix_world @ rig.pose.bones[n].head for n in ('Torso', 'Head'))
    p = (a + b) / 2 + Vector((0, 0, .25))
    for e in (-30, 0, 30):
        for z in range(0, 360, 15):
            q = Matrix.Rotation(radians(z), 3, 'Z') @ Matrix.Rotation(radians(90 - e), 3, 'X')
            W = q.to_4x4(); W.translation = p + q.col[2] * 14; c.matrix_world = W
            r.filepath = str(out / f'{name}-{f:03d}_{e + 30:02d}_{z:03d}.png'); bpy.ops.render.render(write_still=True)
