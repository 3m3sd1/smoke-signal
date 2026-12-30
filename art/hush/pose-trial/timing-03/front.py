"""Delivered-camera check of version 3. Writes contact sheets of all 191 frames and lists one-frame pops.

A pop is a patch that differs from both neighbouring frames far more than the neighbours differ from each other.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
SHEETS = OUT / 'work/front'
SHEETS.mkdir(exist_ok=True)
font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 18)
FRAMES = range(61, 252)


def load(f, layers=('art', 'ink')):
    d = OUT / 'frames' / (('quiet' if f < 120 else 'bridge' if f <= 162 else 'attention') + '-layers')
    image = Image.new('RGBA', (784, 896), (176, 190, 168, 255))
    for layer in layers:
        image.alpha_composite(Image.open(d / layer / f'{f:03d}.png').convert('RGBA'))
    return image.convert('RGB')


if __name__ == '__main__':
    pictures = {f: load(f) for f in FRAMES}
    # Whole character. 28 frames a sheet.
    box, W, H, cols, rows = (60, 20, 720, 880), 276, 360, 7, 4
    fs = list(FRAMES)
    for n in range(0, len(fs), cols * rows):
        page = Image.new('RGB', (cols * W, rows * H), (22, 26, 33))
        for k, f in enumerate(fs[n:n + cols * rows]):
            at = (k % cols * W, k // cols * H)
            page.paste(pictures[f].crop(box).resize((W - 3, H - 3), Image.Resampling.LANCZOS), at)
            ImageDraw.Draw(page).text((at[0] + 4, at[1]), str(f), fill='black', font=font)
        page.save(SHEETS / f'sheet-{n // (cols * rows) + 1}.png')
    # Pops, in 14 pixel blocks.
    small = {f: np.asarray(p.resize((392, 448), Image.Resampling.BOX), float).mean(2) for f, p in pictures.items()}
    block = lambda a: np.abs(a).reshape(32, 14, 28, 14).mean((1, 3))
    found = []
    for f in fs[1:-1]:
        a, b, c = small[f - 1], small[f], small[f + 1]
        score = np.minimum(block(b - a), block(b - c)) - block(c - a)
        for y, x in zip(*np.nonzero(score > 3)):
            found.append((round(float(score[y, x]), 1), f, (int(x) * 28 + 14, int(y) * 28 + 14)))
    print('blocks that pop for one frame', len(found))
    for x in sorted(found, reverse=True)[:25]:
        print(x)
