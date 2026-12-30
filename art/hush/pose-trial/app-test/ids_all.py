"""ids.py for every sleep and fly picture, six Blenders at a time. Finished ones are kept, broken ones are made again."""
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

H = Path(__file__).resolve().parent
K = H.parents[1] / 'sleep-katana'
B = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'


def whole(p):
    return p.exists() and p.read_bytes()[-12:].find(b'IEND') >= 0


def left():
    return [(c, f) for c, n in (('loop', 108), ('gag', 226)) for f in range(1, n + 1) if not whole(H / f'sleep-line/ids/{c}/{f:03d}.png')]


def go(j):
    c, f = j
    if not f:
        return 0
    r = subprocess.run([B, '-b', '-t', '3', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1', str(K / f'm8/{c}.blend'), '-P', str(H / 'ids.py'), '--', str(H / f'sleep-line/ids/{c}'), *map(str, f)],
                       capture_output=True, text=True, errors='replace')
    if r.returncode or 'DONE' not in r.stdout:
        print(c, f[0], 'exit', r.returncode, (r.stdout + r.stderr)[-400:], flush=True)
    return r.returncode


todo = left()
print('to do', len(todo), 'free GB', shutil.disk_usage('C:/').free // 10**9, flush=True)
jobs = [(c, [f for x, f in todo if x == c][i::3]) for c in ('loop', 'gag') for i in range(3)]
with ThreadPoolExecutor(6) as p:
    list(p.map(go, jobs))
print('still missing', len(left()))
sys.exit(bool(left()))
