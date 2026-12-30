import bpy, sys, numpy as np
sys.path.insert(0, '.')
import brush_grip as b
s=bpy.context.scene; v,_=b.in_hand(s,s.objects['22 | Body rig'])
print('BOX',v.min(0).round(2),v.max(0).round(2))
# outline of the gap: slices across z
for z in (-.16,-.1,-.04,.02,.08):
    p=v[abs(v[:,2]-z)<.02]
    print('SLICE z',z)
    for y in np.arange(.62,.18,-.04):
        q=np.sort(p[abs(p[:,1]-y)<.02][:,0]); 
        print('  y %.2f'%y, ' '.join(sorted({f'{x:.2f}' for x in q},key=float)))
