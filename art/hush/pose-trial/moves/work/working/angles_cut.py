"""Which pieces cut through each other in the checked poses, compared with the resting pose (Landed frame 120 = Quiet)."""
import bpy,sys,json
from pathlib import Path
from mathutils.bvhtree import BVHTree
W=Path(__file__).resolve().parent; n=sys.argv[sys.argv.index('--')+1]; P=json.loads((W/'angles/poses.json').read_text())[n]
s=bpy.context.scene; s.render.use_simplify=True; s.render.simplify_subdivision=1; out={}
def piece(nm):
    l=nm.lower()
    for k,v in (('glove','glove'),('cuff','cuff'),('katana','sword'),('sword','sword'),('scabbard','sword'),('saya','sword'),('tsuka','sword'),('scarf','scarf'),('satchel','satchel'),('strap','strap'),('buckle','buckle'),('hood','hood'),('tunic','robe'),('robe','robe'),('sleeve','sleeve'),('boot','boot'),('brush','brush')):
        if k in l: return v
if n=='quiet-landed-119': print('NAMES',sorted(o.name for o in s.objects if o.type=='MESH' and not o.hide_render and not any(k in o.name for k in ('stitch','Knuckle','Walnut'))))
for f,_ in P:
    s.frame_set(f); g=bpy.context.evaluated_depsgraph_get(); T=[]
    for o in s.objects:
        if o.type!='MESH' or o.hide_render or 'stitch' in o.name.lower() or not piece(o.name): continue
        e=o.evaluated_get(g); m=e.to_mesh(); M=e.matrix_world
        side='.L' if (M@m.vertices[0].co).x>0 else '.R'
        if len(m.polygons): T.append((o.name,piece(o.name),BVHTree.FromPolygons([M@v.co for v in m.vertices],[p.vertices[:] for p in m.polygons])))
        e.to_mesh_clear()
    r={}
    for i,(a,pa,ta) in enumerate(T):
        for b,pb,tb in T[i+1:]:
            if pa!=pb:
                k=len(ta.overlap(tb))
                if k: r['+'.join(sorted((pa,pb)))]=r.get('+'.join(sorted((pa,pb))),0)+k
    out[f]=r
(W/f'angles/cut-{n}.json').write_text(json.dumps(out)); print('CUT',n)
