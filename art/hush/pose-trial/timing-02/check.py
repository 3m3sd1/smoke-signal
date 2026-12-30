"""Measure one saved scene: hand path, joint speed, belt fit, and geometry at the key frames.

blender -b --factory-startup --disable-autoexec scene.blend -P check.py -- out.pkl
"""
from math import degrees
from pathlib import Path
import pickle
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils.bvhtree import BVHTree
import numpy as np

out = Path(sys.argv[sys.argv.index('--') + 1])
s = bpy.context.scene
rig = s.objects['22 | Body rig']
W, H = 392, 448                                  # half-size portrait; 98 px left of it in the 588 view
data = {}
KEY = {61, 119, 120, 134, 139, 145, 148, 162, 163, 251}


def mesh(name, graph):
    e = s.objects[name].evaluated_get(graph)
    m = e.to_mesh()
    m.calc_loop_triangles()
    v = [e.matrix_world @ x.co for x in m.vertices]
    t = [tuple(x.vertices) for x in m.loop_triangles]
    e.to_mesh_clear()
    return v, t


for f in range(s.frame_start, s.frame_end + 1):
    s.frame_set(f)
    g = bpy.context.evaluated_depsgraph_get()
    b = rig.evaluated_get(g).pose.bones
    M = {n.name: np.array(n.matrix) for n in b}
    p = world_to_camera_view(s, s.camera, rig.matrix_world @ b['Hand.L'].tail)
    strap, buckle = mesh('Crossbody • front', g), mesh('Buckle', g)
    tree = BVHTree.FromPolygons(*strap)
    gap = max(tree.find_nearest(v)[3] for v in buckle[0])
    row = {'bones': M, 'hand': (98 + p.x * W, (1 - p.y) * H), 'gap': gap}
    if f in KEY:
        row['mesh'] = {}
        for o in s.objects:
            if o.type in ('MESH', 'CURVE') and not o.hide_render:
                e = o.evaluated_get(g); m = e.to_mesh()
                a = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', a)
                mw = np.array(e.matrix_world); row['mesh'][o.name] = a.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
                e.to_mesh_clear()
    data[f] = row
pickle.dump(data, out.open('wb'))
print('CHECKED', out.name, len(data), flush=True)
