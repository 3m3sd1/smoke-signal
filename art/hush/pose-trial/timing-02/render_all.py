"""render_all.py RUN FOLDER [ROUTE:f,f,f ...]. Without routes, renders the whole 61-251 clip. Skips finished frames."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

OUT = Path(__file__).resolve().parent
BLENDER = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
run, folder, *picks = sys.argv[1:]
RANGES = {'quiet': range(61, 120), 'bridge': range(120, 163), 'attention': range(163, 252)}
if picks:
    batches = [(p.split(':')[0], p.split(':')[1].split(',')) for p in picks]
else:
    batches = [(r, [str(f) for f in list(v)[i:i + 24]]) for r, v in RANGES.items() for i in range(0, len(v), 24)]
assert shutil.disk_usage('C:/').free > 10e9


def go(job):
    route, frames = job
    log = OUT / 'work' / f'render-{folder}-{route}-{frames[0]}.log'
    for attempt in range(2):
        with log.open('w', encoding='utf8') as f:
            code = subprocess.run([BLENDER, '-b', '-t', '4', '--factory-startup', '--disable-autoexec', str(OUT / f'{route}-context.blend'), '--python-exit-code', '1',
                                   '-P', str(OUT / 'render.py'), '--', route, f'screen-{run}-{route}.json', folder, *frames], stdout=f, stderr=subprocess.STDOUT).returncode
        d = OUT / folder / f'{route}-layers'
        missing = [f for f in frames if not all((d / k / f'{int(f):03d}.png').exists() for k in ('art', 'ink'))]
        if not missing:
            break
    print(route, frames[0], frames[-1], 'exit', code, 'missing', missing, flush=True)
    return missing


with ThreadPoolExecutor(4) as pool:
    if any(list(pool.map(go, batches))):
        sys.exit(1)
