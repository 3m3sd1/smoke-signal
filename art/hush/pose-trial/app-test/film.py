"""Turns film.mjs pictures into the README video: python -B film.py PICTURE_FOLDER OUTPUT_FOLDER
Makes Nobi-demo.mp4 (full quality) and Nobi-demo.webp (moves by itself in the README), and a sheet of stills to check."""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
d = json.loads((src / 'times.json').read_text())
t = d['times']
lines = ['ffconcat version 1.0']
for (f, a), (_, b) in zip(t, t[1:]):
    lines += [f'file {f}', f'duration {b - a:.5f}']
lines += [f'file {t[-1][0]}']
(src / 'list.txt').write_text('\n'.join(lines) + '\n')
ff = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', str(src / 'list.txt')]
small = src / 'small'
small.mkdir(exist_ok=True)
jobs = [
    ff + ['-vf', 'fps=30,scale=1280:720:in_range=full:out_range=tv', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(out / 'Nobi-demo.mp4')],
    ff + ['-vf', 'fps=12,scale=800:450:flags=lanczos', str(small / '%04d.png')],
]
for p in [subprocess.Popen(j) for j in jobs]:
    assert p.wait() == 0
# The whole picture is refreshed at least every 12 frames; without that, faint blocks stay on the dark side.
pages = sorted(small.glob('*.png'))
rest = (Image.open(p).convert('RGB') for p in pages)
next(rest).save(out / 'Nobi-demo.webp', save_all=True, append_images=rest, loop=0, quality=76, method=4, kmin=3, kmax=12,
                duration=[round((i + 1) * 1000 / 12) - round(i * 1000 / 12) for i in range(len(pages))])
start, moments = t[0][1], [n[0] + .5 for n in d['notes']]
picks = [min(t, key=lambda x: abs(x[1] - m))[0] for m in moments]
n = len(picks)
subprocess.run(['ffmpeg', '-v', 'error', '-y', *[a for p in picks for a in ('-i', str(src / p))], '-filter_complex',
                ''.join(f'[{i}]scale=640:-1[s{i}];' for i in range(n)) + ''.join(f'[s{i}]' for i in range(n)) +
                f'xstack=inputs={n}:fill=black:layout=' + '|'.join(f'{i % 3 * 640}_{i // 3 * 360}' for i in range(n)), '-frames:v', '1', str(src / 'sheet.png')], check=True)
for f in ('Nobi-demo.mp4', 'Nobi-demo.webp'):
    print(f, round((out / f).stat().st_size / 1e6, 1), 'MB')
