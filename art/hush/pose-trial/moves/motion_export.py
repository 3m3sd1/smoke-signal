"""Exact screen path of fists, head and hips on every frame, in 588 x 448 clip pixels. Reads the scene, saves nothing to it.
blender -b --factory-startup --disable-autoexec SCENE.blend --python-exit-code 1 -P motion_export.py -- OUT.json FIRST LAST
"""
from pathlib import Path
import json
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view as view
import numpy as np

out, first, last = sys.argv[sys.argv.index('--') + 1:]
s = bpy.context.scene
s.render.use_simplify = True
s.render.simplify_subdivision = 0
rig = s.objects['22 | Body rig']
data = {'first': int(first), 'fps': s.render.fps, 'fist': [], 'other': [], 'head': [], 'hips': []}


def pixel(p):
    v = view(s, s.camera, p)
    return [98 + v.x * 392, (1 - v.y) * 448]


def points(name, g):
    e = s.objects[name].evaluated_get(g)
    m = e.to_mesh()
    p = np.array([pixel(e.matrix_world @ v.co) for v in m.vertices])
    e.to_mesh_clear()
    return p


for f in range(int(first), int(last) + 1):
    s.frame_set(f)
    g = bpy.context.evaluated_depsgraph_get()
    for key, name in (('fist', 'Glove.001'), ('other', 'Glove')):
        p = points(name, g)
        data[key].append(((p.min(0) + p.max(0)) / 2).round(2).tolist())
    p = points('Pine hood', g)
    data['head'].append([round(float((p[:, 0].min() + p[:, 0].max()) / 2), 2), round(float(p[:, 1].min()), 2)])
    data['hips'].append(np.round(pixel(rig.matrix_world @ rig.pose.bones['Pelvis'].head), 2).tolist())
Path(out).write_text(json.dumps(data))
print('EXPORTED', len(data['fist']), 'frames')
