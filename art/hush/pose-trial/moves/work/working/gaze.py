import bpy,sys
from pathlib import Path
s=bpy.context.scene; h=s.objects['22 | Body rig'].pose.bones['Head']; c=s.objects['22 | Body rig'].animation_data.action.fcurves
print('RANGE',h.id_properties_ui('Gaze Y').as_dict())
for p in ('Gaze Y',):
    k=c.find(f'pose.bones["Head"]["{p}"]'); s.frame_set(45); print('GAZE',k.evaluate(45)); c.remove(k)
F=sys.argv[sys.argv.index('--')+1:]; base=F[0]
for n,g,q in (('a',-1,0),('b',-1.8,0),('c',-1,.35)):
    for p,v in (('Gaze Y',g),('Squint',q)): h[p]=v
    s.objects['22 | Body rig'].update_tag()
    sys.argv=['x','--',base+n,'45']; exec(open('work/working/still.py').read())
