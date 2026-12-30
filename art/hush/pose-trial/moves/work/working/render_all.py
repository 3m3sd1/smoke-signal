"""Render the Working loop into frames-shine/, four Blenders at a time."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess
M=Path(__file__).resolve().parents[2]
assert shutil.disk_usage('C:/').free>10e9
fr=[str(f) for f in range(1,299)]
def go(i):
    with (M/f'work/working/render-{i}.log').open('w') as log:
        return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe','-b','-t','4','--factory-startup','--disable-autoexec',str(M/'work/working/working.blend'),'--python-exit-code','1','-P',str(M/'render.py'),'--','working','working/screen-working.json','frames-shine',*fr[i::12]],stdout=log,stderr=subprocess.STDOUT).returncode
with ThreadPoolExecutor(4) as p: print('exit codes',list(p.map(go,range(12))))
D=M/'frames-shine/working-layers'; print('frames',*(len(list((D/k).glob('*.png'))) for k in ('art','ink')))
