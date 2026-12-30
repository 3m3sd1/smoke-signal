"""Where the scarf collar passes into the tunic. -b SCENE -P collar.py -- frame ..."""
import sys, bpy, numpy as np
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view as wc
s=bpy.context.scene; fr=list(map(int,sys.argv[sys.argv.index('--')+1:]))
S='Scarf \u2022 bias folds'
print('OBJ',[o.name for o in s.objects if any(w in o.name for w in('Scarf','Tunic','Torso','ollar'))])
T='Torso' if 'Torso' in s.objects else 'Tunic'
def get(n):
    e=s.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); W=e.matrix_world
    v=[W@p.co for p in m.vertices]; f=[tuple(p.vertices) for p in m.polygons]; e.to_mesh_clear(); return v,f
for f in fr:
    s.frame_set(f); a,fa=get(S); b,fb=get(T); A,B=BVHTree.FromPolygons(a,fa),BVHTree.FromPolygons(b,fb)
    o=A.overlap(B); 
    if not o: print('COLLAR',f,'no overlap',T); continue
    c=np.array([np.mean([a[i][:] for i in fa[p]],0) for p in {x[0] for x in o}])
    # tunic points above the scarf surface along the outward direction = poking through
    poke=[]; cam=s.camera.matrix_world.to_3x3().col[2]; r=max((x-s.camera.location).length for x in a)
    for v in b:
        q,n,i,d=A.find_nearest(v,.15)
        if q is None: continue
        depth=(v-q).dot(n)
        poke.append((depth,d))
    vis=0
    for x in {y[1] for y in o}:
        m=sum((b[i] for i in fb[x]),b[0]*0)/len(fb[x]); h=B.ray_cast(m+cam*5,-cam,4.98); k=A.ray_cast(m+cam*5,-cam,4.98)
        vis+= (h[0] is None or h[3]>4.9) and k[0] is None
    uv=np.array([wc(s,s.camera,__import__('mathutils').Vector(p))[:2] for p in c])
    print('COLLAR',f,T,'scarf faces',len({x[0] for x in o}),'of',len(fa),'tunic faces',len({x[1] for x in o}),'of',len(fb),'xyz',c.min(0).round(2),c.max(0).round(2),'pixels',(uv.min(0)*(392,448)).round(),(uv.max(0)*(392,448)).round(),'facing camera uncovered',vis)
