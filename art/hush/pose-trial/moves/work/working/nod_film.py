"""Pictures, contacts, clip, strip and player for nodding off: python work/working/nod_film.py [film: use the pictures that are there]"""
import base64
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import sys

W = Path(__file__).resolve().parent
only = 'film' in sys.argv
sys.argv = ['review.py', 'none']
sys.path[:0] = [str(W), str(W.parents[1])]
import review as r

N, COUNT, START = 'nod-060', 225, 60
FR = [r.wrap(START + 1 + u) for u in range(COUNT)]
B = ['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '2', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1', str(W / f'{N}.blend')]


def shots(i):
    return subprocess.run([*B, '-P', str(W / 'still.py'), '--', str(r.O / N), *map(str, FR[i::5])], capture_output=True).returncode


def contacts(i):
    a = i * 75
    out = subprocess.run([*B, '-P', str(W / 'lay_check.py'), '--', str(START + a), str(min(75, COUNT - a))], capture_output=True, text=True, errors='replace').stdout
    return a, [x for x in out.splitlines() if x.startswith('  HIT')]


if not only:
    with ThreadPoolExecutor(8) as pool:
        a, b = pool.map(shots, range(5)), pool.map(contacts, range(3))
        print('render exit codes', list(a))
        for at, hits in b:
            for h in hits:
                name, rest = h[6:].split(' [', 1)
                u, most = rest.split('] most ')
                print('  touch', name, [int(x) + at for x in u.split(',')], 'most', most)
order = [*(('q', r.wrap(START - 29 + j), 0, '') for j in range(30)), *((N, f, u, '') for u, f in enumerate(FR))]
steps = r.write('Nodding-off-2.mp4', order)
print('join', round(steps[30], 2), 'usual', round(sorted(steps)[len(steps) // 2], 2))
pick = [0, 16, 30, 38, 46, 56, 72, 84, 100, 110, 118, 130, 144, 156, 168, 180, 190, 198, 206, 214, 224]
page = r.w.Image.new('RGB', (7 * 280, 3 * 285))
for i, u in enumerate(pick):
    page.paste(r.pic((N, FR[u], u, str(u))).crop((74, 0, 514, 448)).resize((280, 285)), (i % 7 * 280, i // 7 * 285))
page.save(W / 'nod-strip.png')
t = (r.M / 'Working-player.html').read_text(encoding='utf8')
a, b = t.index('const clips=['), t.index('const $=')
t = t[:a] + 'const clips=["data:video/mp4;base64,' + base64.b64encode((r.M / 'Nodding-off-2.mp4').read_bytes()).decode() + '"];\n' + t[b:]
parts = [('All of it', 0, 9999), ('First sink', 1.5, 3.9), ('Second sink and stir', 3.9, 6.8), ('Falls asleep', 6.6, 8.5)]
for old, new in (('<title>Working player</title>', '<title>Nodding off</title>'), ("$('clip').onchange=e=>load(+e.target.value);", '')):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
t, n = re.subn(r'<select id="part".*?</select>\s*<select id="clip".*?</select>', lambda _: '<select id="part" aria-label="Part">' + ''.join(f'<option value="{x},{y}">{l}</option>' for l, x, y in parts) + '</select>', t, flags=re.S)
assert n == 1
(r.M / 'Nodding-off-player.html').write_text(t, encoding='utf8', newline='\n')
print('player', round(len(t) / 1e6, 1), 'MB')
