"""Write the round-eyed Attention clips with the shadow and the softer outline.
Attention-round-2.mp4 (298-frame loop), Quiet-to-Attention-round-2.mp4 (Quiet 61-119, lift 120-162, Attention 163-298, then 1-60 to show the loop's seam)."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import numpy as np
from PIL import Image

from ground import outlined, shadow

M = Path(__file__).resolve().parent
BG = M.parents[1] / 'sleep-transition/background'
back = Image.alpha_composite(Image.open(BG / 'day.png').convert('RGBA'), Image.open(BG / 'branch.png').convert('RGBA'))
back.alpha_composite(shadow(0.))
A, K = M / 'frames-shine', M / 'frames-attention-ink'


def frame(job):
    route, f = job
    art, ink = ((M / f'frames-shine/quiet-layers/art/{f:03d}.png', M / f'frames-quiet-2-ink/{f:03d}.png') if route == 'quiet'
                else (A / f"{'lift' if route == 'bridge' else route}-layers/art/{f:03d}.png", K / f'{route}/{f:03d}.png'))
    big = back.copy()
    big.alpha_composite(outlined(Image.open(art).convert('RGBA'), Image.open(ink).convert('RGBA')), (196, 0))
    return big.convert('RGB').resize((588, 448), Image.Resampling.BOX)


def write(name, pictures):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '588x448', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12',
                          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(M / name)], stdin=subprocess.PIPE)
    for x in pictures:
        p.stdin.write(x.tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(name, len(pictures), 'frames')


if __name__ == '__main__':
    with ThreadPoolExecutor(8) as pool:
        quiet = list(pool.map(frame, [('quiet', f) for f in range(61, 121)]))
        lift = list(pool.map(frame, [('bridge', f) for f in range(120, 163)]))
        loop = list(pool.map(frame, [('attention', f) for f in range(1, 299)]))
    write('Attention-round-2.mp4', loop)
    write('Quiet-to-Attention-round-2.mp4', quiet[:-1] + lift + loop[162:] + loop[:60])
    g = lambda a, b: round(float(np.abs(np.asarray(a, int) - np.asarray(b, int)).mean()), 2)
    print('same moment, two renders: Quiet 120 / lift 120', g(quiet[-1], lift[0]), '| lift 162 / Attention 162', g(lift[-1], loop[161]))
    print('change per step: Attention usual', round(np.mean([g(loop[i], loop[i + 1]) for i in range(150, 240)]), 2), 'into lift', g(quiet[-2], lift[0]), 'into Attention', g(lift[-1], loop[162]), 'loop seam', g(loop[-1], loop[0]))
