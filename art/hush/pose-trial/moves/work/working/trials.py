import subprocess,sys,json
from concurrent.futures import ThreadPoolExecutor
B="C:/Program Files/Blender Foundation/Blender 4.3/blender.exe"
E_,L_='quiet-working-060','working-quiet-060'
D1=[.06,-.12,-.09,-22,19,-6]; D2=[.09,-.12,-.10,-24,20,-4]
P1=[-.35,-.20,-.13,20,19,13]; P2=[-.33,-.21,-.16,21,20,12]; P3=[-.38,-.22,-.15,20,19,12]
R=[(n,dict(POT=q)) for q in (P1,P2,P3) for n in (E_,L_)]
def go(x):
    o=subprocess.run([B,'-b','-t','2','--factory-startup','--disable-autoexec','-P','working_moves.py','--',x[0],'draft',json.dumps(x[1])],capture_output=True,text=True,errors='replace').stdout
    return '\n'.join([x[0][:7]+' '+json.dumps(x[1])]+[l[:330] for l in o.splitlines() if l.startswith(('BEND','SHORT .L')) or 'Error' in l])
with ThreadPoolExecutor(6) as p:
    for r in p.map(go,R): print(r)
