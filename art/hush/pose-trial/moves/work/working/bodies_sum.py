import re,collections,sys
g=collections.defaultdict(dict); gaps={}; n=None
for l in open(sys.argv[1],encoding='utf8'):
    if l.startswith('=='): n=l.split()[1]; gaps[n]=l.split('gaps')[1].strip(); continue
    m=re.match(r'\s+(\w+ \w+) (\S+) (\S+) worst \((\d+), ([\d.]+)\) frames (\d+)',l)
    k=(n[:-4],m[1]); g[k][n[-3:]]=max(g[k].get(n[-3:],(0,'',0)),(float(m[5]),m[2],int(m[4])))
for k,v in sorted(g.items()): print(*k,len(v),'| 060',v.get('060'),'| worst',sorted(((*a,b) for b,a in v.items()),reverse=True)[:3])
for n,x in gaps.items(): print(n,{re.sub('hips.hem.','',a):b for a,b in re.findall(r"'([\w.]+)': \(\d+, \d+, (\d+)\)",x)},end='; ')
