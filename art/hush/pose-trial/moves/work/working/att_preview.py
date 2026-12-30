"""Plain preview: Working, Attention, Working. python att_preview.py [moves|out|back|loop] [write]. Not the finished look: no inner ink lines."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess, sys
import numpy as np
M = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(M))
W = M / 'work/working'; O = W / 'preview'
A, B = 'working-attention-060', 'attention-working-060'
RUNS = {'out': [(A, W / f'reach-{A}.blend', range(61, 116))], 'back': [(B, W / f'reach-{B}.blend', range(61, 116))],
        'loop': [('call', W / 'attention-ends.blend', [*range(116, 299), *range(1, 61)])]}
RUNS['moves'] = RUNS['out'] + RUNS['back']
want = [r for k in sys.argv[1:] if k in RUNS for r in RUNS[k]]
jobs = [(n, b, list(f)[i::k]) for n, b, f in want for k in [5 if len(f) > 99 else 5 // len(want) + 1] for i in range(k)]


def go(j):
    n, b, f = j
    return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '3', '--factory-startup', '--disable-autoexec', str(b), '-P', str(W / 'still.py'), '--', str(O / n), *map(str, f)], capture_output=True, text=True).returncode


for n in O.glob('*.png'):
    if any(n.name.startswith(r[0] + '-') for r in want):
        n.unlink()
with ThreadPoolExecutor(5) as p:
    print('exit', list(p.map(go, jobs)))
import working_finish as w
from PIL import ImageFilter


def edge(a):
    m = a.getchannel('A').point(lambda x: 255 if x > 127 else 0)
    ring = w.Image.fromarray(np.asarray(m.filter(ImageFilter.MaxFilter(5))) - np.asarray(m.filter(ImageFilter.MinFilter(5)))).filter(ImageFilter.GaussianBlur(.7))
    line = w.Image.new('RGBA', a.size, (34, 62, 46, 0)); line.putalpha(ring); return line


def pic(n, f):
    a = w.Image.open(O / f'{n}-{f:03d}.png').convert('RGBA').resize((784, 896), w.Image.Resampling.LANCZOS)
    big = w.back.copy(); big.alpha_composite(w.outlined(a, edge(a)), (196, 0))
    return big.convert('RGB').resize((588, 448), w.Image.Resampling.BOX)


def sheet(n, fr, out):
    fr = [f for f in fr if (O / f'{n}-{f:03d}.png').exists()]
    page = w.Image.new('RGB', (6 * 330, 4 * 336))
    for i, f in enumerate(fr[:24]):
        page.paste(pic(n, f).crop((74, 0, 514, 448)).resize((330, 336)), (i % 6 * 330, i // 6 * 336))
    page.save(W / out)


sheet(A, [61, 63, 65, 68, 70, 72, 74, 76, 78, 80, 83, 86, 88, 90, 92, 94, 95, 96, 98, 100, 102, 104, 108, 115], 'att-out.png')
sheet(B, [61, 63, 64, 65, 66, 67, 68, 69, 70, 72, 75, 78, 81, 84, 87, 90, 93, 96, 99, 102, 105, 108, 111, 115], 'att-back.png')
if 'write' in sys.argv:
    order = [*(('k', f) for f in range(16, 61)), *((A, f) for f in range(61, 116)), *(('call', f) for f in [*range(116, 299), *range(1, 61)]), *((B, f) for f in range(61, 116)), *(('k', f) for f in range(116, 161))]
    with ThreadPoolExecutor(8) as p:
        P = list(p.map(lambda x: pic(*x), order))
    s = [float(np.abs(np.asarray(a, int) - np.asarray(b, int)).mean()) for a, b in zip(P, P[1:])]
    print('usual', round(float(np.median(s)), 2), 'most', round(max(s), 2), 'joins', [round(s[i - 1], 2) for i in (45, 100, 343, 398)])
    w.write('Working-Attention-Working-preview.mp4', P)
