import bpy
s=bpy.context.scene; P=s.objects['22 | Body rig']; h=P.pose.bones['Head']; a=P.animation_data.action
print('Q',bpy.data.filepath,s.frame_start,s.frame_end,s.render.fps,a and a.name, a and a.frame_range[:])
for k in ('Blink','Squint','Happy','Concerned','Sleepy','Surprise','Gaze X','Gaze Y'):
    c=a.fcurves.find(f'pose.bones["Head"]["{k}"]') if a else None
    if c: print('K',k,len(c.keyframe_points),[(round(p.co.x),round(p.co.y,2)) for p in c.keyframe_points if abs(p.co.y)>.02][:60],[m.type for m in c.modifiers])
for n in('Calm eye','Calm eye.001'):
    o=s.objects[n]; print('E',n,o.scale[:],o.animation_data.action and o.animation_data.action.name)
