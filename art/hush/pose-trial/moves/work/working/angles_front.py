"""Runs angles_cut2.py on the nine moves, prints it, and puts the finished front pictures of the suspicious poses on one page."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
W = Path(__file__).resolve().parent; M = W.parents[1]; sys.path[:0] = [str(M)]
from ground import outlined
from PIL import Image
P = json.loads((W / 'angles/poses.json').read_text())


def go(n):
    f = next(p for p in (W / f'route/{n}.blend', W / f'reach-{n}.blend') if p.exists())
    return n, subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '3', '--factory-startup', '--disable-autoexec', str(f), '--python-exit-code', '1', '-P', str(W / 'angles_cut2.py'), '--', n], capture_output=True).returncode


with ThreadPoolExecutor(5) as t: print([x for x in t.map(go, P) if x[1]], 'failed;  [faces, of those seen from the front, width]')
for n in P:
    for f, r in json.loads((W / f'angles/cut2-{n}.json').read_text()).items(): print(n, f, r)
page = Image.new('RGB', (1600, 910))
for i, (n, f) in enumerate((('quiet-working-097', 132), ('working-quiet-099', 113), ('working-attention-079', 114), ('working-attention-079', 105), ('attention-working-060', 82), ('quiet-working-097', 119), ('quiet-landed-119', 152), ('nod-060', 256))):
    a, k = (Image.open(q).convert('RGBA') for q in (M / f'frames-shine/{n}-layers/art/{f:03d}.png', M / f'frames-finals-ink/{n}/{f:03d}.png'))
    b = Image.new('RGBA', a.size, (150, 175, 155, 255)); b.alpha_composite(outlined(a, k)); d = (a.width - 784) // 2
    page.paste(b.crop((150 + d, 330, 650 + d, 896)).resize((400, 453), Image.LANCZOS).convert('RGB'), (i % 4 * 400, i // 4 * 455))
page.save(W / 'angles/front.png')
