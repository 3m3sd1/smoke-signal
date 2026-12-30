import bpy,numpy as np
s=bpy.context.scene; P=s.objects['22 | Body rig']; a=P.animation_data.action
print('Q',s.frame_start,s.frame_end,[m.name for m in s.objects['Tunic'].modifiers])
for k in ('Blink','Squint','Happy','Concerned','Sleepy','Surprise','Gaze X','Gaze Y'):
    c=a.fcurves.find(f'pose.bones["Head"]["{k}"]')
    v=[round(c.evaluate(f),2) for f in range(s.frame_start,s.frame_end+1)] if c else P.pose.bones['Head'][k]
    print('K',k,v if not c or len(set(v))>1 else v[0])
for n in('Calm eye',):
    o=s.objects[n]; A=o.animation_data.action; print('E',o.scale[:],A and [(c.data_path,c.array_index,[round(c.evaluate(f),2) for f in range(s.frame_start,s.frame_end+1)]) for c in A.fcurves])
