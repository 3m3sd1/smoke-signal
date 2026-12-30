"""Copy one version 2 scene with the buckle raised off the strap. Nothing else changes.

blender -b --factory-startup --disable-autoexec ../timing-02/ROUTE-context.blend --python-exit-code 1 -P build.py -- ROUTE
"""
from pathlib import Path
import sys

import bpy
import numpy as np

OUT = Path(__file__).resolve().parent
RAISE = .012                                     # scene units; .010 clears the strap from the camera, .015 lifts the buckle off it
route = sys.argv[sys.argv.index('--') + 1]
scene = bpy.context.scene
buckle = scene.objects['Buckle']
to_local = buckle.matrix_world.to_3x3().inverted()
scale = np.mean([to_local.col[i].length for i in range(3)])
blocks = buckle.data.shape_keys.key_blocks
normals = []
for block in blocks:
    p = np.array([x.co for x in block.data])
    n = np.linalg.svd(p - p.mean(0), full_matrices=False)[2][2]
    n *= -np.sign(n[1])                          # local -Y faces out of the chest
    normals.append(n)
    for x, q in zip(block.data, p + n * RAISE * scale):
        x.co = q
    # Bezier handles, when present, travel with their points.
    if hasattr(block.data[0], 'handle_left'):
        for x in block.data:
            x.handle_left = np.array(x.handle_left) + n * RAISE * scale
            x.handle_right = np.array(x.handle_right) + n * RAISE * scale
normals = np.array(normals)
steps = np.degrees(np.arccos(np.clip((normals[1:] * normals[:-1]).sum(1), -1, 1)))
print('SAVED', route, len(blocks), 'shapes; local scale %.3f; least outward %.2f; largest direction step %.2f degrees' % (scale, -normals[:, 1].max(), steps.max()), flush=True)
out = OUT / f'{route}-context.blend'
assert not out.exists()
bpy.ops.wm.save_as_mainfile(filepath=str(out), copy=True, compress=True)
