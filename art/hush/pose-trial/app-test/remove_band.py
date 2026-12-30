"""Takes the moving scan band out of the README video without filming again.
python -B remove_band.py Nobi-demo.mp4 OUTPUT_FOLDER WORK_FOLDER

The display draws the band as a see-through strip with a known shape and speed, so each frame can be
solved for the picture under it. The still scan lines stay. The band's place is fitted again on every frame."""
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H, FPS = 1280, 720, 30
TOP, TALL, LEFT, RIGHT = 152, 454.06, 10, 1270  # The screen inside its frame.
STOPS, ALPHA = np.array([39, 47, 51, 54, 62]) / 100, np.array([0, 7, 25, 9, 0]) / 255
INK = np.array([157, 208, 190], np.float32)  # The band's colour as it appears under the lines, measured in this video.
START, PERIOD, MOVING = .887, 14, 7.42
film, out, work = (Path(p).resolve() for p in sys.argv[1:4])
small = work / 'clean'
small.mkdir(parents=True, exist_ok=True)
y = np.arange(H) + .5


def band(seconds):
    u = ((seconds - START) % PERIOD) / MOVING
    inside = (y > TOP) & (y < TOP + TALL)
    return np.interp((y - TOP) / TALL + .65 - 1.3 * u, STOPS, ALPHA, 0, 0) * inside if u < 1 else np.zeros(H)


# The dark rim inside the screen's edge covers the band there.
near = lambda d: np.interp(d, [0, 2, 6, 10, 14, 20], [0, .35, .71, .85, .91, 1])
across = near(np.minimum(np.arange(W) + .5 - LEFT, RIGHT - np.arange(W) - .5))
down = near(np.minimum(y - TOP, TOP + TALL - y))
rim = (across[None] * down[:, None]).astype(np.float32)
dark = slice(1215, 1250)
share = np.where(np.arange(W) < 605, .6, 1) * across  # The band adds less over the lighter scene.
share = share.astype(np.float32)
raw = ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS)]
reader = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(film), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
writer = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', *raw, '-i', '-', '-filter_complex', '[0]split[a][b];[b]fps=12,scale=800:450:flags=lanczos[s]',
                           '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                           str(out / 'Nobi-demo-clean.mp4'), '-map', '[s]', str(small / '%04d.png')], stdin=subprocess.PIPE)
base = None
n = 0
while len(data := reader.stdout.read(W * H * 3)) == W * H * 3:
    f = np.frombuffer(data, np.uint8).reshape(H, W, 3)
    a = band(n / FPS)
    edge = f[:, dark].astype(np.float32).mean(1)
    if a.max() < .004:
        base = edge if base is None else base * .8 + edge * .2
        writer.stdin.write(data)
    else:
        if base is not None:  # Filming was not perfectly even, so look a little earlier and later.
            tries = [(band(n / FPS + s), s) for s in np.arange(-.06, .061, .01)]
            a, _ = min(tries, key=lambda t: np.abs(edge - base - t[0][:, None] * (INK - base))[160:560].sum())
        rows = np.flatnonzero(a > 0)
        r = slice(rows[0], rows[-1] + 1)
        m = (a[r, None].astype(np.float32) * rim[r])[:, :, None]
        g = f.copy()
        clean = (f[r] - m * INK) / (1 - m)
        if base is not None:  # Take off what is left on the empty dark strip, where the picture never changes.
            left = clean[:, dark].mean(1) - base[r]
            left = np.stack([np.convolve(np.pad(left[:, c], 4, 'edge'), np.ones(9) / 9, 'valid') for c in range(3)], 1)
            clean -= left[:, None] * share[None, :, None]
        g[r] = np.clip(clean + .5, 0, 255)
        writer.stdin.write(g.tobytes())
    n += 1
writer.stdin.close()
assert writer.wait() == 0 and reader.wait() == 0
print(n, 'frames', len(list(small.glob('*.png'))), 'small')
