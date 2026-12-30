"""Stills of a saved scene with the new happy eye, for the user to judge. Not a take: nothing is saved. -b SCENE -P eye_still.py -- OUT frame ..."""
from pathlib import Path
import shutil, sys, time
import bpy
import numpy as np
sys.dont_write_bytecode = True
M = Path(__file__).resolve().parents[1]; HUSH = M.parents[1]
sys.path[:0] = [str(M), str(HUSH)]
out, *fr = sys.argv[sys.argv.index('--') + 1:]
job, out, FR, q, T0 = 'landed', M / 'work' / out, list(map(int, fr)), {}, time.time()
import kling_eyes
kling_eyes.install(bpy.context.scene)
sc = bpy.context.scene; head = next(o for o in sc.objects if o.type == 'ARMATURE' and 'Head' in o.pose.bones and 'Happy' in o.pose.bones['Head']).pose.bones['Head']
for f in FR:
    sc.frame_set(f); smile = head['Happy'] > .5
    if not smile:  # round open eye, as at the top of the raise
        for k, v in {'Squint': 0, 'Blink': 0, 'Surprise': 1}.items():
            head[k] = float(v); head.keyframe_insert(f'["{k}"]', frame=f)
    x, z = (1, 1) if smile else (1.16, 1.38)
    for n in ('Calm eye', 'Calm eye.001'):
        o = sc.objects[n]; o.scale, o.location = (1, 1, 1), (0, 0, 0)
        o.keyframe_insert('scale', frame=f); o.keyframe_insert('location', frame=f); sc.frame_set(f)
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); v = np.array([p.co for p in e.to_mesh().vertices]); e.to_mesh_clear()
        c = (v.min(0) + v.max(0)) / 2
        o.scale, o.location = (x, 1, z), (c[0] * (1 - x), -.06 * max(x - 1, z - 1), c[2] * (1 - z))
        o.keyframe_insert('scale', frame=f); o.keyframe_insert('location', frame=f)
source = (HUSH / 'layers/ink/desk_render.py').read_text(encoding='utf8')
exec(compile(source[source.index('s = bpy.context.scene; r ='):], 'desk_render', 'exec'))
