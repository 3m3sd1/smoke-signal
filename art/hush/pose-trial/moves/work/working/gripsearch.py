import re
import numpy as np
src=open('work/working/reachgrip.py',encoding='utf8').read()
exec(src[:src.index('for f in map')])
b.dent  # tilt 18 throughout
from random import Random
from mathutils.bvhtree import BVHTree
s.render.use_simplify=True; s.render.simplify_subdivision=0
BLOCK=('Pine hood','Face wrap','Scarf \u2022 bias folds')
for n in BLOCK: s.objects[n].hide_viewport=False
def tree(n,g):
    e=s.objects[n].evaluated_get(g); m=e.data; m.calc_loop_triangles(); w=e.matrix_world
    return BVHTree.FromPolygons([w@v.co for v in m.vertices],[tuple(t.vertices) for t in m.loop_triangles],all_triangles=True)
def room(trees,p):      # distance outside the nearest obstacle, negative inside
    out=9.
    for t in trees:
        h,n,_,d=t.find_nearest(p,.8)
        if h is not None: out=min(out,d if (p-h).dot(n)>0 else -d)
    return out
LOWEST=float(sys.argv[-2])
D=[]
for f in range(1,299,9):
    s.frame_set(f); arm={n+'.R':P[n+'.R'].matrix.copy() for n in('Shoulder','Elbow','Hand')}; arm['Torso']=P['Torso'].matrix.copy()
    D.append((f,br.matrix_world.translation.copy(),arm,P['Torso'].matrix@rest['Torso'].inverted(),[tree(n,bpy.context.evaluated_depsgraph_get()) for n in BLOCK]))
def cost(x,show=False):
    G0=Vector(x[:3]); h=x[3]; c=0; out=[]
    for f,T,arm,ch,tr in D:
        ax=(ch@G0-T).normalized(); B=Matrix.Translation(T)@ax.to_track_quat('Z','Y').to_matrix().to_4x4()
        H,k,w,sh,bd=attempt(arm,B,h,18.)
        c+=(sh*60)**2+max(0,w-30)**2/40+max(0,16-bd)/6+max(0,bd-75)/20+max(0,k['w'].x+.75)*10
        gap=min(min(room(tr,T+ax*z)-.09 for z in (1.5,1.72,1.94)),room(tr,H@Vector((-.08,.4,0)))-.30,room(tr,H@Vector((0,.05,0)))-.24)
        c+=(max(0,-gap)*25)**2+(max(0,LOWEST-k['w'].z)*12)**2
        out.append((f,round(w),round(sh,3),round(bd),'room',round(gap,2),'cap',round((T+ax*1.94).x,2),[round(v,2) for v in k['w']]))
    if show:
        for o in out[::3]: print('  ',o)
    return c/len(D)
R=Random(int(sys.argv[-1])); best=min(([R.uniform(-1.5,-.7),R.uniform(-1.5,-.8),R.uniform(2.1,2.7),R.uniform(1.0,1.5)] for _ in range(50)),key=cost); c=cost(best); w=.12
for i in range(200):
    n=[v+R.gauss(0,w) for v in best]; n[3]=min(1.5,max(.8,n[3])); d=cost(n)
    if d<c: best,c=n,d
    else: w=max(.01,w*.985)
print('BEST',round(c,3),[round(v,3) for v in best]); cost(best,True)
