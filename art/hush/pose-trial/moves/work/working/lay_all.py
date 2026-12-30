"""Build and check every start point of the moves that need no props: python lay_all.py [redo] [NAME ...]. Two at a time.
Then: python lay_all.py report"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re, shutil, subprocess, sys
M = Path(__file__).resolve().parents[2]; W = M / 'work/working'
AT = (7, 45, 82, 119, 156, 194, 231, 268)
GROUPS = {'quiet-attention': (AT, 43), 'quiet-landed': (AT, 100), 'attention-quiet': ((10, 47, 60, 84, 121, 159, 196, 233, 270), 35)}
ALL = [f'{g}-{n:03d}' for g, (v, _) in GROUPS.items() for n in v]
B = ['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '3', '--factory-startup', '--disable-autoexec']


def run(log, *a):
    with (W / log).open('w', encoding='utf8') as f:
        return subprocess.run([*B, *map(str, a)], stdout=f, stderr=subprocess.STDOUT, cwd=M).returncode


def one(n):
    assert shutil.disk_usage('C:/').free > 12e9, 'disk'
    if 'redo' in sys.argv or not (W / f'{n}.blend').exists():
        a = ('attention_quiet.py', '--', n[-3:]) if n.startswith('attention') else ('overlay.py', '--', n)
        if run(f'lay-build-{n}.log', '--python-exit-code', 1, '-P', *a):
            return n, 'BUILD FAILED'
    log = W / f'lay-{n}.log'
    if log.exists() and log.stat().st_mtime > (W / f'{n}.blend').stat().st_mtime and 'TURN Ankle.R' in log.read_text(encoding='utf8', errors='replace'):
        return n, 'ok'
    if run(f'lay-{n}.log', W / f'{n}.blend', '--python-exit-code', 1, '-P', W / 'lay_check.py', '--', n[-3:], GROUPS[n[:-4]][1]):
        return n, 'CHECK FAILED'
    return n, 'ok'


def read(n):
    t = (W / f'lay-{n}.log').read_text(encoding='utf8', errors='replace')
    b = (W / f'lay-build-{n}.log').read_text(encoding='utf8', errors='replace') if (W / f'lay-build-{n}.log').exists() else ''
    row = lambda k: [int(x) for x in re.search(rf'  {k} ([\d ]+)', t)[1].split()][1:-1]      # the first and last step belong to the loops' own neighbours
    return dict(hits={m[1]: (eval(m[2]), int(m[3])) for m in re.finditer(r"HIT '(.*?)' (\[[\d, ]*\]) most (\d+)", t)},
                turn={k: row(f'TURN {k}') for k in ('Head', 'Shoulder.L', 'Hand.L', 'Hand.R')}, feet=max(max(row(f'MOVE Ankle.{d}')) for d in 'LR'),
                join=re.findall(r'JOIN .*? off by ([\d.]+)', b))


if __name__ == '__main__':
    if 'report' not in sys.argv:
        names = [x for x in sys.argv[1:] if x != 'redo'] or ALL
        with ThreadPoolExecutor(3) as p:
            for r in p.map(one, names):
                print(*r, flush=True)
    for g, (v, _) in GROUPS.items():
        ref = read(f'{g}-119') if g != 'attention-quiet' else read(f'{g}-060')
        print('\n', g, 'reference turn', {k: max(x) for k, x in ref['turn'].items()}, 'hits', {k: (len(a), n) for k, (a, n) in ref['hits'].items()})
        for n in v:
            try:
                r = read(f'{g}-{n:03d}')
            except Exception as e:
                print(f'{n:03d}', 'NOT READY', repr(e)[:80]); continue
            new = {k: (a if len(a) < 9 else f'{a[0]}-{a[-1]} ({len(a)})', c) for k, (a, c) in r['hits'].items() if k not in ref['hits'] or len(a) > len(ref['hits'][k][0]) + 3 or c > 1.5 * ref['hits'][k][1] + 10}
            print(f'{n:03d}', 'turn', {k: max(x) for k, x in r['turn'].items()}, 'feet', r['feet'], 'join', r['join'], 'new', new)
