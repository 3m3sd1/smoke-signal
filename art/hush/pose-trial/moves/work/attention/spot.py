import bpy
s=bpy.context.scene; s.frame_set(int(__import__('sys').argv[-1])); dg=bpy.context.evaluated_depsgraph_get()
from bpy_extras.object_utils import world_to_camera_view as wc
from mathutils import Vector
for o in s.objects:
    if o.type in('MESH','CURVE','SURFACE') and not o.hide_render:
        e=o.evaluated_get(dg); b=[wc(s,s.camera,e.matrix_world@Vector(c)) for c in e.bound_box]; x=[p.x*784 for p in b]; y=[(1-p.y)*896 for p in b]
        if max(x)-min(x)<120 and max(y)-min(y)<120 and 380<sum(x)/8<560 and 250<sum(y)/8<400: print('SPOT',o.name,round(sum(x)/8),round(sum(y)/8),round(max(x)-min(x)),round(max(y)-min(y)),[m.name for m in o.material_slots if m.material],o.parent and o.parent.name, [m.name for m in o.modifiers][:4])
