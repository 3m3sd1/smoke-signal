import numpy as np
from PIL import Image
A='frames-quiet/quiet-layers/%s/%03d.png'; B='frames-10-ink/landed-layers/%s/%03d.png'
for f in (105,106,110,120,234,235):
    for k in('art','ink'):
        a,b=(np.asarray(Image.open(p%(k,f)).convert('RGBA')).astype(int) for p in(A,B)); d=np.abs(a-b).max(2); y,x=np.where(d>12)
        print(f,k,'max',d.max(),'px>12',len(x),(x.min(),y.min(),x.max(),y.max()) if len(x) else '')
