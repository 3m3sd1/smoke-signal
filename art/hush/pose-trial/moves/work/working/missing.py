"""Which body-check readings are missing, and on which frames."""
import json, math
from collections import defaultdict
for n in ('quiet-working-060', 'working-quiet-060', 'loop'):
    try:
        d = json.load(open(f'work/working/body-{n}/candidate.json'))
    except OSError as e:
        print(n, 'not there yet'); continue
    bad = defaultdict(list)
    def walk(x, path, f):
        if x is None or isinstance(x, float) and not math.isfinite(x): bad[path].append(f)
        elif isinstance(x, dict): [walk(v, f'{path}/{k}', x.get('frame', f) if isinstance(x, dict) else f) for k, v in x.items()]
        elif isinstance(x, list): [walk(v, path, v.get('frame', f) if isinstance(v, dict) else f) for v in x]
    walk(d, '', None)
    print('==', n, list(d)[:12]); [print('  ', k[-80:], v[:12], len(v)) for k, v in list(bad.items())[:12]]
