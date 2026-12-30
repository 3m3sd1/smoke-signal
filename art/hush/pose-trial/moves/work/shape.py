from pathlib import Path
p=Path('motion_sheet.py'); s=p.read_text(encoding='utf8')
a="""class Move:
"""
b='''def shape(h, a, b):
    """Share of a stroke covered on each frame. Many small shares at the start or end mean easing; one big share means a hit."""
    first, last = max(a - 3, 0), min(b + 3, len(h) - 1)
    part = -np.diff(h[first:last + 1]) / (h[a] - h[b])
    return [round(100 * float(x)) for x in part if x > .02]


class Move:
'''
assert s.count(a)==1; s=s.replace(a,b)
a=", fastest {m.speed[a + 1:b + 1].max():.0f} px/s')"
assert s.count(a)==1
s=s.replace(a,a[:-2]+"; share per frame {shape(m.fist, a, b)} %{easing(shape(m.fist, a, b), m.fps)}')")
a="class Move:\n"
s=s.replace(a,'''def easing(parts, fps):
    top = max(parts)
    return '' if top >= 45 else f'  <- EASED: no frame covers more than {top}%'


'''+a,1)
p.write_text(s,encoding='utf8')
