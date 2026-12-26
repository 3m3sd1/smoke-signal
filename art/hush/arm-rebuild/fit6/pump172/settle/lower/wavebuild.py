exec(open("wavepose.py").read())
from pathlib import Path
hidden=[o for o in s.objects if o.type in ('MESH','CURVE','FONT') and not o.hide_get()]
for o in hidden:o.hide_set(True)
action=r.animation_data.action
samples=[*range(1,145),*range(250,300)]
vals={f:pose(f) for f in samples}
def put(n,prop,i,values):
 ch=action.fcurves.find(b(n).path_from_id(prop),index=i)
 for k in ch.keyframe_points:
  if k.co.x in values:k.co.y=values[k.co.x];k.interpolation='LINEAR'
 ch.update()
for j,(n,prop) in enumerate([('Shoulder Move','location'),('Pole','location'),('Wrist IK','location'),('Wrist IK','rotation_quaternion')]):
 for i in range(len(vals[1][j])):put(n,prop,i,{f:v[j][i] for f,v in vals.items()})
bpy.context.view_layer.update()
def checks(fr):
 prev=None
 for f in fr:
  at(f);o=state()
  w=degrees((o['w']-o['e']).angle(b('Hand').y_axis))
  if prev:
   turns=[angular(prev['rot'][n],o['rot'][n]) for n in ('Upper Base','Elbow','Hand')]
   print(f,*[round(x,2) for x in (w,o['bend'],o['bend']-prev['bend'],*turns,o['roll'])],flush=True)
  prev=o
before={}
for f in range(132,151):
 at(f);before[f]=state()
def patch(ch,l,h,rr):
 put('Forearm Roll','rotation_euler',1,rr)
def curve(*args):return None
exec('def redistribute'+Path('motion.py').read_text().split('def redistribute')[1].split('redistribute(132,150)')[0])
redistribute(132,150)
bpy.context.view_layer.update()
checks([*range(131,151)])
checks([*range(248,276)])
for o in hidden:o.hide_set(False)
s.frame_set(1)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Wave.blend'))
