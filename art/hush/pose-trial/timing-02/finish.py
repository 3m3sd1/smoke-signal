"""Put the rendered layers on the day scene and write the clip, the side by side and slow versions. finish.py [frames for a still sheet]"""
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
TRIAL = OUT.parent
BG = OUT.parents[1] / 'sleep-transition/background'
FONT = lambda n: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', n)
scene = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))


def new(f, base=OUT):
    d = base / 'frames' / (('quiet' if f < 120 else 'bridge' if f <= 162 else 'attention') + '-layers')
    image = scene.copy()
    for layer in ('art', 'ink'):
        image.alpha_composite(Image.open(d / layer / f'{f:03d}.png').convert('RGBA'), (196, 0))
    return image.convert('RGB').resize((588, 448), Image.Resampling.BOX)


def earlier(f):
    return new(f, TRIAL / 'timing-01')


def other(f, panel):
    return Image.open(TRIAL / f'kling/compare/run-01/frames/{f:03d}.png').convert('RGB').crop((panel * 592, 36, panel * 592 + 588, 484))


if sys.argv[1:]:
    picks = list(map(int, sys.argv[1:]))
    w, h = 300, 375
    sheet = Image.new('RGB', (w * len(picks), h + 22), (20, 24, 30))
    for i, f in enumerate(picks):
        sheet.paste(new(f).crop((120, 25, 440, 425)).resize((w, h), Image.Resampling.LANCZOS), (i * w, 22))
        ImageDraw.Draw(sheet).text((i * w + 5, 2), str(f), fill='white', font=FONT(14))
    sheet.save(OUT / 'work/sheet.png')
    sys.exit()


def pipe(name, size, fps):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{size[0]}x{size[1]}', '-r', str(fps), '-i', '-',
                             '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT / name)], stdin=subprocess.PIPE)


size, wide = (588, 448), (1772, 484)
outs = [pipe('Quiet-to-Attention-v2.mp4', size, 30), pipe('Side-by-side.mp4', wide, 30), pipe('Side-by-side-slow.mp4', wide, 10)]
steps, last = [], None
for f in range(61, 252):
    n = new(f)
    page = Image.new('RGB', wide, (22, 26, 33))
    draw = ImageDraw.Draw(page)
    for i, (label, image) in enumerate((('Blender version 1', earlier(f)), ('Blender version 2', n), ('Kling A', other(f, 1)))):
        page.paste(image, (i * 592, 36))
        draw.text((i * 592 + 294, 18), label, fill=(235, 240, 247), font=FONT(20), anchor='mm')
    outs[0].stdin.write(n.tobytes())
    outs[1].stdin.write(page.tobytes())
    if 112 <= f <= 172:
        outs[2].stdin.write(page.tobytes())
    a = np.asarray(n, float)
    if last is not None:
        steps.append((round(float(np.abs(a - last).mean()), 2), f))
    last = a
for p in outs:
    p.stdin.close()
    assert p.wait() == 0
print('largest picture changes', sorted(steps, reverse=True)[:6])
print('joins', [s for s in steps if s[1] in (119, 120, 121, 162, 163, 164)])
