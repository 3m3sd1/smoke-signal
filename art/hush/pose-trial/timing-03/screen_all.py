"""Whole-body comparison against the earlier v6 scenes, then the absolute screen. New output folder per run: screen_all.py NAME"""
from pathlib import Path
import json
import subprocess
import sys

OUT = Path(__file__).resolve().parent
HUSH = OUT.parents[1]
SRC = OUT.parent / 'v6/context'
run = sys.argv[1]
jobs = []
for r in sys.argv[2:] or ('quiet', 'bridge', 'attention'):
    d = OUT / 'work' / f'body-{run}-{r}'
    jobs.append((r, d, subprocess.Popen([sys.executable, '-B', str(HUSH / 'body_checks/run.py'), str(SRC / f'{r}-context.blend'), str(OUT / f'{r}-context.blend'),
                                         '--threads', '3', '--out', str(d)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
for r, d, p in jobs:
    text = p.communicate()[0]
    print('==', r, 'exit', p.returncode, text.strip()[-300:])
    s = OUT / 'work' / f'screen-{run}-{r}.json'
    q = subprocess.run([sys.executable, '-B', str(HUSH / 'body_checks/screen.py'), str(d / 'candidate.json'), '--candidate', str(OUT / f'{r}-context.blend'), '--out', str(s)], capture_output=True, text=True)
    print(q.stdout[-300:], q.stderr[-300:])
