import bpy
s=bpy.context.scene
print('CAM',s.camera.name,s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage,s.render.fps)
print('OBJ',[o.name for o in s.objects if o.type=='MESH' and any(k in o.name.lower() for k in('hood','glove','mitt','hand','cuff','eye'))])
print('BONES',[b.name for b in s.objects['22 | Body rig'].pose.bones])
