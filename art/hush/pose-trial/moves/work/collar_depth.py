"""Depth of the tunic inside the scarf collar on each frame. -- OUT.npz frame ..."""
import sys, bpy, numpy as np
from mathutils.bvhtree import BVHTree
s=bpy.context.scene; a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; fr=list(map(int,a[1:]))
S,T='Scarf \u2022 bias folds','Tunic'
for o in s.objects:
    if o.type in('MESH','CURVE') and o.name not in(S,T): o.hide_viewport=True
t=s.objects[T]; print('TUNIC',len(t.data.vertices),[(m.name,m.type) for m in t.modifiers],t.data.shape_keys and [k.name for k in t.data.shape_keys.key_blocks]); c=s.objects[S]
print('SCARF',len(c.data.vertices),[(m.name,m.type) for m in c.modifiers],c.parent and c.parent.name,c.data.shape_keys and [k.name for k in c.data.shape_keys.key_blocks][:8])
def get(n):
    e=s.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); W=e.matrix_world
    v=[W@p.co for p in m.vertices]; f=[tuple(p.vertices) for p in m.polygons]; e.to_mesh_clear(); return v,f
D=[]
for f in fr:
    s.frame_set(f); a,fa=get(S); b,fb=get(T); A=BVHTree.FromPolygons(a,fa); B=BVHTree.FromPolygons(b,fb); o=A.overlap(B)
    ids={i for x in o for i in fb[x[1]]}; d=np.zeros(len(b))
    # inside test: ray parity along two directions
    from mathutils import Vector
    def inside(p):
        r=[]
        for q in(Vector((.31,.2,.93)),Vector((-.5,.7,-.5))):
            q.normalize(); n=0; x=p.copy()
            for _ in range(40):
                h=A.ray_cast(x,q)
                if h[0] is None: break
                n+=1; x=h[0]+q*1e-5
            r.append(n%2)
        return all(r)
    near=[i for i,v in enumerate(b) if v.z>2 and A.find_nearest(v,.12)[0] is not None]
    for i in near:
        if inside(b[i]): d[i]=A.find_nearest(b[i])[3]
    D.append(d); w=np.where(d>0)[0]
    print('DEPTH',f,'pairs',len(o),'verts inside',len(w),'deepest',d.max().round(4),'at',[round(x,2) for x in b[int(d.argmax())]])
np.savez(out,d=np.array(D),f=fr)
