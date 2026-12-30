"""Copies of the laid-over scenes that run over the move only (route/NAME.blend), carrying on past frame 298 where the loop wraps.
blender -b --factory-startup --disable-autoexec -P route_cut.py -- NAME ..."""
import bpy, sys
from pathlib import Path
W = Path(__file__).resolve().parent; (W / 'route').mkdir(exist_ok=True)
SPAN = {'quiet-attention': 43, 'quiet-landed': 100, 'attention-quiet': 35}
for n in sys.argv[sys.argv.index('--') + 1:]:
    base = n.endswith('+quiet'); n = n.removesuffix('+quiet')          # plain Quiet over the same frames, to compare with
    src, dst = W.parent / 'shine/quiet.blend' if base else W / f'{n}.blend', W / f'route/{n}{"-quiet" if base else ""}.blend'
    if dst.exists() and dst.stat().st_mtime > src.stat().st_mtime: continue
    bpy.ops.wm.open_mainfile(filepath=str(src)); s = bpy.context.scene
    route, start = n[:-4], int(n[-3:]); a, b = start + 1, start + SPAN[route]
    def state():
        dg = bpy.context.evaluated_depsgraph_get(); out = []
        for o in s.objects:
            e = o.evaluated_get(dg); out += [x for r in e.matrix_world for x in r]
            if o.pose: out += [x for p in e.pose.bones for r in p.matrix for x in r]
            if o.type == 'MESH' and len(o.data.vertices) < 60000 and not o.hide_render: 
                m = e.data; k = max(1, len(m.vertices) // 40); out += [x for i in range(0, len(m.vertices), k) for x in m.vertices[i].co]
        return out
    probe = [f for f in (299, (299 + b) // 2, b) if 299 <= f <= b]
    want = []
    for f in probe: s.frame_set(f - 298); want.append(state())
    if b > 298:
        for d in (*bpy.data.shape_keys, *bpy.data.objects):          # the scarf tails follow the frame number, only up to 299
            for f in d.animation_data.drivers if d.animation_data else ():
                old = '10*(frame-(0)) if enabled >= 0.5 and 0 <= frame <= 299 else 0'
                if 'frame' in f.driver.expression:
                    assert f.driver.expression == old, f.driver.expression
                    f.driver.expression = '(10*frame if frame <= 298 else 10*(frame-298)) if enabled >= 0.5 else 0'
        for act in bpy.data.actions:
            for c in act.fcurves:
                assert not c.modifiers, c.data_path
                v = [c.evaluate(f - 298) for f in range(299, b + 1)]
                if len(c.keyframe_points) < 2 or max(abs(x - c.evaluate(298)) for x in v) < 1e-9: continue
                last = c.keyframe_points[-1]; last.interpolation = 'LINEAR'
                k0 = len(c.keyframe_points); c.keyframe_points.add(len(v))
                for i, x in enumerate(v): p = c.keyframe_points[k0 + i]; p.co = (299 + i, x); p.interpolation = 'LINEAR'
                c.update()
    worst = 0.
    for f, w in zip(probe, want): s.frame_set(f); worst = max(worst, max(abs(x - y) for x, y in zip(state(), w)))
    s.frame_start, s.frame_end = a, b; s.frame_set(a)
    bpy.ops.wm.save_as_mainfile(filepath=str(dst), copy=True)
    print('ROUTE', n, a, b, 'beyond 298 differs by', round(worst, 6), flush=True)
