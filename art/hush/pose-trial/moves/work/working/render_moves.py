"""Render the two moves into frames-shine/, four Blenders at a time."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess
M=Path(__file__).resolve().parents[2]
assert shutil.disk_usage('C:/').free>10e9
fr=[str(f) for f in range(61,116)]
def go(x):
    n,i=x
    with (M/f'work/working/render-{n}-{i}.log').open('w') as log:
        return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe','-b','-t','4','--factory-startup','--disable-autoexec',str(M/f'work/working/reach-{n}.blend'),'--python-exit-code','1','-P',str(M/'render.py'),'--',n,f'working/screen-{n}.json','frames-shine',*fr[i::4]],stdout=log,stderr=subprocess.STDOUT).returncode
with ThreadPoolExecutor(4) as p: print('exit codes',list(p.map(go,[(n,i) for n in ('quiet-working-060','working-quiet-060') for i in range(4)])))
for n in ('quiet-working-060','working-quiet-060'):
    D=M/f'frames-shine/{n}-layers'; print(n,*(len(list((D/k).glob('*.png'))) for k in ('art','ink')))
