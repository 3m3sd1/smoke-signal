"""Diagnostic views, not a render. -b SCENE -P views.py -- side OUT frame [frame ...]   or   -- close OUT frame [frame ...]
side: the delivered camera turned 90 degrees to his raised arm. close: the raised shoulder from 36 angles."""
from math import radians
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector

mode, out, *F = sys.argv[sys.argv.index('--') + 1:]
out = Path(out).resolve()
s = bpy.context.scene
r, c = s.render, s.camera
r.engine = 'BLENDER_WORKBENCH'
r.use_freestyle = r.use_compositing = r.use_sequencer = False
r.film_transparent, r.resolution_percentage = True, 100
r.resolution_x, r.resolution_y = (392, 448) if mode == 'side' else (240, 240)
s.display.shading.light, s.display.shading.color_type, s.display.render_aa = 'STUDIO', 'MATERIAL', '8'
s.frame_set(int(F[0]))
M = c.matrix_world.copy()
rig = s.objects['22 | Body rig']
print('CAM', c.data.type, round(c.data.ortho_scale, 2), 'shift', round(c.data.shift_x, 3), round(c.data.shift_y, 3), 'at', [round(v, 2) for v in M.translation])
c.animation_data_clear()
c.parent = None
c.constraints.clear()
if c.data.animation_data:
    c.data.animation_data_clear()


def shoot(name, matrix):
    c.matrix_world = matrix
    r.filepath = str(out / name)
    bpy.ops.render.render(write_still=True)


if mode == 'side':
    turn = Matrix.Rotation(radians(90), 4, 'Z')             # about his own upright axis
    centre = rig.matrix_world.translation.copy()
    W = Matrix.Translation(centre) @ turn @ Matrix.Translation(-centre) @ M
    for f in map(int, F):
        s.frame_set(f)
        shoot(f'{f:03d}.png', W)
else:
    c.data.type, c.data.ortho_scale = 'ORTHO', 1.7
    c.data.shift_x = c.data.shift_y = 0
    for f in map(int, F):
        s.frame_set(f)
        p = rig.matrix_world @ rig.pose.bones['Shoulder.L'].head + Vector((0, 0, .1))
        for e in (-30, 0, 30):
            for a in range(0, 360, 30):
                q = Matrix.Rotation(radians(a), 3, 'Z') @ Matrix.Rotation(radians(90 - e), 3, 'X')
                W = q.to_4x4()
                W.translation = p + q.col[2] * 12
                shoot(f'{f:03d}_{e + 30:02d}_{a:03d}.png', W)
