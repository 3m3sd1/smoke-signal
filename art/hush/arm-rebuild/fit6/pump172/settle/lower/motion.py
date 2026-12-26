from pathlib import Path
exec(Path('rca/cause.py').read_text().split('def report')[0].replace("'../'+name","name"))
init('Soft')
# Mesh hiding used only for measurements. Load a clean copy to save edited channels.
rig=r
action=r.animation_data.action
a=b('Upper IK').bone.length
c=b('Bend IK').bone.length
width=b('Shoulder Move')['Soft zone']
def sample(f):
 at(f)
 return state()
ref={f:sample(f) for f in range(131,182)}
def smooth(t):return t*t*(3-2*t)
def curve(n,path,i):return action.fcurves.find(b(n).path_from_id(path),index=i)
def patch(ch,start,end,values):
 for i in reversed(range(len(ch.keyframe_points))):
  if start<ch.keyframe_points[i].co.x<end:ch.keyframe_points.remove(ch.keyframe_points[i],fast=True)
 ch.update()
 for f,val in values.items():
  k=ch.keyframe_points.insert(f,val,options={'FAST'})
  k.interpolation='LINEAR'
 ch.update()
def invert_reach(angle):
 d=math.sqrt(a*a+c*c+2*a*c*math.cos(math.radians(angle)))
 return d if d<=a+c-width else a+c-math.sqrt(max(0,2*width*(a+c-width/2-d)))
def elbow(sh,axis,d,pole):
 along=(a*a+d*d-c*c)/(2*d)
 offset=(pole-sh)-axis.dot(pole-sh)*axis
 return sh+along*axis+math.sqrt(max(0,a*a-along*along))*offset.normalized()
def target(f,l,h):
 left,right=ref[l],ref[h]
 t=(f-l)/(h-l)
 u=smooth(t)
 o=adjusted.get(f,ref[f])
 angle=left['bend']*(1-u)+right['bend']*u
 d=math.sqrt(a*a+c*c+2*a*c*math.cos(math.radians(angle)))
 axis=(o['k']-o['sh']).normalized()
 start=(left['k']-left['sh']).normalized()
 stop=(right['k']-right['sh']).normalized()
 es=.78*u+.22*t
 ideal=Quaternion((1,0,0),0).slerp(start.rotation_difference(stop),es)@start
 axis=ideal
 if l==159:
  # Blend the shoulder-relative path toward a monotone rise in elbow height.
  z=left['e'].z*(1-u)+right['e'].z*u
  for _ in range(4):
   diff=z-elbow(o['sh'],axis,d,o['pl']).z
   axis=Quaternion((1,0,0),-diff/a)@axis
 setpos('Wrist IK',o['sh']+axis*invert_reach(angle))
 return tuple(b('Wrist IK').location)
# Replace the late shoulder drop with a continuous settling motion.
shoulder={}
for f in range(160,170):
 at(f)
 setpos('Shoulder Move',ref[f]['sh'].lerp(ref[159]['sh'].lerp(ref[170]['sh'],smooth((f-159)/11)),.75))
 shoulder[f]=tuple(b('Shoulder Move').location)
for i in range(3):patch(curve('Shoulder Move','location',i),159,170,{f:v[i] for f,v in shoulder.items()})
bpy.context.view_layer.update()
adjusted={f:sample(f) for f in range(160,170)}
wrist={}
for l,h in [(159,170),(170,180)]:
 for f in range(l+1,h):
  at(f)
  wrist[f]=target(f,l,h)
 for i in range(3):patch(curve('Wrist IK','location',i),l,h,{f:wrist[f][i] for f in range(l+1,h)})
bpy.context.view_layer.update()
before={f:sample(f) for f in range(132,181)}
def redistribute(l,h):
 # Allocate the signed twist after accounting for swing. Keep both endpoint orientations.
 changes=[twist(before[f-1]['rot']['Elbow'],before[f]['rot']['Elbow']) for f in range(l+1,h+1)]
 total=sum(x[0] for x in changes)
 weights=[math.sin(math.pi*(i+.5)/len(changes))**.48 for i in range(len(changes))]
 caps=[math.sqrt(max(0,14.68**2-x[1]**2)) for x in changes]
 print('twist',l,h,total,sum(caps),'max swing',max(x[1] for x in changes))
 if abs(total)>sum(caps):caps=[max(x,abs(total)*1.6/len(changes)) for x in caps]
 lo,hi=0,100
 for _ in range(32):
  k=(lo+hi)/2
  if sum(min(c,k*w) for c,w in zip(caps,weights))<abs(total):lo=k
  else:hi=k
 offset=0
 rr={}
 for f,(tw,sw,ang),wt,cap in zip(range(l+1,h+1),changes,weights,caps):
  offset+=math.copysign(min(cap,hi*wt),total)-tw
  if f<h:rr[f]=math.radians(before[f]['roll']+offset)
 print('end error',offset)
 patch(curve('Forearm Roll','rotation_euler',1),l,h,rr)
redistribute(132,150)
redistribute(154,170)
redistribute(170,180)
bpy.context.view_layer.update()
def report():
 now={f:sample(f) for f in range(131,182)}
 for f in range(132,182):
  o=now[f];last=now[f-1]
  turns=[angular(last['rot'][n],o['rot'][n]) for n in ('Upper Base','Elbow','Hand')]
  print(f,*(round(v,2) for v in (*uv(o['e']),*uv(o['w']),o['bend'],abs(o['bend']-last['bend']),*turns,o['roll'],(o['w']-ref[f]['w']).length)))
 for f in (132,150,159,170,180):
  print('anchor',f,*[(n,round((now[f][n]-ref[f][n]).length,6)) for n in ('sh','e','w')],angular(now[f]['rot']['Hand'],ref[f]['rot']['Hand']))
report()

records={}
for n,path,i,l,h in [('Forearm Roll','rotation_euler',1,132,180)]+[('Wrist IK','location',i,159,180) for i in range(3)]+[('Shoulder Move','location',i,159,170) for i in range(3)]:
 ch=curve(n,path,i)
 records[n,path,i,l,h]=[(tuple(k.co),k.interpolation) for k in ch.keyframe_points if l<k.co.x<h]
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('Soft.blend'),use_scripts=False)
s=bpy.context.scene
r=bpy.data.objects['22 | Body rig']
p=r.pose.bones
action=r.animation_data.action
for (n,path,i,l,h),points in records.items():
 ch=curve(n,path,i)
 patch(ch,l,h,{co[0]:co[1] for co,_ in points})
s.frame_set(170)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Motion.blend'))
init('Motion')
report()
