from pathlib import Path
p=Path('C:/Users/MSD/AppData/Local/Temp/claude/s/964812850785/scratchpad/sheet9.py')
s=p.read_text(encoding='utf8')
a="json.dump(S, open("
assert s.count(a)==1
s=s.replace(a,'''def sharp(group, k, old, new):
    """Replace the keys between two old frames with exact values: [frame, share of the change]."""
    t = S[group][k]
    va, vb = dict(map(tuple, t))[old[0]], dict(map(tuple, t))[old[1]]
    t = [x for x in t if x[0] not in old]
    S[group][k] = sorted(t + [[f, round(va + q * (vb - va), 4)] for f, q in new], key=lambda x: x[0])


CROUCH, LAND = [[125, 0], [126, .7], [127, 1]], [[174, 0], [175, .55], [176, 1]]
for k in ('lean', 'pitch', 'drop'):
    sharp('body', k, (125, 128), CROUCH)
    sharp('body', k, (174, 177) if k == 'drop' else (173, 176), LAND)
sharp('head', 'tilt', (125, 128), CROUCH)
sharp('head', 'nod', (126, 129), CROUCH)
sharp('head', 'tilt', (176, 179), [[175, 0], [176, .6], [177, 1]])
sharp('head', 'nod', (176, 178), [[175, 0], [176, .6], [177, 1]])
assert m[-1]['to'] == 'rest'
m[-1].update(start=174, steps=[.45, .9, 1.0])
S['fist'] = snaps(0, (123, 128, 1), (174, 177, 0))
'''+a)
p.write_text(s,encoding='utf8')
