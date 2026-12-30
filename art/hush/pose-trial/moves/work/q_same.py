"""Bones, moving objects and eyelids of one scene, to compare Quiet copies. -- OUT.npz first last"""
import sys, bpy, numpy as np
out,a,b=sys.argv[-3:]; s=bpy.context.scene; P=s.objects['22 | Body rig'].pose.bones; R=[];E=[]
for o in s.objects:
    if o.type in('MESH','CURVE') and o.name not in('Calm eye','Calm eye.001','Face opening'): o.hide_viewport=True
names=sorted(p.name for p in P)
for f in range(int(a),int(b)+1):
    s.frame_set(f); R.append([np.array(P[n].matrix) for n in names]); W=s.objects['Face opening'].matrix_world; r=[]
    d=bpy.context.evaluated_depsgraph_get()
    from bpy_extras.object_utils import world_to_camera_view as wc
    for n in('Calm eye','Calm eye.001'):
        e=s.objects[n].evaluated_get(d); m=e.to_mesh(); v=np.array([wc(s,s.camera,e.matrix_world@p.co)[:2] for p in m.vertices])*(392,448); e.to_mesh_clear(); r.append([*v.min(0),*v.max(0)])
    E.append(r)
np.savez(out,bones=np.array(R),eyes=np.array(E),names=names)
