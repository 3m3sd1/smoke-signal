import sys,bpy,numpy as np
from mathutils.bvhtree import BVHTree
sys.path.insert(0,'C:/Source/smoke-signal/art/hush/pose-trial/moves'); sys.dont_write_bytecode=True
import collar_clearance; s=bpy.context.scene
if 'raw' not in sys.argv: collar_clearance.install(s)
t=s.objects['Tunic']; s.frame_set(142)
def get(n):
    e=s.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); W=e.matrix_world
    v=[W@p.co for p in m.vertices]; f=[tuple(p.vertices) for p in m.polygons]; e.to_mesh_clear(); return v,f
for hide in((),('Lining','Soft hem')):
    for m in t.modifiers: m.show_viewport=m.name not in hide
    bpy.context.view_layer.update(); a,fa=get('Scarf \u2022 bias folds'); b,fb=get('Tunic'); A=BVHTree.FromPolygons(a,fa); o=A.overlap(BVHTree.FromPolygons(b,fb))
    c=np.array([np.mean([b[i][:] for i in fb[x[1]]],0) for x in o]) if o else np.zeros((0,3))
    print('PAIRS without',hide,len(o),c.min(0).round(2) if len(c) else '',c.max(0).round(2) if len(c) else '')
    if len(c):
        ids={i for x in o for i in fb[x[1]]}; sd=[]
        for i in ids:
            q,n,_,d=A.find_nearest(b[i]); sd.append((b[i]-q).dot(n))
        print('  signed distance of those corners',np.percentile(sd,[0,25,50,75,100]).round(3),'edge length',round(np.mean([(b[f[0]]-b[f[1]]).length for f in (fb[x[1]] for x in o)]),3))
for v in('Lining',): print('LINING',t.modifiers[v].thickness,t.modifiers[v].offset)
