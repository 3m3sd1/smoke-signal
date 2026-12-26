exec(open('rca/cause.py').read().split('def report')[0])
s=bpy.context.scene;r=bpy.data.objects['22 | Body rig'];p=r.pose.bones
def smooth(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def pose(f):
 at(f)
 sh=pos('Upper Base')
 e=pos('Forearm Base')
 w=pos('Hand')
 hand=b('Hand').y_axis.copy()
 ctrl=b('Wrist IK')
 pole=pos('Pole')
 axis=Vector((.18,.116,.977)).normalized()
 weight=smooth((f-249)/21) if f>180 else smooth((145-f)/13)
 swing=hand.x-.18 if 1<=f<=132 else 0
 shoulder=pos('Socket')+Vector((.149,.009,-.008))
 elbow=shoulder+Vector((.33,.055,-.115)).normalized()*b('Upper IK').bone.length
 fore=Vector((.636+swing*.42,-.215,.77)).normalized()
 wrist=elbow+fore*b('Bend IK').bone.length
 v=(wrist-shoulder).normalized()
 bend=elbow-shoulder
 target=elbow+(bend-bend.dot(v)*v).normalized()*.45
 setpos('Shoulder Move',sh.lerp(shoulder,weight))
 setpos('Pole',pole.lerp(target,weight))
 setpos('Wrist IK',pos('Wrist IK').lerp(wrist,weight))
 desired=Vector((.44+swing*.36,-.21,.89)).normalized()
 Q=axis.rotation_difference(desired)
 base=ctrl.matrix.to_quaternion()@ctrl.rotation_quaternion.inverted()
 ctrl.rotation_quaternion=base.inverted()@Quaternion().slerp(Q,weight)@base@ctrl.rotation_quaternion

 return [tuple(b(n).location) for n in ('Shoulder Move','Pole','Wrist IK')]+[tuple(ctrl.rotation_quaternion)]
