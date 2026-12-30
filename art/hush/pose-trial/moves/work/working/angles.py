import bpy,sys,json
from math import sin,cos,radians
from pathlib import Path
from mathutils import Vector
W=Path(__file__).resolve().parent; sys.path[:0]=[str(W.parents[3]/'orbit'),str(W)]
from worker import camera_for
n=sys.argv[sys.argv.index('--')+1]; P=json.loads((W/'angles/poses.json').read_text())[n]
s=bpy.context.scene; cam=camera_for(s,Vector(),5.6); s.render.resolution_x=s.render.resolution_y=560
rig,=[o for o in s.objects if o.type=='ARMATURE' and {'Shoulder.R','Shoulder.L'}<=set(o.pose.bones.keys())]
V=((0,30),(45,0),(90,0),(135,-30),(180,0),(225,30),(270,0),(315,-30))
for f,_ in P:
    s.frame_set(f); s.camera=cam; b=rig.pose.bones; c=rig.matrix_world@((b['Shoulder.R'].head+b['Shoulder.L'].head)/2)
    for az,el in V:
        a,e=radians(az),radians(el); r=Vector((sin(a)*cos(e),-cos(a)*cos(e),sin(e))); cam.location=c+r*12; cam.rotation_euler=r.to_track_quat('Z','Y').to_euler()
        s.render.filepath=str(W/f'angles/{n}-{f:03d}-{az:03d}{el:+03d}.png'); bpy.ops.render.render(write_still=True)
print('ANGLES',n,len(P)*len(V))
