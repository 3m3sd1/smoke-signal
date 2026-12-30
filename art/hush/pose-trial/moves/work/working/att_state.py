"""Everything animated in a scene, frame by frame: blender -b SCENE -P att_state.py -- OUT.pickle first last"""
import hashlib, pickle, sys
import bpy
import numpy as np
out, a, b = sys.argv[sys.argv.index('--') + 1:]
s = bpy.context.scene
for o in s.objects:
    if o.type in ('MESH', 'CURVE', 'GREASEPENCIL'):
        o.hide_viewport = True
rig = s.objects['22 | Body rig']
R = {}
for f in range(int(a), int(b) + 1):
    s.frame_set(f)
    r = {}
    for o in s.objects:
        r['obj', o.name] = [x for row in o.matrix_world for x in row] + [float(o.hide_render)]
        k = getattr(o.data, 'shape_keys', None) if o.data else None
        if k:
            r['eval', o.name] = [k.eval_time] if not k.use_relative else [0]
            for i, c in enumerate(k.key_blocks):
                if k.use_relative:
                    r['key', o.name, c.name] = [c.value]
        for m in o.modifiers:
            for p in ('strength', 'factor', 'offset'):
                if hasattr(m, p) and isinstance(getattr(m, p), float):
                    r['mod', o.name, m.name, p] = [getattr(m, p)]
    for p in rig.pose.bones:
        r['bone', p.name] = [x for row in p.matrix for x in row]
        for n, v in p.items():
            if isinstance(v, (int, float)):
                r['prop', p.name, n] = [float(v)]
    R[f] = r
shape = {}
for o in s.objects:                      # baked shapes: the points each frame uses
    k = getattr(o.data, 'shape_keys', None) if o.data else None
    if k:
        for c in k.key_blocks:
            v = np.empty(len(c.data) * 3)
            c.data.foreach_get('co', v)
            shape[o.name, c.name] = (round(c.frame, 2), hashlib.md5(np.round(v, 5).tobytes()).hexdigest()[:8], v.reshape(-1, 3).mean(0).round(4).tolist())
fc = {}
for x in list(s.objects) + list(bpy.data.shape_keys) + list(bpy.data.materials) + list(bpy.data.node_groups):
    ad = getattr(x, 'animation_data', None)
    if ad and ad.action:
        fc[type(x).__name__, x.name] = sorted({c.data_path for c in ad.action.fcurves if 'pose.bones' not in c.data_path or '["' in c.data_path.split(']', 1)[1]})
    if ad and ad.drivers:
        fc['driven', type(x).__name__, x.name] = [d.data_path for d in ad.drivers]
pickle.dump(dict(frames=R, shape=shape, fc=fc), open(out, 'wb'))
print('STATE', out[-22:], len(R))
