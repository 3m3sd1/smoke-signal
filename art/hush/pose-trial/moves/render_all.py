"""Render every frame of a built Landed scene, four at a time. render_all.py N uses work/landed-N.blend and work/screen-N.json."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

OUT = Path(__file__).resolve().parent
n = sys.argv[1]
frames = [str(f) for f in range(105, 236)]
assert shutil.disk_usage('C:/').free > 10e9


def go(part):
    with (OUT / f'work/render-{n}-{part[0]}.log').open('w') as log:
        subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '4', '--factory-startup', '--disable-autoexec', str(OUT / f'work/landed-{n}.blend'),
                        '--python-exit-code', '1', '-P', str(OUT / 'render.py'), '--', 'landed', f'screen-{n}.json', f'frames-{n}', *part], stdout=log, stderr=subprocess.STDOUT)
    return [f for f in part if not all((OUT / f'frames-{n}/landed-layers/{k}/{int(f):03d}.png').exists() for k in ('art', 'ink'))]


with ThreadPoolExecutor(4) as pool:
    missing = sum(pool.map(go, [frames[i::8] for i in range(8)]), [])
print('missing', missing)
sys.exit(bool(missing))
