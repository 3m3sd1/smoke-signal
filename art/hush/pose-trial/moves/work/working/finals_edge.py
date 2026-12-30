import numpy as np, collections, re
from pathlib import Path
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
P=sorted(p for p in Path('preview').glob('*.png') if re.search(r'-\d{3}\.png$',p.name))
def f(p):
    a=np.asarray(Image.open(p).getchannel('A'))>100; return p.stem,[int(x.sum()) for x in (a[:,0],a[:,-1],a[0],a[-1])]
hit=collections.defaultdict(list)
with ThreadPoolExecutor(12) as t:
    for n,v in t.map(f,P):
        if max(v): hit[n[:-4]].append((int(n[-3:]),v))
print(len(P))
for n,h in hit.items(): print(n,len(h),'frames',h[0][0],'-',h[-1][0],'most L/R/T/B',np.max([v for _,v in h],0).tolist())
