import bpy, sys, numpy as np
from math import degrees, radians
from mathutils import Matrix, Quaternion, Vector
sys.path[:0]=['.','../../landed/arm-match/work']
import brush_grip as b
from transfer import solve
s=bpy.context.scene; rig=s.objects['22 | Body rig']; P=rig.pose.bones; rest={x.name:x.bone.matrix_local.copy() for x in P}
for o in s.objects:
    if o.type in('MESH','CURVE','GREASEPENCIL'): o.hide_viewport=True
br=s.objects['Brush | Ink tip']
def attempt(arm,B,h,tilt=0.):
    E=arm['Elbow.R'].translation; k=None
    e=E
    for _ in range(4):
        f=(B.translation+B.to_quaternion()@Vector((0,0,h)))-e
        H=b.hand_on(B,h,f,tilt); k=solve({**arm,'Hand.R':H},rest,'.R'); e=k['e']
    y=H.to_quaternion()@Vector((0,1,0))
    return H,k,degrees(y.angle(k['w']-k['e'])),(k['w']-H.translation).length,degrees((k['e']-k['a']).angle(k['w']-k['e']))
for f in map(int,sys.argv[sys.argv.index('--')+1:]):
    s.frame_set(f); B=br.matrix_world.copy(); arm={n+'.R':P[n+'.R'].matrix.copy() for n in('Shoulder','Elbow','Hand')}; arm['Torso']=P['Torso'].matrix.copy()
    a=B.to_quaternion()@Vector((0,0,1)); h0=(B.inverted()@(arm['Hand.R']@(rest['Hand.R'].inverted()@Vector((-1.33,-.072,1.435))))).z
    pr=lambda v:[round(x,2) for x in v]
    print('F',f,'tip',pr(B.translation),'axis',pr(a),'h',round(h0,2),'S',pr(arm['Shoulder.R'].translation),'E',pr(arm['Elbow.R'].translation),'W',pr(arm['Hand.R'].translation))
    H,k,w,sh,bd=attempt(arm,B,h0); print('  same brush: wrist',round(w),'short',round(sh,3),'bend',round(bd),'W',pr(k['w']))
    for tilt in (-18,0,18):
        print('   tilt',tilt,*(f'h{h0+d:.2f}: wrist {w:.0f} short {sh:.3f} bend {bd:.0f} |' for d in (-.2,-.1,0,.1,.2,.3) for H,k,w,sh,bd in [attempt(arm,B,h0+d,tilt)]))
c=br.children_recursive
print('LENGTH', max((br.matrix_world.inverted()@o.matrix_world@Vector(v)).z for o in c if o.type=='MESH' for v in o.bound_box))
