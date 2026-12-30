"""Large stills of chosen moments: python closeups.py OUT.png NAME:u,u,u ... (u counts from the move's start)"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw
W = Path(__file__).resolve().parent; O = W / 'close'; O.mkdir(exist_ok=True)
src = (W / 'still.py').read_text().replace(',60\n', ',100\n').replace('samples=12', 'samples=24')
assert ',100\n' in src
(W / 'still_big.py').write_text(src)
jobs = [(a.split(':')[0], [int(x) for x in a.split(':')[1].split(',')]) for a in sys.argv[2:]]
fr = lambda n, u: int(n[-3:]) + 1 + u if 'working' in n else (int(n[-3:]) + u) % 298 + 1


def go(j):
    n, us = j
    b = W / (f'reach-{n}.blend' if 'working' in n else f'{n}.blend')
    return subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '2', '--factory-startup', '--disable-autoexec', str(b), '-P', str(W / 'still_big.py'), '--', str(O / n), *[str(fr(n, u)) for u in us]], capture_output=True).returncode


with ThreadPoolExecutor(3) as p:
    print(list(p.map(go, jobs)))
cells = [(n, u) for n, us in jobs for u in us]
c = 4; page = Image.new('RGB', (c * 470, -(-len(cells) // c) * 470), (190, 205, 200))
for i, (n, u) in enumerate(cells):
    x = Image.open(O / f'{n}-{fr(n, u):03d}.png').convert('RGBA')
    x = x.crop((40, 60, 680, 700)).resize((470, 470), Image.LANCZOS)
    page.paste(x, (i % c * 470, i // c * 470), x)
    ImageDraw.Draw(page).text((i % c * 470 + 6, i // c * 470 + 4), f'{n} u{u}', fill=(0, 0, 0))
page.save(W / sys.argv[1])
