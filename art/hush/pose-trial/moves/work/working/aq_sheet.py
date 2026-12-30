import subprocess,sys
from pathlib import Path
from PIL import Image
W=Path('work/working'); n=sys.argv[1]; a=int(n)+1
B='C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
F=[a+i for i in range(35)]
blend=(W/f'attention-quiet-{n}.blend').stat().st_mtime
def fresh(f):
    q=W/'preview'/f'aq{n}-{f:03d}.png'
    return q.exists() and q.stat().st_mtime>blend
TODO=[g for g in ((f-1)%298+1 for f in F) if not fresh(g)]
P=[subprocess.Popen([B,'-b','-t','2','--factory-startup','--disable-autoexec',str(W/f'attention-quiet-{n}.blend'),'-P',str(W/'still.py'),'--',str(W/'preview'/f'aq{n}'),*map(str,TODO[i::2])],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for i in range(2) if TODO[i::2]]
print('exit',[p.wait() for p in P])
p=Image.new('RGB',(6*300,3*343),(190,205,200))
for i,u in enumerate((0,2,4,5,6,7,8,9,10,11,12,14,16,18,21,24,28,34)):
    x=Image.open(W/'preview'/f'aq{n}-{(F[u]-1)%298+1:03d}.png').convert('RGBA'); x=x.resize((300,343)); p.paste(x,(i%6*300,i//6*343),x)
p.save(W/'aq-sheet.png')
