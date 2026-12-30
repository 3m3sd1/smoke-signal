import bpy,sys
a,b=sys.argv[sys.argv.index('--')+1:]
def rd(p):
    bpy.ops.wm.open_mainfile(filepath=p); s=bpy.context.scene; P=s.objects['22 | Body rig'].pose.bones; R={}
    for f in range(s.frame_start,s.frame_end+1,3):
        s.frame_set(f); R[f]=[x for q in P for r in q.matrix for x in r]+[P['Head'][k] for k in ('Blink','Surprise','Gaze X','Gaze Y')]+[x for n in ('Scroll | Paper centre','Brush | Ink tip') for r in s.objects[n].matrix_world for x in r]
        o=s.objects['Crossbody \u2022 front'].evaluated_get(bpy.context.evaluated_depsgraph_get()); R[f]+=[c for v in o.data.vertices for c in v.co]
    return R
A,B=rd(a),rd(b); print('SAME', a[-26:], A.keys()==B.keys(), 'largest difference', max(abs(x-y) for f in A for x,y in zip(A[f],B[f])))
