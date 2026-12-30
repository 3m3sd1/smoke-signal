"""Hush's eyes after Kling take 2, for any scene: round when open, and an even, round-ended arch when happy.

The user chose both for every animation (28 December 2026). install(scene) changes an open copy, never the master.
The expression sliders on Head keep their names:
  nothing set  round open eye (the old flat oval is gone from rest; Squint, Sleepy and Concerned still narrow it)
  Surprise     the pop as the eyes spring open: 11% taller, same width
  Happy        the arch
Do not also stretch the eye objects. As the head turns to the side, the round shape hands over to the profile eye.
"""
import bpy

HALF = .060      # half the band's thickness
RADIUS = .2175   # of the arch's middle line
SPREAD = 1.258   # radians from the top of the arch to the middle of each round end
LIFT = .085      # top of the middle line above the eye's middle
TALL = 1.1
WIDE, HIGH = .92, 2.08   # round rest eye against the old flat oval
# Corrections by head turn in degrees. a > 0 when this eye is the near one, a < 0 when it is the far one.
FAR = '(1-.12*smoothstep(15,35,-a)-.2*smoothstep(35,50,-a)-.18*smoothstep(50,70,-a))'
FRONT = '(1-smoothstep(50,89,abs(a)))'                       # hands over to the profile eye
TURN = {
    'Round wide': f'1+{FRONT}*({WIDE}*(1+.1*smoothstep(15,50,a))-1)',
    'Round high': f'1+{FRONT}*({HIGH}*(1-.08*smoothstep(15,50,a))*{FAR}-1)',
    'Seat': FRONT,
    'Band wide': '1-.16*smoothstep(10,50,a)-.26*smoothstep(50,90,a)',
    'Band high': f'(1-.08*smoothstep(50,90,a))*{FAR}',
}


def mirrored(e):
    """The same correction for the other eye, whose near side is the opposite turn."""
    return e.replace('-a)', '1*a)').replace(',a)', ',-a)')


def install(scene, name='Kling happy eye'):
    eyes = [scene.objects[n] for n in ('Calm eye', 'Calm eye.001')]
    mods = [next(m for m in e.modifiers if m.type == 'NODES' and 'Expression fit' in m.name) for e in eyes]
    if mods[0].node_group.get(name):
        return
    group = mods[0].node_group.copy()
    group.name = f'22 | {name}'
    group[name] = True
    N, L = group.nodes, group.links
    ids = {n: group.interface.new_socket(n, in_out='INPUT', socket_type='NodeSocketFloat').identifier for n in ('Happy band', *TURN)}
    gin = next(n for n in N if n.type == 'GROUP_INPUT')
    by = {n.label: n for n in N}

    def math(op, a, b=0., c=None, clamp=False):
        n = N.new('ShaderNodeMath')
        n.operation, n.use_clamp = op, clamp
        for i, v in enumerate((a, b, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L.new(v, n.inputs[i])
        return n.outputs[0]

    dx, dz = by['Horizontal'].outputs[0], by['Vertical'].outputs[0]

    def reach(v):
        n = N.new('GeometryNodeAttributeStatistic')
        n.data_type, n.domain = 'FLOAT', 'POINT'
        L.new(gin.outputs['Surface'], n.inputs['Geometry'])
        L.new(math('ABSOLUTE', v), n.inputs[2])
        return n.outputs['Max']

    u = math('DIVIDE', dx, reach(dx))
    v = math('DIVIDE', dz, reach(dz))
    side = math('SQRT', math('MAXIMUM', math('SUBTRACT', 1., math('MULTIPLY', u, u)), 1e-6))
    v = math('MAXIMUM', math('MINIMUM', math('DIVIDE', v, side), 1.), -1.)
    s = math('MULTIPLY', u, RADIUS * SPREAD + HALF)
    past = math('MAXIMUM', math('SUBTRACT', math('ABSOLUTE', s), RADIUS * SPREAD), 0.)
    half = math('SQRT', math('MAXIMUM', math('SUBTRACT', HALF ** 2, math('MULTIPLY', past, past)), 0.))
    ring = math('ADD', math('MULTIPLY', v, half), RADIUS)
    angle = math('DIVIDE', s, RADIUS)
    x = math('ADD', math('MULTIPLY', math('MULTIPLY', ring, math('SINE', angle)), gin.outputs['Band wide']), by['Eye centre'].outputs['X'])
    z = math('SUBTRACT', math('MULTIPLY', ring, math('COSINE', angle)), RADIUS)
    z = math('ADD', math('ADD', math('MULTIPLY', math('MULTIPLY', z, TALL), gin.outputs['Band high']), LIFT), by['Eye centre'].outputs['Z'])

    for label, turned in (('Scale X', 'Round wide'), ('Scale Z', 'Round high')):
        value = by[label].inputs[1]
        L.new(math('MULTIPLY', value.links[0].from_socket, gin.outputs[turned]), value)
    weight = by['Ease from VDD'].inputs[1]
    L.new(math('MAXIMUM', weight.links[0].from_socket, gin.outputs['Seat']), weight)

    amount = gin.outputs['Happy band']
    for old, new, key in ((by['Gaze'].outputs[0], x, 'X'), (by['Expression'].outputs[0], z, 'Z')):
        targets = [l.to_socket for l in old.links]
        mixed = math('ADD', math('MULTIPLY', old, math('SUBTRACT', 1., amount)), math('MULTIPLY', new, amount))
        for t in targets:
            L.new(mixed, t)

    for eye, mod in zip(eyes, mods):
        kept = {i.identifier: mod.get(i.identifier) for i in mod.node_group.interface.items_tree
                if i.item_type == 'SOCKET' and i.in_out == 'INPUT' and i.socket_type == 'NodeSocketFloat'}
        mod.node_group = group
        for k, value in kept.items():
            mod[k] = value
        socket_of = {i.name: i.identifier for i in group.interface.items_tree if i.item_type == 'SOCKET'}
        drive = {n: next(d.driver for d in eye.animation_data.drivers if f'"{socket_of[n]}"' in d.data_path) for n in ('Width', 'Height', 'Look')}
        # Surprise was sized for the flat oval; on a round eye it is only the pop.
        for n, old, new in (('Width', '-.21*w', ''), ('Height', '-.52*w', '-.11*w')):
            assert old in drive[n].expression
            drive[n].expression = drive[n].expression.replace(old, new)
        yaw = next(v for v in drive['Look'].variables if v.name == 'yaw')
        near = -1 if eye.data.vertices[0].co.x < 0 else 1
        for n, k in ids.items():
            mod[k] = 0. if n == 'Happy band' else 1.
            d = eye.driver_add(f'modifiers["{mod.name}"]["{k}"]').driver
            d.type = 'SCRIPTED'
            for var in drive['Width'].variables if n == 'Happy band' else [yaw]:
                v = d.variables.new()
                v.name, v.type = var.name, var.type
                v.targets[0].id, v.targets[0].data_path = var.targets[0].id, var.targets[0].data_path
            if n == 'Happy band':
                d.expression = '((1-b)/max(1,q+h+c+t+w))*h'
            else:
                d.variables[0].name = 'a'
                d.expression = TURN[n] if near > 0 else mirrored(TURN[n])
            assert len(d.expression) < 256, (n, len(d.expression))
