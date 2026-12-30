"""Render all four clips with the softer shine into frames-shine/, four Blenders at a time."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess
M=Path(__file__).resolve().parents[2]
assert shutil.disk_usage('C:/').free>10e9
R={'landed':(range(105,236),4),'lift':(range(120,163),2),'quiet':(range(1,299),12),'attention':(range(1,299),12)}
def go(j):
    n,i,k=j; allowed=n=='landed'
    with (M/f'work/shine/render-{n}-{i}.log').open('w') as log:
        return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe','-b','-t','4','--factory-startup','--disable-autoexec',str(M/f'work/shine/{n}.blend'),'--python-exit-code','1','-P',str(M/('render_allowed.py' if allowed else 'render.py')),'--',n,f'shine/screen-{n}.json','frames-shine',*(['landed-11.json'] if allowed else []),*[str(f) for f in R[n][0]][i::k]],stdout=log,stderr=subprocess.STDOUT).returncode
with ThreadPoolExecutor(4) as p: print('exit codes',list(p.map(go,[(n,i,k) for n,(_,k) in R.items() for i in range(k)])))
for n,(F,_) in R.items():
    D=M/f'frames-shine/{n}-layers'; print(n,'frames',len(list((D/'art').glob('*.png'))),len(list((D/'ink').glob('*.png'))),'of',len(F))
