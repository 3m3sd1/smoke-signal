import bpy,math,numpy as np
s=bpy.context.scene;p=s.objects['22 | Body rig'].pose.bones;a=[]
for f in range(1,299):
    s.frame_set(f);S,E,H=(p[n+'.R'].matrix.translation.copy() for n in('Shoulder','Elbow','Hand'));a.append(math.degrees((E-S).angle(H-E)))
v=np.diff(np.r_[a,a[:1]])*30;c=np.diff(np.r_[v,v[:1]])*30
print('ELBOW speed',abs(v).max().round(),'at',abs(v).argmax()+1,'acc',abs(c).max().round(),'at',abs(c).argmax()+1)
