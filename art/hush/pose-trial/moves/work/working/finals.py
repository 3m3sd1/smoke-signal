"""Finished look for every accepted move, four Blenders at a time. Finished pictures are kept, so it can be stopped and started again.
python -B finals.py record | try | run | left      (from any folder)
Motions are named in body_checks/approved_motions.json; render_approved.py refuses a scene that is not the accepted one."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json, shutil, subprocess, sys, time
W = Path(__file__).resolve().parent; M = W.parents[1]; HUSH = M.parents[1]
sys.path.insert(0, str(HUSH))
T = {'quiet-working': ('Quiet to Working', (23, 60, 97, 134, 172, 209, 246, 283), 55),
     'working-quiet': ('Working to Quiet', (0, 20, 40, 60, 79, 99, 119, 139, 159, 179, 199, 219, 238, 258, 278), 55),
     'working-attention': ('Working to Attention', (0, 20, 40, 60, 79, 99, 119, 139, 159, 179, 199, 219, 238, 258, 278), 55),
     'attention-working': ('Attention to Working', (23, 60, 97, 134, 172, 209, 246, 283), 55),
     'quiet-attention': ('Quiet to Attention', (7, 45, 82, 119, 156, 194, 231, 268), 43),
     'attention-quiet': ('Attention to Quiet', (10, 47, 84, 121, 159, 196, 233, 270), 35),
     'quiet-landed': ('Landed', (7, 45, 82, 119, 156, 194, 231, 268), 100),
     'nod': ('Nodding off', (60,), 238), 'wake': ('Waking up', (60,), 171)}
MOVES = [(f'{r}-{n:03d}', f'{t} {n:03d}', range(n + 1, n + 1 + c)) for r, (t, ns, c) in T.items() for n in ns]
MOVES.append(('nod-end-060', 'Nodding off end 060', range(1, 18)))       # the last 17 nod frames wrap past 298, where route/nod-060 is not exact
MOVES = [(n, {'Quiet to Working 060': 'Quiet to Working', 'Working to Quiet 060': 'Working to Quiet'}.get(m, m), fr) for n, m, fr in MOVES]
scene = lambda n: next(p for p in (W / f'route/{n}.blend', W / f'reach-{n}.blend') if p.exists())
have = lambda n, f: all((M / f'frames-shine/{n}-layers/{k}/{f:03d}.png').exists() for k in ('art', 'ink'))
WORDS = {'Nodding off': 'It works', 'Nodding off end': 'It works', 'Waking up': 'They work'}


def record():
    from body_checks.approved import BOOK, record as put
    known = json.loads(BOOK.read_text(encoding='utf8'))
    for n, name, _ in MOVES:
        if name in known: continue
        both = 'working' in n
        words = 'They work; yes, start the finished renders (asked with the wrist, cuff and robe findings)' if both else WORDS.get(name[:-4], 'They work')
        print(name, put(name, W / f'body/{n}/candidate.json', scene(n), words, '2026-12-29', ('cuff eccentricity', 'wrist deflection') if both else (), ('hips.hem.',) if both else ()), flush=True)


def go(x):
    n, name, fr, i = x
    fr = [f for f in fr if not have(n, f)]
    if not fr: return 0
    assert shutil.disk_usage('C:/').free > 12e9, 'disk'
    t = time.time()
    with (W / f'finals/{n}-{i}.log').open('w') as log:
        c = subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '4', '--factory-startup', '--disable-autoexec', str(scene(n)), '--python-exit-code', '1',
                            '--python-expr', f'import sys; sys.dont_write_bytecode = True; sys.path.insert(0, {str(M)!r}); import roll_ends; print("ROLL", roll_ends.install())',
                            '-P', str(M / 'render_approved.py'), '--', n, name, f'working/body/{n}/candidate.json', 'frames-shine', *(['wide=864'] if 'working' in n else []), *map(str, fr)], stdout=log, stderr=subprocess.STDOUT).returncode
    print(time.strftime('%H:%M'), n, i, 'exit', c, len(fr), 'frames', round(time.time() - t), 's', flush=True)
    return c


def main(what):
    if what == 'record': return record()
    todo = {n: [f for f in fr if not have(n, f)] for n, _, fr in MOVES}
    print('left', sum(map(len, todo.values())), 'of', sum(len(fr) for *_, fr in MOVES), flush=True)
    if what == 'left': return
    (W / 'finals').mkdir(exist_ok=True)
    if what == 'try': jobs = [(n, m, [fr[27]], 'try') for n, m, fr in MOVES if n[:-4] in T and n in ('working-quiet-060', 'quiet-working-060', 'working-quiet-000', 'attention-working-246')]
    else: jobs = [(n, m, todo[n][i::k], i) for n, m, _ in MOVES for k in [max(1, round(len(todo[n]) / 28))] for i in range(k) if todo[n]]
    with ThreadPoolExecutor(4) as p: bad = [j[0] for j, c in zip(jobs, p.map(go, jobs)) if c]
    print('failed', bad, 'left', sum(not have(n, f) for n, _, fr in MOVES for f in fr), flush=True)
    sys.exit(bool(bad))


if __name__ == '__main__': main(sys.argv[1])
