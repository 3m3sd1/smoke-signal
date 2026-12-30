import bpy
s=bpy.context.scene; P=s.objects['22 | Body rig']
print('R',bpy.data.filepath[-40:],s.frame_start,s.frame_end,P.animation_data.action.name,P.animation_data.action.frame_range[:],len(P.animation_data.action.fcurves))
for o in s.objects:
    a=o.animation_data and o.animation_data.action
    if a and o is not P: print('  R',o.name,a.name,a.frame_range[:])
    k=getattr(o.data,'shape_keys',None)
    if k and k.animation_data and k.animation_data.action: print('  RK',o.name,len(k.key_blocks),k.animation_data.action.frame_range[:],k.key_blocks[1].name,k.key_blocks[-1].name)
