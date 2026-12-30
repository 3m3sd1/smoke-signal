"""Write the version 3 clip and a side by side with version 2 and an enlarged buckle under each."""
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
V2 = OUT.parent / 'timing-02'
BG = OUT.parents[1] / 'sleep-transition/background'
font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20)
scene = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))


def big(base, f):
    d = base / 'frames' / (('quiet' if f < 120 else 'bridge' if f <= 162 else 'attention') + '-layers')
    image = scene.copy()
    for layer in ('art', 'ink'):
        image.alpha_composite(Image.open(d / layer / f'{f:03d}.png').convert('RGBA'), (196, 0))
    return image.convert('RGB')


def pipe(name, size):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{size[0]}x{size[1]}', '-r', '30', '-i', '-',
                             '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT / name)], stdin=subprocess.PIPE)


if __name__ == '__main__':
    wide = (1180, 836)
    clip, side = pipe('Quiet-to-Attention-v3.mp4', (588, 448)), pipe('Buckle-before-after.mp4', wide)
    box = (572, 440, 692, 516)                       # chest area in the 1176-wide picture
    last, steps, away = None, [], 0
    for f in range(61, 252):
        a, b = big(V2, f), big(OUT, f)
        x = np.abs(np.asarray(a).astype(int) - np.asarray(b).astype(int)).max(2) > 8
        x[box[1]:box[3], box[0]:box[2]] = False
        away = max(away, int(x.sum()))
        page = Image.new('RGB', wide, (22, 26, 33))
        draw = ImageDraw.Draw(page)
        for i, (label, image) in enumerate((('Version 2', a), ('Version 3, buckle raised', b))):
            small = image.resize((588, 448), Image.Resampling.BOX)
            page.paste(small, (i * 592, 36))
            page.paste(image.crop(box).resize((552, 350), Image.Resampling.LANCZOS), (i * 592 + 18, 486))
            draw.text((i * 592 + 294, 18), label, fill=(235, 240, 247), font=font, anchor='mm')
        clip.stdin.write(small.tobytes())
        side.stdin.write(page.tobytes())
        now = np.asarray(small, float)
        if last is not None:
            steps.append((round(float(np.abs(now - last).mean()), 2), f))
        last = now
    for p in (clip, side):
        p.stdin.close()
        assert p.wait() == 0
    print('most pixels changed outside the chest box on any frame', away)
    print('largest picture changes', sorted(steps, reverse=True)[:4], 'joins', [s for s in steps if s[1] in (120, 121, 162, 163)])
