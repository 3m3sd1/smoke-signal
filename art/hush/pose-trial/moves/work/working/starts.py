"""Build and check every start point, four at a time: python starts.py [redo] [out|back|NAME ...]. Finished steps are kept unless redo (moves only)."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil, subprocess, sys
M = Path(__file__).resolve().parents[2]; W = M / 'work/working'
LEARNT_AFTER = 1798472280     # brush paths found since the hood check (29 December, 02:38) are still right
OUT = [f'working-attention-{n:03d}' for n in (0, 20, 40, 60, 79, 99, 119, 139, 159, 179, 199, 219, 238, 258, 278)]
BACK = [f'attention-working-{n:03d}' for n in (23, 60, 97, 134, 172, 209, 246, 283)]
TO_WORK = [n.replace('attention', 'quiet') for n in BACK]
TO_QUIET = [n.replace('attention', 'quiet') for n in OUT]
B = ['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '2', '--factory-startup', '--disable-autoexec']


def run(log, *a):
    with (W / log).open('w', encoding='utf8') as f:
        return subprocess.run([*B, *map(str, a)], stdout=f, stderr=subprocess.STDOUT, cwd=M).returncode


def one(n):
    assert shutil.disk_usage('C:/').free > 12e9, 'disk'
    base = n.replace('attention', 'quiet')
    if not (W / f'{base}.blend').exists():
        if run(f'base-{base}.log', '--python-exit-code', 1, '-P', 'start_base.py', '--', base):
            return n, 'BASE FAILED'
    out = W / f'reach-{n}.blend'
    script = 'attention_moves.py' if 'attention' in n else 'quiet_moves.py'
    if not n.endswith('060') and ('redo' in sys.argv or not out.exists() or out.stat().st_mtime < (M / 'attention_moves.py').stat().st_mtime):       # 060 is accepted: never rebuilt here
        over = W / f'over-{n}.json'
        learnt = over.exists() and out.exists() and out.stat().st_mtime > over.stat().st_mtime > 1 and '"tip"' in over.read_text() and out.stat().st_mtime > LEARNT_AFTER
        if not learnt:
            over.unlink(missing_ok=True)
        for i in range(0 if learnt else 6):            # find how far the brush must rise over the roll
            if run(f'over-{n}.log', '--python-exit-code', 1, '-P', script, '--', n, 'draft', '{}', 'over'):
                return n, 'DRAFT FAILED'
        if run(f'reach-{n}.log', '--python-exit-code', 1, '-P', script, '--', n):
            return n, 'MOVE FAILED'
    log = W / f'check-{n}.log'
    if log.exists() and log.stat().st_mtime > out.stat().st_mtime and 'SPEED elbow.R' in log.read_text(encoding='utf8', errors='replace'):
        return n, 'ok'
    if run(f'check-{n}.log', out, '--python-exit-code', 1, '-P', 'working_moves_check.py'):
        return n, 'CHECK FAILED'
    return n, 'ok'


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != 'redo']
    names = (OUT if 'out' in a else []) + (BACK if 'back' in a else []) + (TO_WORK if 'towork' in a else []) + (TO_QUIET if 'toquiet' in a else []) + [x for x in a if '-' in x]
    with ThreadPoolExecutor(6) as p:
        for r in p.map(one, names):
            print(*r, flush=True)
