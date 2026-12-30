import sys,bpy
from mathutils import Vector,Matrix
from math import radians
a=sys.argv[sys.argv.index('--')+1:]; out,fix,f=a[0],a[1]=='1',int(a[2])
s=bpy.context.scene
if fix:
    sys.path.insert(0,'C:/Source/smoke-signal/art/hush/pose-trial/moves'); sys.dont_write_bytecode=True
    import collar_clearance; collar_clearance.install(s)
r=s.render; r.engine='BLENDER_WORKBENCH'; r.use_freestyle=r.use_compositing=r.use_sequencer=False; r.resolution_x=r.resolution_y=300; r.resolution_percentage=100; r.film_transparent=True
s.display.shading.light='STUDIO'; s.display.shading.color_type='MATERIAL'; c=s.camera; s.frame_set(f); M=c.matrix_world.copy()
o=s.objects['Scarf \u2022 bias folds']; p=sum((o.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world@Vector(b) for b in o.bound_box),Vector())/8
c.animation_data_clear(); c.parent=None; c.data.ortho_scale=2.6; c.data.shift_x=c.data.shift_y=0
for y in(0,60,120,180,-60):
    R=Matrix.Rotation(radians(y),3,'Z')@M.to_3x3(); W=R.to_4x4(); W.translation=p+R.col[2]*12; c.matrix_world=W
    r.filepath=f'{out}/{f}_{int(fix)}_{y}.png'; bpy.ops.render.render(write_still=True)
