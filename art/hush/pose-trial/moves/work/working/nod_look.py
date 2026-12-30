"""Builds nod-060, then a sheet of the listed move frames: python work/working/nod_look.py OUT.png u u u ... [keep: do not rebuild]"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw

W = Path(__file__).resolve().parent
B = ['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '2', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1']
out, *u = [x for x in sys.argv[1:] if x != 'keep']
if 'keep' not in sys.argv:
    r = subprocess.run([*B, '-P', str(W.parents[1] / 'nod.py'), '--', '060'], capture_output=True, text=True, errors='replace')
    print('\n'.join(x for x in (r.stdout + r.stderr).splitlines() if x.startswith(('ARM', 'SAVED')) or 'Error' in x or 'line ' in x))
    if r.returncode:
        sys.exit(1)
O = W / 'nodlook'
O.mkdir(exist_ok=True)
u = list(map(int, u))
for p in O.glob('n-*.png'):
    p.unlink()
with ThreadPoolExecutor(3) as pool:
    list(pool.map(lambda i: subprocess.run([*B, str(W / 'nod-060.blend'), '-P', str(W / 'still.py'), '--', str(O / 'n'), *(str(61 + x) for x in u[i::3])], capture_output=True), range(3)))
c = 7
page = Image.new('RGB', (c * 280, -(-len(u) // c) * 320), (190, 205, 200))
d = ImageDraw.Draw(page)
for i, x in enumerate(u):
    m = Image.open(O / f'n-{61 + x:03d}.png').convert('RGBA').resize((280, 320))
    page.paste(m, (i % c * 280, i // c * 320), m)
    d.text((i % c * 280 + 6, i // c * 320 + 4), str(x), fill=(0, 0, 0))
page.save(W / out)
