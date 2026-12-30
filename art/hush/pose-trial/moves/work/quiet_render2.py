"""Render the 298-frame Quiet loop with round eyes, four Blenders at a time."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess
M=Path(__file__).resolve().parents[1]
assert shutil.disk_usage('C:/').free>10e9
fr=[str(f) for f in range(1,299)]
def go(i):
    with (M/f'work/quiet-loop/render-{i}.log').open('w') as log:
        subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe','-b','-t','4','--factory-startup','--disable-autoexec',str(M/'work/quiet-loop/Quiet-round-2.blend'),'--python-exit-code','1','-P',str(M/'render.py'),'--','quiet','quiet-loop/screen-2.json','frames-quiet-2',*fr[i::12]],stdout=log,stderr=subprocess.STDOUT)
with ThreadPoolExecutor(4) as p: list(p.map(go,range(12)))
D=M/'frames-quiet-2/quiet-layers'
print('frames',len(list((D/'art').glob('*.png'))),len(list((D/'ink').glob('*.png'))))
