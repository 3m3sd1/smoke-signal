"""Clean the glove dots from frames-shine (softer mask shine), then write the round-eyed Quiet clips.
Quiet-round-3.mp4 (298-frame loop), Quiet-round-3-beside-old.mp4, Quiet-Landed-Quiet-3.mp4 (Quiet 1-104, Landed rough 12, Quiet 236-298)."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

from ground import LANDED_RISE, outlined, shadow

M = Path(__file__).resolve().parent; HUSH = M.parents[1]
Q, L, OLD = M / 'frames-shine/quiet-layers', M / 'frames-12-ink/landed-layers', HUSH / 'layers/ink/quiet-lining/quiet.webm'
BG = HUSH / 'sleep-transition/background'
back = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))
font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20)
(M / 'frames-quiet-2-ink').mkdir(exist_ok=True)


def clean(f):
    ink = np.asarray(Image.open(Q / f'ink/{f:03d}.png').convert('RGBA')).copy()
    solid = ink[..., 3] > 60
    lab, n = nd.label(solid, np.ones((3, 3)))
    size, gone = nd.sum(solid, lab, range(1, n + 1)), np.zeros_like(solid)
    for i, (r, c) in enumerate(nd.find_objects(lab)):
        if size[i] <= 16 and 560 < c.start and c.stop < 595 and 535 < r.start and r.stop < 578:
            gone |= lab == i + 1
    if gone.any():
        rim = nd.binary_dilation(gone, np.ones((3, 3)), 2) & ~nd.binary_dilation(solid & ~gone, np.ones((3, 3)))
        ink[gone | (rim & ~solid)] = 0
    Image.fromarray(ink).save(M / f'frames-quiet-2-ink/{f:03d}.png')
    return bool(gone.any())


def frame(art, ink, rise=0.):
    big = back.copy()
    big.alpha_composite(shadow(rise))
    big.alpha_composite(outlined(Image.open(art).convert('RGBA'), Image.open(ink).convert('RGBA')), (196, 0))
    return big.convert('RGB').resize((588, 448), Image.Resampling.BOX)


def write(name, pictures):
    w, h = pictures[0].size
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12',
                          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(M / name)], stdin=subprocess.PIPE)
    for x in pictures:
        p.stdin.write(x.tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(name, len(pictures), 'frames')


def pair(a, b):
    page = Image.new('RGB', (1180, 484), (22, 26, 33)); page.paste(a, (0, 36)); page.paste(b, (592, 36)); d = ImageDraw.Draw(page)
    for x, t in ((294, 'Quiet before'), (886, 'New eyes and arms')):
        d.text((x, 18), t, fill=(235, 240, 247), font=font, anchor='mm')
    return page


with ThreadPoolExecutor(8) as pool:
    F = range(1, 299)
    print('glove dots erased on', sum(pool.map(clean, F)), 'frames')
    new = list(pool.map(lambda f: frame(Q / f'art/{f:03d}.png', M / f'frames-quiet-2-ink/{f:03d}.png'), F))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', str(OLD), '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    small = back.resize((588, 448), Image.Resampling.BOX)
    old = [Image.alpha_composite(small, Image.fromarray(x)).convert('RGB') for x in np.frombuffer(raw, np.uint8).reshape(-1, 448, 588, 4)]
    assert len(old) == 298, len(old)
    land = list(pool.map(lambda f: frame(L / f'art/{f:03d}.png', L / f'ink/{f:03d}.png', LANDED_RISE.get(f, 0.)), range(105, 236)))
write('Quiet-round-3.mp4', new)
write('Quiet-round-3-beside-old.mp4', [pair(a, b) for a, b in zip(old, new)])
write('Quiet-Landed-Quiet-3.mp4', new[:104] + land + new[235:])
g = lambda a, b: float(np.abs(np.asarray(a, int) - np.asarray(b, int)).mean())
print('average change per step: usual', round(np.mean([g(new[i], new[i + 1]) for i in range(60, 104)]), 2), 'into Landed', round(g(new[103], land[0]), 2), 'out', round(g(land[-1], new[235]), 2), 'loop seam', round(g(new[-1], new[0]), 2))
