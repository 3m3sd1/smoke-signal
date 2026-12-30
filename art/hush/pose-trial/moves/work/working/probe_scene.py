"""Which things are animated in a scene, for overlay.py. blender -b SCENE -P probe_scene.py -- OUT.txt"""
import bpy, sys
out = open(sys.argv[-1], 'w', encoding='utf8')
s = bpy.context.scene
print('FRAMES', s.frame_start, s.frame_end, file=out)
def acts(idb, tag):
    ad = getattr(idb, 'animation_data', None)
    if not ad: return
    if ad.action:
        d = {}
        for c in ad.action.fcurves:
            k = [p.co[0] for p in c.keyframe_points]
            d.setdefault(c.data_path, [min(k), max(k), len(k)])
        for p, v in sorted(d.items()): print(tag, 'CURVE', p, *map(int, v), file=out)
    for c in ad.drivers: print(tag, 'DRIVER', c.data_path, c.array_index, c.driver.expression[:60], [ (t.id.name if t.id else '', t.data_path[:50], t.bone_target) for v in c.driver.variables for t in v.targets][:3], file=out)
for o in s.objects:
    acts(o, o.name)
    if o.data:
        acts(o.data, o.name + ' DATA')
        sk = getattr(o.data, 'shape_keys', None)
        if sk:
            print(o.name, 'KEYS', len(sk.key_blocks), 'relative', sk.use_relative, [k.name for k in sk.key_blocks][:4], file=out)
            acts(sk, o.name + ' SHAPE')
    for m in o.material_slots:
        if m.material: acts(m.material, 'MAT ' + m.material.name); acts(m.material.node_tree, 'NODES ' + m.material.name)
acts(s, 'SCENE')
out.close()
