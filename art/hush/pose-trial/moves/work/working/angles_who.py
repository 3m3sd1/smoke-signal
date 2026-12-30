import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=bpy.context.scene; s.render.use_simplify=True; s.render.simplify_subdivision=1
S=('Sheath','Bound grip','Brass end','Cap trim','Tip','Wrap','Prop ')
for f in (*range(103,125),):
    s.frame_set(f); g=bpy.context.evaluated_depsgraph_get(); T={}
    for o in s.objects:
        if o.type=='MESH' and not o.hide_render and o.visible_get() and (o.name.startswith(S) or o.name in('Glove','Glove.001','Pine hood','Tunic') or o.name.startswith('Hood ')):
            e=o.evaluated_get(g); m=e.to_mesh(); v=[e.matrix_world@x.co for x in m.vertices]; T[o.name]=(o,v,BVHTree.FromPolygons(v,[p.vertices[:] for p in m.polygons])); e.to_mesh_clear()
    r=[]
    for a,(o,v,t) in T.items():
        for b in ('Glove','Glove.001','Pine hood'):
            if a!=b and b in T and not a.startswith(('Glove','Hood')) :
                H=t.overlap(T[b][2])
                if H:
                    d=0
                    for q in v:
                        c,nn,_,dist=T[b][2].find_nearest(q)
                        if (q-c).dot(nn)<0: d=max(d,dist)
                    r.append((ascii(a),o.parent and ascii(o.parent.name),b,len(H),'deep',round(d,3)))
    print('WHO',f,r)
