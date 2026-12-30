"""Finished clips from finals.py's pictures: python -B finals_film.py clean | film [ROUTE ...] | chains | player
clean  takes out short-lived ink specks (small, and nothing drawn there on the picture before or after), into frames-finals-ink/. The renders stay as they are.
The rest is review.py with the finished pictures, writing Finished-*.mp4 and Transitions-finished-player.html."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
W = Path(__file__).resolve().parent; M = W.parents[1]; S = M / 'frames-shine'; INK = M / 'frames-finals-ink'
sys.path[:0] = [str(M), str(W)]
import finals
from ground import LANDED_RISE, outlined, shadow
SMALL = 40


def clean(job):
    n, frames = job
    (INK / n).mkdir(parents=True, exist_ok=True)
    out, ink = [], {}
    def get(f):
        if f not in ink: ink[f] = np.asarray(Image.open(S / f'{n}-layers/ink/{f:03d}.png').convert('RGBA'))
        return ink[f]
    for f in frames:
        a = get(f).copy(); solid = a[..., 3] > 60; lab, k = nd.label(solid, np.ones((3, 3)))
        near = np.zeros_like(solid)
        for g in (f - 1, f + 1):
            if g in frames: near |= nd.binary_dilation(get(g)[..., 3] > 60, np.ones((3, 3)), 4)
        size = nd.sum(solid, lab, range(1, k + 1)); gone = np.zeros_like(solid)
        for i, (r, c) in enumerate(nd.find_objects(lab)):
            if size[i] <= SMALL and not near[r, c][lab[r, c] == i + 1].any():
                gone |= lab == i + 1; out.append((n, f, int(c.start), int(r.start), int(size[i])))
        if gone.any():
            keep = nd.binary_dilation(solid & ~gone, np.ones((3, 3)))
            a[gone | (nd.binary_dilation(gone, np.ones((3, 3)), 2) & ~solid & ~keep)] = 0
        Image.fromarray(a).save(INK / n / f'{f:03d}.png', compress_level=3)
        ink.pop(f - 1, None)
    return out


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'clean':
        jobs = [(n, list(fr)) for n, _, fr in finals.MOVES if all(finals.have(n, f) for f in fr) and not all((INK / n / f'{f:03d}.png').exists() for f in fr)]
        with ProcessPoolExecutor(6) as p: found = [x for y in p.map(clean, jobs) for x in y]
        with (W / 'finals/specks.txt').open('a') as o: o.writelines(json.dumps(x) + '\n' for x in found)
        print(len(jobs), 'moves,', len(found), 'specks taken out on', len({x[:2] for x in found}), 'pictures')
        sys.exit()
    t = (W / 'review.py').read_text(encoding='utf8')
    for a, b in (("'Review-", "'Finished-"), ('Transitions-review-player', 'Transitions-finished-player'), ("W / f'review-", "W / f'finals/review-"), ("W / 'review-", "W / 'finals/review-"),
                 ('Hush transitions: review player', 'Hush transitions: finished look')):
        assert a in t, a
        t = t.replace(a, b)
    main = t.index("if sys.argv[1] == 'render'")
    g = {'__name__': 'review', '__file__': str(W / 'review.py')}
    exec(compile(t[:main], 'review', 'exec'), g)
    I = g['w'].Image; plain = g['plain']
    def pic(x):
        n, f, u, label = x
        if n in ('q', 'k', 'call'):
            art, ink = {'q': (S / 'quiet-layers/art', M / 'frames-quiet-2-ink'), 'k': (S / 'working-2-layers/art', S / 'working-2-layers/ink'), 'call': (S / 'attention-layers/art', M / 'frames-attention-ink/attention')}[n]
        else: f = int(n[-3:]) + 1 + u; art, ink = S / f'{n}-layers/art', INK / n
        a = outlined(I.open(art / f'{f:03d}.png').convert('RGBA'), I.open(ink / f'{f:03d}.png').convert('RGBA'))
        big = plain.copy(); big.alpha_composite(shadow(LANDED_RISE.get(120 + u, 0.) if 'landed' in n else 0.)); big.alpha_composite(a, ((1176 - a.width) // 2, 0))
        small = big.convert('RGB').resize((588, 448), I.Resampling.BOX)
        if label: g['ImageDraw'].Draw(small).text((10, 422), label, fill=(34, 62, 46), font=g['font'])
        return small
    g['pic'] = pic
    if what == 'film':
        for r in sys.argv[2:] or list(g['ROUTES']): g['film'](r)
    elif what == 'chains': g['chains']()
    g['player']()
