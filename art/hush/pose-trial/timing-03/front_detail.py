"""Close-ups for the delivered-camera check, plus the path of the scarf tail tip."""
import numpy as np
from PIL import Image, ImageDraw

from front import FRAMES, SHEETS, font, load


def sheet(name, box, frames, cols, scale):
    w, h = int((box[2] - box[0]) * scale), int((box[3] - box[1]) * scale)
    rows = -(-len(frames) // cols)
    page = Image.new('RGB', (cols * w, rows * h), (22, 26, 33))
    for k, f in enumerate(frames):
        at = (k % cols * w, k // cols * h)
        page.paste(load(f).crop(box).resize((w - 3, h - 3), Image.Resampling.LANCZOS), at)
        ImageDraw.Draw(page).text((at[0] + 4, at[1]), str(f), fill='black', font=font)
    page.save(SHEETS / f'{name}.png')
    print(name, page.size)


sheet('neck', (200, 330, 560, 520), [61, 90, 119, 124, 128, 131, 134, 138, 141, 144, 145, 146, 148, 151, 156, 162, 180, 200, 225, 245], 5, 1.05)
sheet('hand', (480, 260, 690, 520), [139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 153, 156, 162, 175, 200, 225, 251], 7, 1.25)
sheet('tails', (30, 310, 290, 520), list(range(123, 151)), 7, 1.02)

tips, edge = {}, 999
for f in FRAMES:
    d = 'quiet' if f < 120 else 'bridge' if f <= 162 else 'attention'
    a = np.asarray(Image.open(SHEETS.parents[1] / f'frames/{d}-layers/ink/{f:03d}.png').convert('RGBA'))[..., 3] > 128
    y, x = np.nonzero(a[300:520])
    k = x.argmin()
    tips[f] = (int(x[k]), int(y[k]) + 300)
    edge = min(edge, int(x.min()))
print('closest the picture edge gets to the scarf', edge)
print('tail tip 118-162', [tips[f] for f in range(118, 163)])
p = np.array([tips[f] for f in FRAMES], float)
speed = np.linalg.norm(np.diff(p, axis=0), axis=1)
print('fastest tip steps', sorted(((round(float(s), 1), 62 + i) for i, s in enumerate(speed)), reverse=True)[:12])
