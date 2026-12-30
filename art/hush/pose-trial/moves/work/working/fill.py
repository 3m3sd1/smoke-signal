"""DIAGNOSTIC ONLY: fills missing body-check readings from the nearest frame, so the other findings can be read. Never a pass."""
import json, math, sys
from collections import defaultdict
sys.path.insert(0, '../../body_checks')
from screen import screen_frames
G = defaultdict(list)
for n in ('quiet-working-060', 'working-quiet-060'):
    d = json.load(open(f'work/working/body-{n}/candidate.json')); F = d['frames']; names = d['names']
    ok = lambda v: v is not None and math.isfinite(v)
    row = [f if isinstance(f, list) else f.get('values', f) for f in F]; gone = {}
    keys = range(len(row[0])) if isinstance(row[0], list) else list(row[0])
    for k in keys:
        good = [i for i, r in enumerate(row) if not isinstance(r[k], (int, float, type(None))) or ok(r[k])]
        for i, r in enumerate(row):
            if i not in good and good:
                gone.setdefault(names[k] if isinstance(k, int) else k, []).append(i); r[k] = row[min(good, key=lambda j: abs(j - i))][k]
    print('missing', n, {k: v for k, v in gone.items()})
    json.dump(d, open(f'work/working/filled-{n}.json', 'w'))
    for x in screen_frames(d): G[n, x['kind'], x['metric'], round(x['limit'], 2)].append((x['frame'] - 61, round(x['value'], 2 if x['value'] < 5 else None)))
for k, v in G.items(): print('FILLED, NOT A PASS', *k, 'worst', max(v, key=lambda a: a[1]), 'frames', len(v))
