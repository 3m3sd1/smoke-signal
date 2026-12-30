"""Render the lift (120-162) and the Attention loop (1-298), four Blenders at a time."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess
M=Path(__file__).resolve().parents[2]
assert shutil.disk_usage('C:/').free>10e9
R={'bridge':[str(f) for f in range(120,163)],'attention':[str(f) for f in range(1,299)]}
def go(job):
    n,i,k=job
    with (M/f'work/attention/render-{n}-{i}.log').open('w') as log:
        return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe','-b','-t','4','--factory-startup','--disable-autoexec',str(M/f'work/attention/{n}.blend'),'--python-exit-code','1','-P',str(M/'render.py'),'--',n,f'attention/screen-{n}.json','frames-attention',*R[n][i::k]],stdout=log,stderr=subprocess.STDOUT).returncode
with ThreadPoolExecutor(4) as p: print('exit codes',list(p.map(go,[('bridge',i,2) for i in range(2)]+[('attention',i,12) for i in range(12)])))
for n in R:
    D=M/f'frames-attention/{n}-layers'; print(n,'frames',len(list((D/'art').glob('*.png'))),len(list((D/'ink').glob('*.png'))),'of',len(R[n]))
