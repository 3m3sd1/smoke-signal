"""Look at the right glove and the brush in the hand's own space, from six sides. blender -b SCENE -P glove.py -- OUT FRAME"""
import bpy, sys, numpy as np
from mathutils import Matrix, Vector
out, f = sys.argv[-2], int(sys.argv[-1])
s = bpy.context.scene; s.frame_set(f)
rig = s.objects['22 | Body rig']; P = rig.pose.bones
g = s.objects['Glove']
print('GLOVE', len(g.data.vertices), 'parent', g.parent and g.parent.name, g.parent_type, g.parent_bone, 'mods', [(m.name.encode('ascii','replace').decode(), m.type) for m in g.modifiers],
      'keys', [(k.name, round(k.value, 2)) for k in g.data.shape_keys.key_blocks] if g.data.shape_keys else None, 'groups', [v.name for v in g.vertex_groups])
print('BONES', [b.name for b in P if any(w in b.name.lower() for w in ('thumb', 'finger', 'mitt', 'grip', 'hand', 'wrist'))])
print('PROPS', [(b.name, k, b[k]) for b in P for k in b.keys() if b.name in ('Hand.R', 'Wrist FK.R', 'Hand.L') and not k.startswith('_')])
print('NEAR', [o.name.encode('ascii','replace').decode() for o in s.objects if o.type == 'MESH' and (P['Hand.R'].matrix.inverted() @ (o.matrix_world @ (sum((Vector(c) for c in o.bound_box), Vector()) / 8))).length < .4])
if 'grip' in out:
    sys.path.insert(0, '.')
    import brush_grip
    print('DENT', brush_grip.dent(s, rig)); g.data.shape_keys.key_blocks[-1].value = 1.
    H0 = P['Hand.R'].matrix.copy(); br = s.objects['Brush | Ink tip'].matrix_world
    height = 1.3
    want = brush_grip.hand_on(br, height, H0.to_quaternion() @ Vector((0, 1, 0)))
    s.objects['Brush | Ink tip'].animation_data_clear()
    s.objects['Brush | Ink tip'].matrix_world = H0 @ want.inverted() @ br
    bpy.context.view_layer.update()
H = P['Hand.R'].matrix
if 'grip' in out:       # look straight along the handle too, and measure the gap
    from mathutils.kdtree import KDTree
    dg = bpy.context.evaluated_depsgraph_get(); bi = s.objects['Brush | Ink tip'].matrix_world.inverted()
    def loc(n):
        e = s.objects[n].evaluated_get(dg); return np.array([bi @ e.matrix_world @ x.co for x in e.data.vertices])
    q = np.concatenate([loc(n) for n in ('Handle | Lacquer', 'Bound grip')]); rr = np.linalg.norm(q[:, :2], axis=1)
    print('HANDLE radius by height', [(round(h, 1), round(float(rr[abs(q[:, 2] - h) < .08].max()), 3)) for h in np.arange(.7, 1.9, .1) if (abs(q[:, 2] - h) < .08).any()])
    w = loc('Glove'); rw = np.linalg.norm(w[:, :2], axis=1); aw = np.degrees(np.arctan2(w[:, 1], w[:, 0])) // 30
    print('GLOVE nearest to handle axis, by direction', [round(float(rw[aw == k].min()), 3) if (aw == k).any() else None for k in range(-6, 6)], 'height', round(height, 2))
dg = bpy.context.evaluated_depsgraph_get()
def pts(n):
    e = s.objects[n].evaluated_get(dg); v = np.empty(len(e.data.vertices) * 3); e.data.vertices.foreach_get('co', v)
    m = np.array(H.inverted() @ e.matrix_world); return v.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
v = pts('Glove'); print('glove box', v.min(0).round(3), v.max(0).round(3))
b = H.inverted() @ s.objects['Brush | Ink tip'].matrix_world
print('brush axis in hand', [round(x, 3) for x in b.to_quaternion() @ Vector((0, 0, 1))], 'tip', [round(x, 3) for x in b.translation])
c = pts('Handle | Lacquer'); print('handle radius', round(float(np.ptp(pts('Bound grip') @ np.array((b.to_quaternion() @ Vector((1, 0, 0)))))/2), 3))
keep = {'Glove', 'Gauntlet', 'Handle | Lacquer', 'Bound grip', 'Cap | Pine', 'Tip | Wet ink', 'Hair | Tawny', 'Ferrule | Pine'}
for o in s.objects:
    if o.type in ('MESH', 'CURVE', 'GREASEPENCIL') and o.name not in keep: o.hide_render = True
r = s.render; r.engine = 'BLENDER_WORKBENCH'; r.film_transparent = False; r.use_freestyle = False; r.use_compositing = False; r.use_sequencer = False
s.display.shading.light = 'STUDIO'; s.display.shading.color_type = 'MATERIAL'; s.display.shading.show_cavity = True; s.display.shading.studio_light = 'Default'
r.resolution_x = r.resolution_y = 380; r.resolution_percentage = 100; r.image_settings.file_format = 'PNG'
cam = bpy.data.objects.new('look', bpy.data.cameras.new('look')); s.collection.objects.link(cam); cam.data.type = 'ORTHO'; cam.data.ortho_scale = .95; s.camera = cam
mid = Vector(((v.min(0) + v.max(0)) / 2).tolist())
ax = H.to_quaternion().inverted() @ s.objects['Brush | Ink tip'].matrix_world.to_quaternion() @ Vector((0, 0, 1))
for n, d, up in (('ax', tuple(ax), (0,1,0)), ('x+', (1,0,0), (0,1,0)), ('x-', (-1,0,0), (0,1,0)), ('z+', (0,0,1), (0,1,0)), ('z-', (0,0,-1), (0,1,0)), ('y+', (0,1,0), (0,0,1)), ('y-', (0,-1,0), (0,0,1))):
    d, up = Vector(d), Vector(up); up = (up - up.dot(d) * d).normalized(); x = up.cross(d)
    cam.matrix_world = H @ Matrix.Translation(mid + d * 3) @ Matrix((x, up, d)).transposed().to_4x4()
    r.filepath = f'{out}-{n}.png'; bpy.ops.render.render(write_still=True)
