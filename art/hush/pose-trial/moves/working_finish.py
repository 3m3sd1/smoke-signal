"""Write the Working clips with the shadow and the softer outline, from frames-shine/working-layers.
Working-round.mp4 (298-frame loop), Working-round-beside-old.mp4, Working-player.html is made by player.py."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from ground import outlined, shadow

M = Path(__file__).resolve().parent
HUSH = M.parents[1]
BG = HUSH / 'sleep-transition/background'
back = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))
back.alpha_composite(shadow(0.))
D = M / 'frames-shine/working-layers'
OLD = HUSH / 'working-table/work/working'
font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20)


def frame(f):
    big = back.copy()
    big.alpha_composite(outlined(Image.open(D / f'art/{f:03d}.png').convert('RGBA'), Image.open(D / f'ink/{f:03d}.png').convert('RGBA')), (196, 0))
    return big.convert('RGB').resize((588, 448), Image.Resampling.BOX)


def before(f):
    big = back.copy()
    art = Image.open(OLD / f'{f:03d}.png').convert('RGBA')
    assert art.size == (784, 896), art.size
    big.alpha_composite(outlined(art, Image.new('RGBA', art.size)), (196, 0))
    return big.convert('RGB').resize((588, 448), Image.Resampling.BOX)


def pair(a, b):
    page = Image.new('RGB', (1180, 484), (22, 26, 33))
    page.paste(a, (0, 36)); page.paste(b, (592, 36))
    d = ImageDraw.Draw(page)
    for x, t in ((294, 'Working before'), (886, 'New arms, eyes and lines')):
        d.text((x, 18), t, fill=(235, 240, 247), font=font, anchor='mm')
    return page


def write(name, pictures):
    w, h = pictures[0].size
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12',
                          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(M / name)], stdin=subprocess.PIPE)
    for x in pictures:
        p.stdin.write(x.tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(name, len(pictures), 'frames')


if __name__ == '__main__':
    with ThreadPoolExecutor(8) as pool:
        new, old = list(pool.map(frame, range(1, 299))), list(pool.map(before, range(1, 299)))
    write('Working-round.mp4', new)
    write('Working-round-beside-old.mp4', [pair(a, b) for a, b in zip(old, new)])
    step = [float(np.abs(np.asarray(new[i], int) - np.asarray(new[(i + 1) % 298], int)).mean()) for i in range(298)]
    print('change per step: usual', round(float(np.median(step)), 2), 'most', round(max(step), 2), 'at frame', int(np.argmax(step)) + 1, 'loop seam', round(step[-1], 2))
