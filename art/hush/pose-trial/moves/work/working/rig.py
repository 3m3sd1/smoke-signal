import bpy
s=bpy.context.scene; r=s.objects['22 | Body rig']
s.frame_set(61)
for b in r.pose.bones:
    print('B',b.name,'<',getattr(b.parent,'name',None),[round(x,2) for x in b.bone.head_local],b.rotation_mode,[(c.type,getattr(c,'subtarget',''),round(c.influence,2)) for c in b.constraints],{k:v for k,v in b.items() if isinstance(v,(int,float))} if b.name!='Head' else '')
paths={}
for c in r.animation_data.action.fcurves: paths.setdefault(c.data_path,0)
print('KEYED',[p for p in paths])
for n in ('Walnut writing surface','Ink pot','Tunic','Satchel'):
    o=s.objects[n]; m=[o.matrix_world@__import__('mathutils').Vector(c) for c in o.bound_box]; print('BOX',n,[(round(min(v[i] for v in m),2),round(max(v[i] for v in m),2)) for i in range(3)])
