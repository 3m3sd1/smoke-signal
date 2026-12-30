"""blender -b -P samepose.py -- A.blend B.blend f f ... : the largest difference of bones and tails at each pair of frames (f or f=g)"""
import bpy, sys
a,b,*F=sys.argv[sys.argv.index('--')+1:]; F=[tuple(map(int,(x.split('=')*2)[:2])) for x in F]; got=[]
for i,p in enumerate((a,b)):
    bpy.ops.wm.open_mainfile(filepath=bpy.path.abspath(p) if ':' in p else __import__('os').path.abspath(p)); s=bpy.context.scene; r=s.objects['22 | Body rig']; o=[]
    for f in F:
        s.frame_set(f[i]); d=bpy.context.evaluated_depsgraph_get(); v=[x for q in r.evaluated_get(d).pose.bones for w in q.matrix for x in w]+[float(r.pose.bones['Head'].get(k,0)) for k in ('Blink','Surprise','Gaze X')]
        for n in ('Scarf \u2022 windward','Scarf \u2022 fold','Crossbody \u2022 front'):
            e=s.objects[n].evaluated_get(d); v+=[x for j in range(0,len(e.data.vertices),37) for x in e.matrix_world@e.data.vertices[j].co]
        o.append(v)
    got.append(o)
for f,x,y in zip(F,*got): print('SAME',f,round(max(abs(p-q) for p,q in zip(x,y)),5))
