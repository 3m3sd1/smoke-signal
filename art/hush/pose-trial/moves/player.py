"""One HTML file that loops clips, with the clips inside it. player.py OUT.html "Label=CLIP.mp4" [...]   The first clip opens first.
Options: --title=TEXT, and --part=LABEL,FROM,TO in seconds (repeat; replaces the Landed parts)."""
import base64
import html
from pathlib import Path
import sys

out, *clips = sys.argv[1:]
title = next((c[8:] for c in clips if c.startswith('--title=')), 'Landed player')
parts = [c[7:].split(',') for c in clips if c.startswith('--part=')] or [('Raise and pumps', '0.5', '2.1'), ('Jump', '1.9', '3')]
clips = [c for c in clips if not c.startswith('--')]
clips = [c.split('=', 1) for c in clips]
options = ''.join(f'<option value="{i}">{html.escape(n)}</option>' for i, (n, _) in enumerate(clips))
data = ',\n'.join('"data:video/mp4;base64,' + base64.b64encode(Path(p).read_bytes()).decode() + '"' for _, p in clips)
page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>TITLE</title>
<style>
body{margin:0;background:#16191f;color:#e9edf3;font:15px/1.4 "Segoe UI",sans-serif;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
video{max-width:96vw;max-height:74vh;border-radius:6px;background:#000;cursor:pointer}
.row{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;justify-content:center;padding:0 12px}
button,select{font:inherit;color:inherit;background:#2a303a;border:1px solid #465061;border-radius:6px;padding:6px 12px;cursor:pointer}
button[aria-pressed=true]{background:#2f7d5b;border-color:#4fae84}
button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid #8ecbff;outline-offset:2px}
#bar{width:min(900px,92vw);accent-color:#4fae84}
#time{font-variant-numeric:tabular-nums;min-width:11ch}
small{color:#a4adba}
</style></head><body>
<video id="v" muted playsinline></video>
<input id="bar" type="range" min="0" max="1000" value="0" aria-label="Position">
<div class="row">
<button id="play">Pause</button><button id="loop" aria-pressed="true">Loop</button>
<span class="row" id="speeds"><button data-s="1" aria-pressed="true">Normal</button><button data-s="0.5">Half</button><button data-s="0.25">Quarter</button></span>
<select id="part" aria-label="Part to play"><option value="0,99">Whole clip</option>PARTS</select>
<select id="clip" aria-label="Clip">OPTIONS</select><span id="time"></span></div>
<small>Space plays or pauses. Left and right arrows step one frame.</small>
<script>
const clips=[DATA];
const $=i=>document.getElementById(i),v=$('v'),F=1/30;let loop=true,from=0,to=99,speed=1;
const end=()=>Math.min(to,v.duration||99);
const go=()=>v.play().catch(()=>{});
function load(i){v.src=clips[i];v.onloadedmetadata=()=>{v.playbackRate=speed;v.currentTime=from;go()}}
function finish(){if(loop){v.currentTime=from;go()}else v.pause()}
v.onended=finish;
v.onplay=v.onpause=()=>$('play').textContent=v.paused?'Play':'Pause';
function toggle(){if(v.paused){if(v.currentTime>=end()-F)v.currentTime=from;go()}else v.pause()}
$('play').onclick=v.onclick=toggle;
$('loop').onclick=e=>{loop=!loop;e.currentTarget.setAttribute('aria-pressed',loop)};
$('speeds').onclick=e=>{if(!e.target.dataset.s)return;speed=v.playbackRate=+e.target.dataset.s;for(const b of $('speeds').children)b.setAttribute('aria-pressed',b===e.target)};
$('part').onchange=e=>{[from,to]=e.target.value.split(',').map(Number);v.currentTime=from;go()};
$('clip').onchange=e=>load(+e.target.value);
$('bar').oninput=e=>{v.pause();v.currentTime=from+(end()-from)*e.target.value/1000};
addEventListener('keydown',e=>{if(e.target.tagName==='SELECT')return;
 if(e.code==='Space'){e.preventDefault();if(document.activeElement)document.activeElement.blur();toggle()}
 if(e.code==='ArrowLeft'||e.code==='ArrowRight'){e.preventDefault();v.pause();v.currentTime=Math.max(0,Math.min(v.duration-F/2,v.currentTime+(e.code==='ArrowLeft'?-F:F)))}});
(function tick(){if(v.duration){if(!v.paused&&to<v.duration&&v.currentTime>=to)finish();
 if(document.activeElement!==$('bar')||!v.paused)$('bar').value=1000*(v.currentTime-from)/(end()-from);
 $('time').textContent=v.currentTime.toFixed(2)+' / '+v.duration.toFixed(2)+' s'}requestAnimationFrame(tick)})();
load(0);
</script></body></html>'''
Path(out).write_text(page.replace('TITLE', html.escape(title)).replace('PARTS', ''.join(f'<option value="{a},{b}">{html.escape(n)}</option>' for n, a, b in parts)).replace('OPTIONS', options).replace('DATA', data), encoding='utf8')
print(out, round(Path(out).stat().st_size / 1e6, 1), 'MB')
