"""Whole-body capture of many scenes, six at a time: python -B body_all.py A=B ... Each capture is made once; A and B are checked against each other.
Uses run.py's own capture and publish, so the evidence is the same as from run.py. Finished ones are kept."""
import sys, json, shutil, types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W.parents[3]))
from body_checks import run
from body_checks.gate import revision, PROFILE
assert shutil.disk_usage('C:/').free > 12e9
STAMP = revision(); MARK = json.dumps(STAMP, sort_keys=True)
path = lambda n: next(p for p in (W / f'route/{n}.blend', W / f'reach-{n}.blend', W / f'{n}.blend') if p.exists())
def grab(n):
    out = W / f'body/{n}'; f = out / 'candidate.json'
    if f.exists() and (out / 'stamp').read_text() == MARK and json.loads(f.read_text())['sha256'] == run.digest(path(n)): return n
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    a = types.SimpleNamespace(out=out, blender='C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', threads=2, mode='matched', loop=False)
    d = run.capture(path(n), 'candidate', a)
    assert d['rules'] == PROFILE and d['names'] == sorted(PROFILE)
    f.write_text(json.dumps(d, allow_nan=False), encoding='utf8'); (out / 'stamp').write_text(MARK); print(n, 'captured', flush=True); return n
pairs = [x.split('=') for x in sys.argv[1:]]
names = list(dict.fromkeys(n for p in pairs for n in p))
with ThreadPoolExecutor(6) as pool: list(pool.map(grab, names))
assert revision() == STAMP
for a, b in pairs:
    for me, other in ((a, b), (b, a)):
        o = W / f'body/{me}'; shutil.copy(W / f'body/{other}/candidate.json', o / 'reference.json')
        run.publish(o, json.loads((o / 'reference.json').read_text()), json.loads((o / 'candidate.json').read_text()), False, STAMP)
print('done', len(names))
