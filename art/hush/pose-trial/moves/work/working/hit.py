import bpy
from mathutils import Vector
s=bpy.context.scene; s.frame_set(100); g=bpy.context.evaluated_depsgraph_get(); cam=s.camera
def mats(o): return [ascii(m.name) if m else None for m in getattr(o.data,'materials',[])]
for n in ('Upper','Lower'):
    e=s.objects[n+' | Spindle']
    print('HIT kids',n,[(ascii(o.name),o.type,mats(o),[round(x,3) for x in o.dimensions]) for o in e.children if not o.name.startswith('Rolled margin')])
    r=s.objects[n+' | Rolled vellum'].evaluated_get(g); v=[x.co.copy() for x in r.data.vertices]
    x=min(p.x for p in v); rad=max(p.y for p in v if abs(p.x-x)<.01)
    for a in ((0,0),(.5,0),(-.5,0),(0,.5),(0,-.5),(.8,0),(0,.8)):
        p=r.matrix_world@Vector((x-.002,rad*a[0],rad*a[1]))
        d=(cam.matrix_world.to_quaternion()@Vector((0,0,-1))) if cam.data.type=='ORTHO' else (p-cam.matrix_world.translation).normalized()
        ok,loc,nor,i,o,m=s.ray_cast(g,p-d*3,d)
        # nearest hit close to the end only
        q=p-d*.25; ok,loc,nor,i,o,m=s.ray_cast(g,q,d)
        print('HIT',n,a,ascii(o.name) if o else None,mats(o) if o else '', 'facing',round(1-abs(nor.dot(d)),3) if ok else '', 'behind camera side' if ok and nor.dot(d)>0 else '')
for m in bpy.data.materials:
    if 'Writing' in m.name and m.node_tree: print('HIT mat',ascii(m.name),[(x.operation,round(x.inputs[1].default_value,3)) for x in m.node_tree.nodes if x.type=='MATH' and x.operation=='GREATER_THAN'],[x.type for x in m.node_tree.nodes if x.type=='AMBIENT_OCCLUSION'])
