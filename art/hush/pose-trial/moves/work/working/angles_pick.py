"""Hardest poses for the smaller angle check, chosen from the body measurements before any angle picture was looked at."""
import json
from pathlib import Path
W=Path(__file__).resolve().parent
REPS={'quiet-working-097':[],'working-quiet-099':[],'working-attention-079':[],'attention-working-060':[],'quiet-attention-119':[],'attention-quiet-159':[],
      'quiet-landed-119':[54,57],'nod-060':[],'wake-060':[]}      # Landed: top of the jump and its landing (feet leave the floor on 167-174)
out={}
for n,extra in REPS.items():
    d=json.loads((W/f'body/{n}/candidate.json').read_text()); q=json.loads((W/f'body/{n}/candidate.json').read_text())
    names=d['names']; F=d['frames']; col=lambda k:[r[names.index(k)] for r in F]
    pick=[(d['start']+u-(0),'jump') for u in ()]
    chosen=[(d['start']+0+u-2 if False else 120+u-1+0,'jump or landing') for u in extra]
    def add(k,best,why):
        v=[(x,i) for i,x in enumerate(col(k)) if isinstance(x,(int,float))]
        for x,i in sorted(v,key=lambda t:-t[0] if best=='max' else t[0]):
            f=d['start']+i
            if len(chosen)>=5: return
            if all(abs(f-g)>=5 for g,_ in chosen): chosen.append((f,f'{why} {x:.3g}')); return
            if x!=0 and min(abs(f-g) for g,_ in chosen)<5: return      # that pose is already covered by a neighbour
    for k,b,w in (('arm.R.wrist_angle_deg','max','right wrist'),('arm.L.cuff_glove_radial_offset','max','left cuff'),('arm.R.cuff_glove_radial_offset','max','right cuff'),('arm.L.wrist_angle_deg','max','left wrist'),
                  ('arm.R.elbow_angle_deg','min','right elbow'),('arm.L.elbow_angle_deg','min','left elbow'),('arm.L.wrist_z','max','left hand highest'),('arm.R.wrist_z','max','right hand highest'),
                  ('arm.R.elbow_angle_deg','max','right elbow'),('arm.L.elbow_angle_deg','max','left elbow'),('arm.L.wrist_z','min','left hand lowest')): add(k,b,w)
    n_=d['end']-d['start']
    for p in (.5,.3,.7,.15,.85,.95):
        f=d['start']+round(p*n_)
        if len(chosen)<5 and all(abs(f-g)>=5 for g,_ in chosen): chosen.append((f,'in between'))
    out[n]=sorted(chosen); print(n,d['start'],d['end'],out[n])
(W/'angles/poses.json').write_text(json.dumps(out,indent=1))
