import json
from collections import defaultdict
for n in ('quiet-working-060','working-quiet-060'):
    d=json.load(open(f'work/working/screen-{n}.json')); print('==',n,d['status'],{k:str(v)[:200] for k,v in d.items() if k in('error','reason','missing','errors')})
    g=defaultdict(list)
    for x in d.get('findings',[]): g[x['kind'],x['metric'].replace('rig.',''),round(x['limit'],2)].append((x['frame']-61,round(x['value'],2 if x['value']<5 else None)))
    for k,v in g.items(): print(*k,v)
