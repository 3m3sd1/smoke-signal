"""Hood top and centre, and glove centre on his left side, for take 2 and a rendered Landed, by time. measure.py N"""
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

OUT = Path(__file__).resolve().parent
BG = OUT.parents[1] / 'sleep-transition/background'
back = np.asarray(Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA')).convert('RGB').resize((588, 448), Image.Resampling.BOX)).astype(int)


def frames(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 448, 588, 3).astype(int)


def row(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    solid = np.abs(a - back).max(2) > 40
    body = solid.copy()
    body[:, :150] = body[:, 420:] = False
    ys = np.where(body[:240].sum(1) > 25)[0]
    top = ys[0]
    xs = np.where(body[top + 60])[0]
    glove = (r > g) & (r - b > 4) & (r - b < 32) & (r < 95) & (r > 35) & (np.abs(r - g) < 22)
    glove[:110] = glove[318:] = False
    glove[:, :312] = glove[:, 430:] = False
    m = Image.fromarray((glove * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7))
    y, x = np.where(np.asarray(m) > 0)
    return top, (xs[0] + xs[-1]) / 2, (np.median(x), np.median(y)) if len(x) > 60 else (np.nan, np.nan)


for name, path, fps in (('take 2', OUT.parent / 'kling/landed/take-2/C-day.mp4', 24), ('rough', OUT / f'Landed-rough-{sys.argv[1]}.mp4', 30)):
    print(name, 'second: hood top, hood x, glove x,y')
    for i, a in enumerate(frames(path)):
        t = i / fps
        if .6 < t < 3.2 and (t < 2.2 or i % 4 == 0):
            top, x, (gx, gy) = row(a)
            print(f'{t:.2f}: {top} {x:.0f} {gx:.0f},{gy:.0f}', end=' | ')
    print()
