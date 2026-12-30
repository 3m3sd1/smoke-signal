"""Quiet -> Working -> Quiet with the lean and twist: Quiet-Working-Quiet.mp4 and the two moves alone. Layers come from frames-shine/."""
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import working_finish as w

ENTER, LEAVE = 'quiet-working-2', 'working-quiet-2'


def run(job, frames):
    def one(f):
        w_D = w.M / f'frames-shine/{job}-layers'
        big = w.back.copy()
        big.alpha_composite(w.outlined(w.Image.open(w_D / f'art/{f:03d}.png').convert('RGBA'), w.Image.open(w_D / f'ink/{f:03d}.png').convert('RGBA')), (196, 0))
        return big.convert('RGB').resize((588, 448), w.Image.Resampling.BOX)
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(one, frames))


enter, leave = run(ENTER, range(61, 116)), run(LEAVE, range(61, 116))
before, after = run('quiet', range(16, 61)), run('quiet', range(116, 161))
work = run('working-2', [*range(116, 299), *range(1, 61)])
whole = [*before, *enter, *work, *leave, *after]
step = [float(np.abs(np.asarray(a, int) - np.asarray(b, int)).mean()) for a, b in zip(whole, whole[1:])]
joins = np.cumsum([len(before), len(enter), len(work), len(leave)])
print('usual step', round(float(np.median(step)), 2), 'joins', [round(step[j - 1], 2) for j in joins], 'at seconds', [round(j / 30, 2) for j in joins])
w.write('Quiet-Working-Quiet.mp4', whole)
w.write('Quiet-to-Working-lean.mp4', [*before[-15:], *enter, *work[:20]])
w.write('Working-to-Quiet-lean.mp4', [*work[-15:], *leave, *after[:20]])
