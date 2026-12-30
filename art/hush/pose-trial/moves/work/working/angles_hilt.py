import bpy,sys
from mathutils.bvhtree import BVHTree
s=bpy.context.scene; s.render.use_simplify=True; s.render.simplify_subdivision=1; n=sys.argv[-1]; a=s.frame_start; r=[]
a=int(n[-3:])+1; last={'nod':238,'wake':171}.get(n[:-4],{'quiet-landed':100,'quiet-attention':43,'attention-quiet':35}.get(n[:-4],55))
cam=s.camera; seen=0
for f in range(a,a+last):
    s.frame_set(f); g=bpy.context.evaluated_depsgraph_get(); T={}
    for k in ('Pine hood','Wrap','Tip'):
        o=s.objects[k]; e=o.evaluated_get(g); m=e.to_mesh(); v=[e.matrix_world@x.co for x in m.vertices]; T[k]=(v,BVHTree.FromPolygons(v,[p.vertices[:] for p in m.polygons])); e.to_mesh_clear()
    d=0
    for k in ('Wrap','Tip'):
        if T[k][1].overlap(T['Pine hood'][1]):
            for q in T[k][0]:
                c,nn,_,dist=T['Pine hood'][1].find_nearest(q)
                if (q-c).dot(nn)<0: d=max(d,dist)
    if d>.005: r.append((f-a,round(d,2)))
print('HILT',n,len(r),'frames',(r[0][0],r[-1][0],'deepest',max(x[1] for x in r)) if r else '')
