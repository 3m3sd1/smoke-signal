"""Enlarged buckle, version 2 above version 3, on the day scene. compare.py OUT.png frame [frame ...]"""
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 15)


def frame(base, f):
    d = base / 'frames' / (('quiet' if f < 120 else 'bridge' if f <= 162 else 'attention') + '-layers')
    art = Image.open(d / f'art/{f:03d}.png').convert('RGBA')
    full = art.copy()
    full.alpha_composite(Image.open(d / f'ink/{f:03d}.png').convert('RGBA'))
    return art, full


frames = list(map(int, sys.argv[2:]))
S = 250
page = Image.new('RGB', (70 + S * len(frames), 24 + S * 2), (22, 26, 33))
draw = ImageDraw.Draw(page)
for r, label in enumerate(('Before', 'After')):
    draw.text((8, 24 + S * r + S // 2), label, fill='white', font=font)
for k, f in enumerate(frames):
    art, old = frame(OUT.parent / 'timing-02', f)
    new = frame(OUT, f)[1]
    a = np.asarray(art).astype(int)
    gold = (a[..., 0] > 185) & (a[..., 1] > 130) & (a[..., 1] < 200) & (a[..., 2] < 120) & (a[..., 3] > 200)
    gold[:400] = gold[560:] = False
    gold[:, :300] = gold[:, 600:] = False
    y, x = np.nonzero(gold)
    cx, cy = int(np.median(x)), int(np.median(y))
    box = (cx - 32, cy - 34, cx + 32, cy + 30)
    draw.text((70 + k * S + 6, 2), f'frame {f}', fill='white', font=font)
    for r, image in enumerate((old, new)):
        page.paste(image.crop(box).convert('RGB').resize((S - 4, S - 4), Image.Resampling.LANCZOS), (70 + k * S, 24 + r * S))
    outside = np.abs(np.asarray(old).astype(int) - np.asarray(new).astype(int)).max(2) > 8
    outside[cy - 45:cy + 45, cx - 45:cx + 45] = False
    print(f, 'pixels changed away from the buckle', int(outside.sum()))
page.save(sys.argv[1])
