from pathlib import Path
import json
M=Path(__file__).resolve().parents[1]
T=json.load(open(M/'work/ink-marks-9.json'))
near=[tuple(t[0][:3]) for t in T if len(t)>13 and 148<=t[0][0]<=156 and t[-1][0]<=168 and 330<t[0][1]<385 and 435<t[0][2]<475]
print('long scarf run', near)
s=(M/'ink_clean_8.py').read_text(encoding='utf8')
i=s.index('STRAY = {'); j=s.index('runs = [')
L=[(123,569,546),(126,301,443),(126,386,577),(135,407,378),(135,404,380),(138,398,376),(142,434,368),(155,338,462),(162,496,589),(164,362,460),(166,487,424),(169,457,350),(169,454,352),(169,449,353),(170,458,347),(171,449,349),(171,445,350),(173,596,479),(176,342,459),(177,322,450),(181,323,418),(183,344,413),(184,402,552),(186,308,415)]+near
s=s[:i]+'STRAY = {'+',\n         '.join(', '.join(map(str,L[k:k+7])) for k in range(0,len(L),7))+'}\n'+s[j:]
for a,b in (('frames-8','frames-9'),('ink-marks-8','ink-marks-9'),('finish.py 8-ink','finish.py 9-ink'),('ink_find8','ink_find9'),('rough 8','rough 9')): s=s.replace(a,b)
(M/'ink_clean_9.py').write_text(s,encoding='utf8')
