import bpy, sys
def state(f):
    s = bpy.context.scene; s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); out = {}
    for o in s.objects:
        if o.hide_render: continue
        e = o.evaluated_get(dg); v = [x for r in e.matrix_world for x in r]
        if o.pose: v += [x for p in e.pose.bones for r in p.matrix for x in r]
        if o.type == 'MESH' and len(o.data.vertices) < 60000:
            m = e.data; v += [x for i in range(0, len(m.vertices), max(1, len(m.vertices) // 40)) for x in m.vertices[i].co]
        out[o.name] = v
    return out
F = (298, 299, 305, 315)
bpy.ops.wm.open_mainfile(filepath='nod-060.blend'); A = [state((f - 1) % 298 + 1) for f in F]; print('RANGE', bpy.context.scene.frame_start, bpy.context.scene.frame_end)
bpy.ops.wm.open_mainfile(filepath='route/nod-060.blend'); print('RANGE', bpy.context.scene.frame_start, bpy.context.scene.frame_end)
for f, a in zip(F, A):
    b = state(f); d = {n: max((abs(x - y) for x, y in zip(a[n], b[n])), default=0) if len(a[n]) == len(b[n]) else 'len' for n in a}
    print('NOD', f, sorted(((ascii(n), v) for n, v in d.items() if v == 'len' or v > 1e-5), key=lambda x: str(x[1]))[-6:])
