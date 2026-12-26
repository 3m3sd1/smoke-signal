import bpy,os,math,sys
from mathutils import Vector,Quaternion
from math import degrees
from collections import defaultdict
def init(name):
 global s,r,p
 bpy.ops.wm.open_mainfile(filepath=os.path.abspath('../'+name+'.blend'),use_scripts=False)
 s=bpy.context.scene
 for o in s.objects:
  if o.type in ('MESH','CURVE','FONT'):o.hide_set(True)
 r=bpy.data.objects['22 | Body rig'];p=r.pose.bones
def b(n):return p[n+'.L']
def pos(n):return b(n).head.copy()
def at(f):
 s.frame_set(int(f),subframe=f%1)
def setpos(n,xyz):
 ctrl=b(n)
 ctrl.location=(ctrl.bone.matrix_local.inverted()@ctrl.parent.bone.matrix_local@ctrl.parent.matrix.inverted())@xyz
def angular(Q,R):
 d=Q.rotation_difference(R)
 return min(degrees(d.angle),360-degrees(d.angle))
def twist(Q,R):
 y=Vector((0,1,0))
 a=Q@y; z=R@y
 q=a.rotation_difference(z)@Q
 diff=q.rotation_difference(R)
 return degrees(diff.to_swing_twist('Y')[1]),degrees(a.angle(z)),angular(Q,R)
def state():
 sh,e,w,k,pl=[pos(n) for n in ('Upper Base','Forearm Base','Hand','Wrist IK','Pole')]
 axis=(w-sh).normalized()
 a=(e-sh).dot(axis)
 j=sh+axis*a
 plane=(e-j).normalized()
 pole=pl-sh
 transverse=pole-pole.dot(axis)*axis
 return dict(sh=sh,e=e,w=w,k=k,pl=pl,reach=(w-sh).length,bend=degrees((e-sh).angle(w-e)),plane=plane,perp=transverse.length,match=plane.dot(transverse.normalized()),j=j,offset=e-j,rot={n:b(n).matrix.to_quaternion() for n in ('Upper Base','Forearm Base','Elbow','Hand')},roll=degrees(b('Forearm Roll').rotation_euler.y))
scale=421/6.94
def uv(v):return Vector((184+v.y*scale,210.5-(v.z-2.47)*scale))
def report(name,frames,base):
 ys=lambda key: [round(uv(d[key]).y,1) for d in frames]
 print(name,'elbow Y',ys('e'),'bend',[round(d['bend'],1) for d in frames])
 for n in ('sh','w','pl','e'):
  print(n,'max world displacement',round(max((d[n]-a[n]).length for d,a in zip(frames,base)),6),'max profile',round(max((uv(d[n])-uv(a[n])).length for d,a in zip(frames,base)),4))
 print('rot 165-166',[(n,*[round(i,2) for i in twist(frames[6]['rot'][n],frames[7]['rot'][n])]) for n in frames[6]['rot']])
 print('profile elbow step (163-170)',[round((uv(frames[i]['e'])-uv(frames[i-1]['e'])).length,2) for i in range(4,12)],flush=True)
def diagnose(name):
 init(name)
 at(159);start=state();q=b('Wrist IK').rotation_quaternion.copy()
 at(170);end=state()
 tests=['original','wrist direction fixed','roll fixed','pole fixed','pole linear','shoulder linear','shoulder fixed','wrist fixed','wrist chord','shoulder-relative linear','bend linear']
 trace=defaultdict(list)
 controls=['Shoulder Move','Pole','Wrist IK','Forearm Roll']
 socket=b('Shoulder Move').constraints['Attached socket']
 for f in range(159,171):
  at(f)
  o=state();trace['original'].append(o)
  basis=[b(n).matrix_basis.copy() for n in controls]
  t=(f-159)/11
  for test in tests[1:]:
   socket.mute=test.startswith('shoulder ') 
   for n,m in zip(controls,basis):b(n).matrix_basis=m
   if test=='wrist direction fixed':b('Wrist IK').rotation_quaternion=q
   if test=='roll fixed':b('Forearm Roll').rotation_euler.y=math.radians(start['roll'])
   if test=='pole fixed':setpos('Pole',start['pl'])
   if test=='pole linear':setpos('Pole',start['pl'].lerp(end['pl'],t))
   if test=='shoulder linear':setpos('Shoulder Move',start['sh'].lerp(end['sh'],t))
   if test=='shoulder fixed':setpos('Shoulder Move',start['sh'])
   if test=='wrist fixed':setpos('Wrist IK',start['k'])
   if test=='wrist chord':setpos('Wrist IK',start['k'].lerp(end['k'],t))
   if test=='shoulder-relative linear':setpos('Wrist IK',o['sh']+(start['k']-start['sh']).lerp(end['k']-end['sh'],t))
   if test=='bend linear':
    l1=b('Upper IK').bone.length;l2=b('Bend IK').bone.length
    d=math.sqrt(l1**2+l2**2+2*l1*l2*math.cos(math.radians(start['bend']*(1-t)+end['bend']*t)))
    if name=='Soft' and d>l1+l2-.037:d=l1+l2-math.sqrt(max(0,2*.037*(l1+l2-.0185-d)))
    setpos('Wrist IK',o['sh']+(o['k']-o['sh']).normalized()*d)
   bpy.context.view_layer.update()
   trace[test].append(state())
  socket.mute=False
  for n,m in zip(controls,basis):b(n).matrix_basis=m
  bpy.context.view_layer.update()
 print(name,'base f shY eY wY alongY offsetY dist angle polePerp alignment rotDelta rollKey')
 for i,d in enumerate(trace['original']):
  print(i+159,*(round(x,4) for x in (uv(d['sh']).y,uv(d['e']).y,uv(d['w']).y,uv(d['j']).y,-scale*d['offset'].z,d['reach'],d['bend'],d['perp'],d['match'],degrees(d['plane'].angle(trace['original'][max(0,i-1)]['plane'])),d['roll'])))
 for test in tests:report(test,trace[test],trace['original'])
diagnose(sys.argv[-1])
