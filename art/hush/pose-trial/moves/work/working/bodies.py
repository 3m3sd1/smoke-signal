"""What the body check found on each move: python -B bodies.py NAME ..."""
import sys, collections
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W.parents[3]))
from body_checks.approved import measured
for n in sys.argv[1:]:
    b = next(p for p in (W / f'route/{n}.blend', W / f'reach-{n}.blend') if p.exists())
    d, f, gaps = measured(W / f'body/{n}/candidate.json', b)
    print('==', n, d['start'], d['end'], 'gaps', {k: (v[0], v[-1], len(v)) for k, v in gaps.items()})
    g = collections.defaultdict(list)
    for x in f: g[x['kind'], x['metric'], round(x['limit'], 3)].append((x['frame'] - d['start'], round(x['value'], 3 if x['value'] < 5 else None)))
    for k, v in g.items(): print('  ', *k, 'worst', max(v, key=lambda a: a[1]), 'frames', len(v), 'from', v[0][0], 'to', v[-1][0])
