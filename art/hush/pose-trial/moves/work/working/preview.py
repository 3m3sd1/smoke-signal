"""Plain preview of both moves with a little of each loop. A diagnostic for the user to watch, not the finished look. No ink layer."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess, sys
M=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(M))
W=M/'work/working'; O=W/'preview'; O.mkdir(exist_ok=True)
E,L='quiet-working-060','working-quiet-060'
Q=W/'quiet-ends.blend'; K=W/'grip-B4.blend'
RUNS=[('q',Q,[*range(46,61),*range(116,131)]),('k',K,[*range(116,299),*range(1,61)]),(E,W/f'reach-{E}.blend',range(61,116)),(L,W/f'reach-{L}.blend',range(61,116))]
jobs=[(n,b,list(f)[i::k]) for n,b,f in RUNS for k in [1 if len(f)<41 else 2 if len(f)<99 else 5] for i in range(k)]
def go(j):
    n,b,f=j
    r=subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe','-b','-t','3','--factory-startup','--disable-autoexec',str(b),'-P',str(W/'still.py'),'--',str(O/n),*map(str,f)],capture_output=True,text=True,errors='replace')
    return r.returncode
if 'moves' in sys.argv: RUNS=RUNS[2:]; jobs=[j for j in jobs if j[0] in (E,L)]      # keep the loop frames already there
if 'enter' in sys.argv: RUNS=[r for r in RUNS if r[0]==E]; jobs=[(E,RUNS[0][1],list(RUNS[0][2])[i::4]) for i in range(4)]      # only the way in changed
if 'write' in sys.argv: RUNS=[]      # pictures kept, only the clip is written again
for n in O.glob('*.png'):
    if any(n.name.startswith(r[0]+'-') for r in RUNS): n.unlink()
with ThreadPoolExecutor(4) as p: print('exit',list(p.map(go,jobs)) if 'write' not in sys.argv else 'kept')
import numpy as np
import working_finish as w
from PIL import ImageFilter
def edge(a):
    """Stand-in for the ink layer: a dark line round the outer shape only. Inner lines come with the finished render."""
    m=a.getchannel('A').point(lambda x:255 if x>127 else 0)
    ring=w.Image.fromarray(np.asarray(m.filter(ImageFilter.MaxFilter(5)))-np.asarray(m.filter(ImageFilter.MinFilter(5)))).filter(ImageFilter.GaussianBlur(.7))
    line=w.Image.new('RGBA',a.size,(34,62,46,0)); line.putalpha(ring); return line
def pic(n,f):
    a=w.Image.open(O/f'{n}-{f:03d}.png').convert('RGBA').resize((784,896),w.Image.Resampling.LANCZOS)
    big=w.back.copy(); big.alpha_composite(w.outlined(a,edge(a)),(196,0))
    return big.convert('RGB').resize((588,448),w.Image.Resampling.BOX)
order=[*(('q',f) for f in range(46,61)),*((E,f) for f in range(61,116)),*(('k',f) for f in [*range(116,299),*range(1,61)]),*((L,f) for f in range(61,116)),*(('q',f) for f in range(116,131))]
with ThreadPoolExecutor(8) as p: P=list(p.map(lambda x:pic(*x),order))
s=[float(np.abs(np.asarray(a,int)-np.asarray(b,int)).mean()) for a,b in zip(P,P[1:])]
print('usual',round(float(np.median(s)),2),'most',round(max(s),2),'joins',[round(s[i-1],2) for i in (15,70,253,313,368)])
w.write('Quiet-Working-Quiet-preview.mp4',P)
page=w.Image.new('RGB',(6*294,4*224))
for i,x in enumerate((17,21,25,29,31,33,35,38,41,44,50,60, 315,319,323,327,331,335,339,343,347,351,355,363)): page.paste(P[x].resize((294,224)),(i%6*294,i//6*224))
page.save(W/'preview-sheet.png')
