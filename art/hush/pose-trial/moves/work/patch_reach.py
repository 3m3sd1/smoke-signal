from pathlib import Path
p=Path('work/reach.py'); t=p.read_text(encoding='utf8')
i=t.index('t=t[:i]+"""'); j=t.index('""" +t[j:]') if '""" +t[j:]' in t else t.index('"""+t[j:]')
new='''t=t[:i]+"""UP2 = dict(lean=-10, pitch=-6, drop=0)
head0 = P['Head'].matrix_basis.copy()
plain = body
def body(lean=0, pitch=0, drop=0, tilt=0, nod=0):
    P['Head'].matrix_basis = head0
    plain(lean, pitch, drop)
    m = P['Head'].matrix.copy(); t = Matrix.Translation(m.translation)
    P['Head'].matrix = t @ Matrix.Rotation(-math.radians(tilt), 4, TOWARD) @ Matrix.Rotation(math.radians(nod), 4, RIGHT) @ t.inverted() @ m
    update()
UP3 = dict(lean=-10, pitch=-6, drop=0, tilt=-9, nod=-9)
S7 = (.5, .85, .1, .149)
TRIALS = (
    ('raised', 'rest', UPB, (.8, .6, .1, .148), (.95, .24, .2), (.42, .8, .43), 15),
    ('pull-g', 'raised', LOW, (.25, -.6, .8, .148), (.62, -.7, .36), (-.38, -.14, .92), 5),
    ('out-b', 'pull-g', dict(lean=-1, pitch=-5, drop=-.2), (.3, .3, 0, .04), (.88, -.45, .15), (.75, -.25, .6), 5),
    ('hi-e', 'raised', UP3, S7, (.72, .68, .1), (.45, .88, .15), 15),
    ('hi-f', 'raised', UP3, S7, (.66, .74, .15), (.35, .92, .2), 15),
    ('hi-g', 'raised', UP3, S7, (.6, .78, .2), (.4, .88, .25), 15),
    ('hi-h', 'raised', UP3, S7, (.55, .82, .15), (.5, .85, .15), 15),
    ('hi-i', 'raised', UP3, S7, (.6, .78, .2), (.25, .95, .2), 15),
)

'''
p.write_text(t[:i]+new+t[j:].replace("('side', turns.get('side'))","('out-b', turns.get('out-b'))"),encoding='utf8')
