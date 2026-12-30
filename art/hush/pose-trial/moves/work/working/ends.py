import bpy, sys
from mathutils import Vector
s=bpy.context.scene
root=s.objects['Scroll | Paper centre']
kids=[o for o in s.objects if o.parent==root or any(k in o.name.lower() for k in ('roll','vellum','parchment','scroll'))]
rows={}
for f in map(int,sys.argv[sys.argv.index('--')+1:]):
    s.frame_set(f); g=bpy.context.evaluated_depsgraph_get()
    for o in kids:
        e=o.evaluated_get(g); m=e.matrix_world
        shapes=[(k.name,round(k.value,2)) for k in o.data.shape_keys.key_blocks if k.value] if getattr(o.data,'shape_keys',None) else ''
        rows.setdefault(o.name,[]).append((f,e.hide_render,[round(x,2) for x in m.translation],[round(x,2) for x in m.to_scale()],shapes))
for n,r in rows.items():
    o=s.objects[n]
    print('END',ascii(n),o.type,'mats',[ascii(x.name) if x else None for x in getattr(o.data,'materials',[])],'mods',[(x.type,x.name) for x in o.modifiers],'parent',o.parent and ascii(o.parent.name))
    for x in r: print('   ',x)
