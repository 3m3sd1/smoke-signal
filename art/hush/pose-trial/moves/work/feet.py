import sys,bpy,numpy as np
s=bpy.context.scene; P=s.objects['22 | Body rig']; print('BONES',[b.name for b in P.pose.bones if any(w in b.name for w in('Foot','Boot','Toe','Heel','Shin'))])
print('BOOTS',[o.name for o in s.objects if any(w in o.name for w in('Boot','boot','Sole','sole'))])
for o in s.objects:
    if o.type in('MESH','CURVE') and not any(w in o.name for w in('Boot','boot','Sole','sole')): o.hide_viewport=True
B=[o for o in s.objects if o.type=='MESH' and any(w in o.name for w in('Boot','boot','Sole','sole'))]; R=[]
for f in range(s.frame_start,s.frame_end+1):
    s.frame_set(f); d=bpy.context.evaluated_depsgraph_get(); r=[]
    for o in B:
        e=o.evaluated_get(d); m=e.to_mesh(); r.append(min((e.matrix_world@v.co).z for v in m.vertices)); e.to_mesh_clear()
    R.append(r)
R=np.array(R); np.save('C:/Source/smoke-signal/art/hush/pose-trial/moves/work/feet.npy',R); print('LOW',R[0].round(3)); print('RISE',[(s.frame_start+i,x) for i,x in enumerate((R-R[0]).round(3).tolist()) if max(map(abs,x))>.01][:80])
