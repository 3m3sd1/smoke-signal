from pathlib import Path
p=Path('C:/Users/MSD/AppData/Local/Temp/claude/s/964812850785/scratchpad/sheet9.py')
s=p.read_text(encoding='utf8')
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('def snaps(first', '''swap('build_landed.py', "            if t < n:\\n", """            if 'steps' in move:                  # exact share of the turn on each frame after the start: no easing
                u = float(np.interp(move['steps'][min(max(t - 1, 0), len(move['steps']) - 1)] * total[-1], total, fine)) if t else 0.
            elif t < n:
""")


def hit(a, b):
    """The slam: still until 149, a quarter of the way at 150, all the way at 151, then still."""
    return [[149, a], [150, round(a + .25 * (b - a), 4)], [151, b]]


def slam(keys, a, b):
    return sorted(keys + hit(a, b), key=lambda k: k[0])


def snaps(first''')
r("m[2].update(start=149, turn_per_frame=45, ramp_in=.6, ramp_out=.6)","m[2].update(start=149, steps=[.25, 1.0])")
r("(148, 151, 4), (153, 156, 3), (163","(149, 151, 3), (163")
r("(148, 151, 14), (153, 156, 12), (163","(149, 151, 12), (163")
r("(148, 151, 0.34), (153, 156, 0.315), (158","(149, 151, 0.315), (158")
r("(149, 152, 3), (166","(149, 151, 3), (166")
r("(149, 152, 6), (154, 157, 3), (158","(149, 151, 3), (158")
r("json.dump(S","""for group, k, a, b in (('body', 'lean', -10, 3), ('body', 'pitch', -6, 12), ('body', 'drop', .005, .315), ('head', 'tilt', -9, 3), ('head', 'nod', -9, 3)):
    keys = [x for x in S[group][k] if x[0] not in (149, 151)]
    assert [149, a] in S[group][k] and [151, b] in S[group][k], (k, S[group][k])
    S[group][k] = slam(keys, a, b)
json.dump(S""")
p.write_text(s,encoding='utf8')
