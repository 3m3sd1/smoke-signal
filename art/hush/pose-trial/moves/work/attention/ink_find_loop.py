"""List small separate ink marks on every frame and group them over time. Writes work/ink-marks-attention.json."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D=Path(__file__).resolve().parents[2]/'frames-attention/attention-layers/ink'
def one(f):
    a=np.asarray(Image.open(D/f'{f:03d}.png').convert('RGBA'))[...,3]
    lab,n=nd.label(a>60,np.ones((3,3)))
    size=nd.sum(a>60,lab,range(1,n+1)); out=[]
    for i,box in enumerate(nd.find_objects(lab)):
        if size[i]<160:
            y,x=box; out.append([f,int((x.start+x.stop)/2),int((y.start+y.stop)/2),int(size[i]),x.stop-x.start,y.stop-y.start])
    return out
if __name__=='__main__':
    with ProcessPoolExecutor(8) as p: M=sum(p.map(one,range(1,299)),[])
    tracks=[]
    for m in M:
        for t in tracks:
            l=t[-1]
            if 0<m[0]-l[0]<=2 and abs(m[1]-l[1])<16 and abs(m[2]-l[2])<22: t.append(m); break
        else: tracks.append([m])
    json.dump(tracks,open(Path(__file__).parent/'ink-marks-attention.json','w'))
    print(len(M),'marks',len(tracks),'tracks')
    for t in tracks: print(t[0][0],'-',t[-1][0],'n',len(t),'at',t[0][1:3],'to',t[-1][1:3],'px',min(m[3] for m in t),'-',max(m[3] for m in t),'box',t[0][4:])
