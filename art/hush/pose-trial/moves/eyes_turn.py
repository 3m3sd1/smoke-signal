"""Eye check around the head. The camera circles a neutral Hush, so the view-dependent shapes run. Saves pictures only.
-b --factory-startup --disable-autoexec ../../Hush-22.blend -P eyes_turn.py -- OUT old|new ELEVATION yaw,yaw,... slider=value[+slider=value] ..."""
from math import radians, sin, cos
from pathlib import Path
import sys
import bpy
from mathutils import Matrix, Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
out, kind, elevation, yaws, *poses = sys.argv[sys.argv.index('--') + 1:]
s = bpy.context.scene; r = s.render; cam = s.camera
head = s.objects['22 | Body rig'].pose.bones['Head']
if kind == 'new':
    import kling_eyes
    kling_eyes.install(s)
r.engine = 'BLENDER_WORKBENCH'
r.use_freestyle = r.use_compositing = r.use_sequencer = False
r.resolution_x, r.resolution_y, r.resolution_percentage = 260, 200, 100
s.display.shading.light = 'FLAT'; s.display.shading.color_type = 'MATERIAL'
r.film_transparent = True
cam.animation_data_clear()
for c in list(cam.constraints): cam.constraints.remove(c)
cam.parent = None
cam.data.shift_x = cam.data.shift_y = 0
cam.data.type, cam.data.ortho_scale = 'ORTHO', 3.4
pivot = s.objects['Head pivot']
view = bpy.data.objects['22 | View correction']
sliders = ('Blink', 'Squint', 'Happy', 'Concerned', 'Sleepy', 'Surprise', 'Gaze X', 'Gaze Y')
a = head.id_data.animation_data
if a: a.action = None
eyes = [s.objects[n] for n in ('Calm eye', 'Calm eye.001')]
for pose in poses:
    for k in sliders: head[k] = 0.
    for kv in pose.split('+'):
        if '=' in kv:
            k, v = kv.split('='); head[k.replace('_', ' ')] = float(v)
    head.id_data.update_tag(); s.frame_set(s.frame_current)
    base = pivot.matrix_world.to_3x3().normalized()
    centre = eyes[0].matrix_world @ Vector((0, -.6, 3.98))
    for y in map(float, yaws.split(',')):
        e = radians(float(elevation))
        d = base @ Vector((sin(radians(y)) * cos(e), -cos(radians(y)) * cos(e), sin(e)))
        up = base @ Vector((0, 0, 1)); x = up.cross(d).normalized(); z = d.cross(x)
        cam.matrix_world = Matrix((x, z, d)).transposed().to_4x4()
        cam.location = centre + d * 12
        bpy.context.view_layer.update(); s.frame_set(s.frame_current)
        r.filepath = str(Path(out).resolve() / f'{kind}_{pose.replace("=", "")}_{elevation}_{int(y):+04d}.png')
        bpy.ops.render.render(write_still=True)
        print('TURN', kind, pose, y, 'view', round(view['yaw'], 1), 'strength', round(view['view_strength'], 2))
