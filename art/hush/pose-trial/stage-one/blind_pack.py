"""Neutral first-impression pages, one per clip: plays by itself after Start, no controls, then four questions. Loops play twice so the restart is seen.
Never send KEY.md, this script or any other project file to a viewer."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import base64
import hashlib
import sys

HERE = Path(__file__).resolve().parent
M = HERE.parent / 'moves'
sys.dont_write_bytecode = True
sys.path.insert(0, str(M))
import attention_finish as F

KEY = {'1': ('Attention', 'Attention-round-2.mp4', 2), '2': ('Landed', 'Landed-rough-12.mp4', 1),
       '3': ('Quiet', 'Quiet-round-3.mp4', 2), '4': ('Quiet to Attention lift', None, 1)}
for d in ('send', 'work'):
    (HERE / d).mkdir(exist_ok=True)
with ThreadPoolExecutor(8) as p:
    lift = list(p.map(F.frame, [('bridge', f) for f in range(120, 163)]))
F.M = HERE / 'work'
F.write('lift.mp4', lift)

page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Short clip</title><style>
body{margin:0;background:#16191f;color:#e9edf3;font:16px/1.5 "Segoe UI",system-ui,sans-serif;display:flex;flex-direction:column;align-items:center;gap:16px;padding:24px 12px}
video{width:588px;height:448px;background:#000;pointer-events:none}
form{width:min(588px,94vw);display:none;flex-direction:column;gap:12px}
label{display:flex;flex-direction:column;gap:4px}
textarea,input{font:inherit;color:inherit;background:#222833;border:1px solid #465061;border-radius:6px;padding:8px}
button{font:inherit;color:#fff;background:#2f7d5b;border:0;border-radius:6px;padding:10px 20px;cursor:pointer}
:focus-visible{outline:2px solid #8ecbff;outline-offset:2px}
p{margin:0;max-width:588px}
</style></head><body>
<p id="intro">You will see one short clip, without sound. Please watch it to the end on a computer screen, then answer four questions in your own words. There are no right or wrong answers.</p>
<video id="v" muted playsinline preload="auto" src="data:video/mp4;base64,DATA"></video>
<button id="start">Start</button>
<form id="f">
<label>What happened?<textarea rows="2"></textarea></label>
<label>What feeling came through?<textarea rows="2"></textarea></label>
<label>Which movement stood out most?<textarea rows="2"></textarea></label>
<label>Did anything look unnatural?<textarea rows="2"></textarea></label>
<label>Your initials<input></label>
<button type="button" id="copy">Copy my answers</button>
<p id="done" role="status">Nothing is sent from this page. Copy your answers and send them back yourself.</p>
</form>
<script>
const $=i=>document.getElementById(i),v=$('v');let left=PLAYS;
$('start').onclick=()=>{$('start').remove();v.play()};
v.onended=()=>{if(--left>0){v.currentTime=0;v.play()}else{$('intro').remove();v.remove();$('f').style.display='flex';$('f').querySelector('textarea').focus()}};
$('copy').onclick=async()=>{
 const t='Clip NUMBER\\n\\n'+[...document.querySelectorAll('label')].map(l=>l.firstChild.textContent+'\\n'+l.lastElementChild.value).join('\\n\\n')+'\\n\\nAnswered: '+new Date().toISOString();
 try{await navigator.clipboard.writeText(t);$('done').textContent='Copied. Paste it into a message to the person who sent you this.'}
 catch{const a=document.createElement('textarea');a.rows=12;a.value=t;$('done').replaceWith(a);a.select()}};
</script></body></html>'''
rows = []
for n, (route, clip, plays) in KEY.items():
    src = M / clip if clip else HERE / 'work/lift.mp4'
    text = page.replace('PLAYS', str(plays)).replace('NUMBER', n).replace('DATA', base64.b64encode(src.read_bytes()).decode())
    (HERE / f'send/Clip-{n}.html').write_text(text, encoding='utf8')
    rows.append(f'| {n} | {route} | {plays} | `{src.name}` | `{hashlib.sha256(src.read_bytes()).hexdigest()}` |')
(HERE / 'KEY.md').write_text('# Which clip is which\n\nPrivate. Never show this to a first-impression viewer.\n\n| Clip | Route | Plays | File | SHA-256 |\n|---|---|---|---|---|\n' + '\n'.join(rows) + '\n', encoding='utf8')
print('\n'.join(rows))
