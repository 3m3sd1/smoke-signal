"""Write the clip with the ink fix, and confirm where and by how much it differs from version 3."""
import subprocess

import numpy as np
from PIL import Image

from finish import BG, OUT
from front import FRAMES
from ink_sheet import fixed, load

scene = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '588x448', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12',
                      '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT / 'Quiet-to-Attention-v3-ink.mp4')], stdin=subprocess.PIPE)
changed, last, steps = {}, None, {}
for f in FRAMES:
    d = OUT / 'frames' / (('quiet' if f < 120 else 'bridge' if f <= 162 else 'attention') + '-layers')
    q = OUT / f'frames-inkfix/{f:03d}.png'
    image = scene.copy()
    image.alpha_composite(Image.open(d / f'art/{f:03d}.png').convert('RGBA'), (196, 0))
    image.alpha_composite(Image.open(q if q.exists() else d / f'ink/{f:03d}.png').convert('RGBA'), (196, 0))
    small = image.convert('RGB').resize((588, 448), Image.Resampling.BOX)
    p.stdin.write(small.tobytes())
    now = np.asarray(fixed(f)).astype(int)
    if q.exists():
        y, x = np.nonzero(np.abs(now - np.asarray(load(f)).astype(int)).max(2) > 8)
        changed[f] = (len(x), int(x.min()), int(y.min()), int(x.max()), int(y.max()))
    area = np.asarray(small).astype(float)[170:230]
    if last is not None:
        steps[f] = round(float(np.abs(area - last).mean()), 2)
    last = area
p.stdin.close()
assert p.wait() == 0
print('changed pixels and area', changed)
print('picture change around each edge of the fix', {f: steps[f] for f in (103, 104, 105, 121, 122, 123, 229, 230, 231)})
