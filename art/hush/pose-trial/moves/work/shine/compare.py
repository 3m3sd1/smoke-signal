"""Every new frame against the accepted one: ink must match, art may change only at the shine."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image
M=Path(__file__).resolve().parents[2]
OLD={'quiet':'frames-quiet-2/quiet-layers','landed':'frames-11/landed-layers','lift':'frames-attention/bridge-layers','attention':'frames-attention/attention-layers'}
F={'landed':range(105,236),'lift':range(120,163),'quiet':range(1,299),'attention':range(1,299)}
def one(j):
    n,f=j; r=[]
    for k in('art','ink'):
        a,b=(np.asarray(Image.open(M/d/k/f'{f:03d}.png').convert('RGBA')).astype(int) for d in(OLD[n],f'frames-shine/{n}-layers')); q=np.argwhere(np.abs(a-b).max(2)>2)
        r+=[len(q),int(max(np.ptp(q,0))) if len(q) else 0]
    return n,f,*r
if __name__=='__main__':
    with ProcessPoolExecutor(8) as p: R=list(p.map(one,[(n,f) for n in F for f in F[n]],chunksize=16))
    for n in F:
        r=[x for x in R if x[0]==n]; print(n,'art px changed',min(x[2] for x in r),'-',max(x[2] for x in r),'widest patch',max(x[3] for x in r),'at',max(r,key=lambda x:x[3])[1],'| ink frames changed',sum(x[4]>0 for x in r),'most',max(x[4] for x in r))
