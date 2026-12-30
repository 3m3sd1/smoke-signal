"""The sleep story with the finished pictures: python -B finals_sleep.py. It is sleep_film.py with other desk pictures and other file names."""
from pathlib import Path
import sys
W = Path(__file__).resolve().parent
t = (W / 'sleep_film.py').read_text(encoding='utf8')
for a, b in (('Sleep-story-1.mp4', 'Sleep-story-finished.mp4'), ('Sleep-story-player.html', 'Sleep-story-finished-player.html'), ("'sleep-strip.png'", "'finals/sleep-strip.png'")):
    assert a in t, a
    t = t.replace(a, b)
a, b = t.index('def desk(n, f):'), t.index('def asleep(')
t = t[:a] + '''def desk(n, f):
    M, S = r.M, r.M / 'frames-shine'
    if n == 'nod-060' and f <= 17: n = 'nod-end-060'
    art, ink = (S / 'quiet-layers/art', M / 'frames-quiet-2-ink') if n == 'q' else (S / f'{n}-layers/art', M / f'frames-finals-ink/{n}')
    big = night.copy()
    big.alpha_composite(r.shadow(0.))
    big.alpha_composite(outlined(I.open(art / f'{f:03d}.png').convert('RGBA'), I.open(ink / f'{f:03d}.png').convert('RGBA')), (196, 0))
    return big


''' + t[b:]
sys.argv = ['sleep_film.py', 'film']
sys.path.insert(0, str(W.parents[1]))
from ground import outlined
exec(compile(t, 'sleep_film', 'exec'), {'__name__': '__main__', '__file__': str(W / 'sleep_film.py'), 'outlined': outlined})
