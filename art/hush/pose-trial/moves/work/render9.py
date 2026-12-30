"""Render rough 8's changed frames and controls, then reuse rough 7's cleaned frames elsewhere if every control matches."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

M = Path(__file__).resolve().parents[1]
CONTROL = (105, 118, 161, 170, 183, 210, 235)
new = list(range(119, 161))
todo = [str(f) for f in (*new, *CONTROL)]
assert shutil.disk_usage('C:/').free > 10e9


def go(part):
    with (M / f'work/render-9-{part[0]}.log').open('w') as log:
        subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '4', '--factory-startup', '--disable-autoexec', str(M / 'work/landed-9.blend'),
                        '--python-exit-code', '1', '-P', str(M / 'render_allowed.py'), '--', 'landed', 'screen-9.json', 'frames-9', 'landed-9.json', *part], stdout=log, stderr=subprocess.STDOUT)


with ThreadPoolExecutor(4) as pool:
    list(pool.map(go, [todo[i::4] for i in range(4)]))
A, C, B = (M / f'frames-{n}/landed-layers' for n in ('8', '8-ink', '9'))
bad = []
for f in CONTROL:
    for k in ('art', 'ink'):
        x, y = (np.asarray(Image.open(d / k / f'{f:03d}.png').convert('RGBA')).astype(int) for d in (A, B))
        d = np.abs(x - y).max(2)
        print(f, k, 'largest difference', d.max(), 'pixels over 8:', int((d > 8).sum()))
        bad += [(f, k)] if (d > 8).sum() > 20 else []
if bad:
    sys.exit(f'controls differ, render everything: {bad}')
for f in range(105, 236):
    if f not in new:
        for k in ('art', 'ink'):
            shutil.copy2(C / k / f'{f:03d}.png', B / k / f'{f:03d}.png')
print('frames ready', len(list((B / 'art').glob('*.png'))), len(list((B / 'ink').glob('*.png'))))
