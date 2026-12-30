"""What Attention and the lift do differently from Quiet and Working at the same frame."""
import pickle
import numpy as np
L = lambda n: pickle.load(open(f'work/working/state-{n}.pickle', 'rb'))
q, a, l, w, g = (L(n) for n in ('quiet', 'attention', 'lift', 'leave', 'grip'))


def diff(x, y, frames, title, eps=2e-3):
    print('==', title)
    worst = {}
    for f in frames:
        X, Y = x['frames'][f], y['frames'][f]
        for k in X.keys() | Y.keys():
            d = 9.99 if k not in X or k not in Y else float(np.abs(np.array(X[k]) - np.array(Y[k])).max())
            if d > eps:
                worst.setdefault(k, []).append((f, round(d, 3)))
    group = {}
    for k, v in sorted(worst.items(), key=lambda i: str(i[0])):
        group.setdefault(k[0], []).append(f"{'/'.join(k[1:])}:{max(d for _, d in v)}({v[0][0]}-{v[-1][0]})")
    for k, v in group.items():
        print(' ', k, ' '.join(v)[:1500])


diff(q, a, range(1, 299, 9), 'quiet vs attention')
diff(q, l, range(120, 163), 'quiet vs lift')
diff(q, w, range(61, 116, 3), 'quiet vs working-quiet base scene (its body)')
diff(a, g, range(1, 299, 9), 'attention vs working')
for n, y in (('attention', a), ('lift', l), ('leave base', w), ('grip', g)):
    c = {}
    for (o, k), v in y['shape'].items():
        r = q['shape'].get((o, k))
        if r is None or r[1] != v[1]:
            c.setdefault(o, []).append(k)
    print('SHAPES not as in quiet', n, {o: (len(v), v[:2], v[-1]) for o, v in c.items()})
print('CURVES quiet', {k: v for k, v in q['fc'].items()})
print('CURVES only attention', {k: v for k, v in a['fc'].items() if q['fc'].get(k) != v})
print('CURVES only lift', {k: v for k, v in l['fc'].items() if q['fc'].get(k) != v and a['fc'].get(k) != v})
