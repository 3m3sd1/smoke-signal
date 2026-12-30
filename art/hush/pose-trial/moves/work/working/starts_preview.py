"""Preview of chosen start points, one after another: python starts_preview.py [keep] NAME ... Each is 20 loop frames, the move, 20 loop frames."""
import base64, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import ImageDraw, ImageFilter, ImageFont
M = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(M))
import working_finish as w
W = M / 'work/working'; O = W / 'preview'
names = [n for n in sys.argv[1:] if n != 'keep']
wrap = lambda f: (f - 1) % 298 + 1


def render(j):
    n, fr = j
    return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '3', '--factory-startup', '--disable-autoexec', str(W / f'reach-{n}.blend'), '-P', str(W / 'still.py'), '--', str(O / n), *map(str, fr)], capture_output=True).returncode


span = {n: range(int(n[-3:]) + 1, int(n[-3:]) + 56) for n in names}
if 'keep' not in sys.argv:
    with ThreadPoolExecutor(5) as p:
        print('exit', list(p.map(render, [(n, list(span[n])[i::3]) for n in names if not n.endswith('060') for i in range(3)])))


def edge(a):
    m = a.getchannel('A').point(lambda x: 255 if x > 127 else 0)
    ring = w.Image.fromarray(np.asarray(m.filter(ImageFilter.MaxFilter(5))) - np.asarray(m.filter(ImageFilter.MinFilter(5)))).filter(ImageFilter.GaussianBlur(.7))
    line = w.Image.new('RGBA', a.size, (34, 62, 46, 0)); line.putalpha(ring); return line


font = ImageFont.truetype('arial.ttf', 17)


def pic(x):
    n, f, label = x
    a = w.Image.open(O / f'{n}-{f:03d}.png').convert('RGBA').resize((784, 896), w.Image.Resampling.LANCZOS)
    big = w.back.copy(); big.alpha_composite(w.outlined(a, edge(a)), (196, 0))
    small = big.convert('RGB').resize((588, 448), w.Image.Resampling.BOX)
    ImageDraw.Draw(small).text((10, 422), label, fill=(34, 62, 46), font=font)
    return small


order, parts, cut = [], [], []
for i, n in enumerate(names):
    out = n.startswith('working'); a, b = ('k', 'call') if out else ('call', 'k')
    label = f"{i + 1}. {'Stops writing' if out else 'Back to work'}{', the one you approved' if n.endswith('060') else ''}"
    s = span[n]; at = len(order)
    order += [*((a, wrap(f), label) for f in range(s[0] - 20, s[0])), *((n, f, label) for f in s), *((b, wrap(f), label) for f in range(s[-1] + 1, s[-1] + 21))]
    parts.append((label, at / 30, len(order) / 30)); cut += [at + 20, at + 75]
with ThreadPoolExecutor(8) as p:
    P = list(p.map(pic, order))
s = [float(np.abs(np.asarray(a, int) - np.asarray(b, int)).mean()) for a, b in zip(P, P[1:])]
print('usual', round(float(np.median(s)), 2), 'joins', [round(s[c - 1], 2) for c in cut])
w.write('Start-points-preview.mp4', P)
t = (M / 'Working-player.html').read_text(encoding='utf8')
a, b = t.index('const clips=['), t.index('const $=')
t = t[:a] + 'const clips=["data:video/mp4;base64,' + base64.b64encode((M / 'Start-points-preview.mp4').read_bytes()).decode() + '"];\n' + t[b:]
t = t.replace('<title>Working player</title>', '<title>Start points: preview player</title>')
t = re.sub(r'<select id="part".*?</select>', '<select id="part" aria-label="Part to play"><option value="0,99">All of them</option>' + ''.join(f'<option value="{x:.2f},{y - .03:.2f}">{l}</option>' for l, x, y in parts) + '</select>', t, flags=re.S)
t = re.sub(r'<select id="clip".*?</select>', '<select id="clip" aria-label="Clip" hidden><option value="0">Preview</option></select>', t, flags=re.S)
(M / 'Start-points-preview-player.html').write_text(t, encoding='utf8', newline='\n')
rows = [n for n in names if not n.endswith('060')]
page = w.Image.new('RGB', (8 * 250, len(rows) * 255))
for r, n in enumerate(rows):
    for c, u in enumerate((3, 9, 13, 17, 21, 25, 29, 34) if n.startswith('working') else (4, 12, 20, 23, 26, 29, 33, 40)):
        page.paste(pic((n, span[n][u], str(u))).crop((74, 0, 514, 448)).resize((250, 255)), (c * 250, r * 255))
page.save(W / 'starts-sheet.png')
print('parts', parts)
