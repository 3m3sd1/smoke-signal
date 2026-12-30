"""Finished look for the accepted Working motion, four Blenders at a time: python work/working/render_final.py moves|loop [first frame only: try]"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess, sys
M = Path(__file__).resolve().parents[2]
assert shutil.disk_usage('C:/').free > 12e9
JOBS = {'moves': [('quiet-working-2', 'Quiet to Working', 'ok-quiet-working-060', 'reach-quiet-working-060', range(61, 116), 4),
                  ('working-quiet-2', 'Working to Quiet', 'ok-working-quiet-060', 'reach-working-quiet-060', range(61, 116), 4)],
        'loop': [('working-2', 'Working', 'ok-loop', 'grip-B4', range(1, 299), 8)]}[sys.argv[1]]
runs = [(n, m, c, b, ([list(fr)[40]] if 'try' in sys.argv else list(fr)[i::k]), i) for n, m, c, b, fr, k in JOBS for i in range(1 if 'try' in sys.argv else k)]


def go(x):
    n, m, c, b, fr, i = x
    with (M / f'work/working/final-{n}-{i}.log').open('w') as log:
        return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '4', '--factory-startup', '--disable-autoexec', str(M / f'work/working/{b}.blend'),
                               '--python-exit-code', '1', '-P', str(M / 'render_approved.py'), '--', n, m, f'working/{c}/candidate.json', 'frames-shine', *map(str, fr)], stdout=log, stderr=subprocess.STDOUT).returncode


with ThreadPoolExecutor(4) as p:
    print('exit codes', list(p.map(go, runs)))
for n, *_ in JOBS:
    print(n, *(len(list((M / f'frames-shine/{n}-layers' / k).glob('*.png'))) for k in ('art', 'ink')))
