"""Write the Landed clips from rendered frames. finish.py N -> Landed-rough-N.mp4 and Landed-rough-N-beside-take-2.mp4 (take 2 holds its last picture)."""
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from ground import LANDED_RISE, outlined, shadow

OUT = Path(__file__).resolve().parent
BG = OUT.parents[1] / 'sleep-transition/background'
n = sys.argv[1]
font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20)
back = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(OUT.parent / 'kling/landed/take-2/C-day.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
take = np.frombuffer(raw, np.uint8).reshape(-1, 448, 588, 3)


def pipe(name, size):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{size[0]}x{size[1]}', '-r', '30', '-i', '-',
                             '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT / name)], stdin=subprocess.PIPE)


clip, side = pipe(f'Landed-rough-{n}.mp4', (588, 448)), pipe(f'Landed-rough-{n}-beside-take-2.mp4', (1180, 484))
top, picks = 999, []
for f in range(105, 236):
    big = back.copy()
    big.alpha_composite(shadow(LANDED_RISE.get(f, 0.)))
    image = outlined(*(Image.open(OUT / f'frames-{n}/landed-layers/{layer}/{f:03d}.png').convert('RGBA') for layer in ('art', 'ink')))
    top = min(top, image.getchannel('A').point(lambda a: 255 * (a > 20)).getbbox()[1])
    big.alpha_composite(image, (196, 0))
    small = big.convert('RGB').resize((588, 448), Image.Resampling.BOX)
    page = Image.new('RGB', (1180, 484), (22, 26, 33))
    page.paste(Image.fromarray(take[min(int((f - 105) / 30 * 24), len(take) - 1)]), (0, 36))
    page.paste(small, (592, 36))
    draw = ImageDraw.Draw(page)
    for x, label in ((294, 'Kling take 2'), (886, 'Blender rough')):
        draw.text((x, 18), label, fill=(235, 240, 247), font=font, anchor='mm')
    clip.stdin.write(small.tobytes())
    side.stdin.write(page.tobytes())
    if f in (126, 133, 139, 147, 153, 158, 163, 166, 170, 173, 178, 202):
        picks.append((f, big.convert('RGB').crop((440, 0, 1000, 700)).resize((448, 560), Image.Resampling.LANCZOS)))
for p in (clip, side):
    p.stdin.close()
    assert p.wait() == 0
sheet = Image.new('RGB', (448 * 6, 560 * 2))
for i, (f, image) in enumerate(picks):
    ImageDraw.Draw(image).text((8, 90), str(f), fill=(0, 0, 0), font=font)
    sheet.paste(image, (448 * (i % 6), 560 * (i // 6)))
sheet.save(OUT / f'work/rough-{n}.png')
print('closest to the top edge', top, 'of 896 px')
