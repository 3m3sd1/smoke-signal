"""Let the tunic give way where his right shoulder (screen left) touches the scarf collar, instead of passing through it.

install(scene) changes an open copy, never the master. The scarf does not move. Only that shoulder: on the left one, raised for the
fist, the same push put a new ink mark on the sleeve, while the overlap there stays hidden under the scarf.
"""
import bpy

SCARF, TUNIC, NAME = 'Scarf \u2022 bias folds', 'Tunic', 'Tunic | Collar clearance'
GAP = .03        # left between cloth and scarf, before the lining is added
REACH = .14      # only cloth this close to the scarf can move
PASSES = 4


def install(scene, gap=GAP):
    tunic = scene.objects[TUNIC]
    if NAME in tunic.modifiers:
        return
    g = bpy.data.node_groups.new(NAME, 'GeometryNodeTree')
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N, L = g.nodes, g.links
    gin, out = N.new('NodeGroupInput'), N.new('NodeGroupOutput')
    scarf, place, normal = N.new('GeometryNodeObjectInfo'), N.new('GeometryNodeInputPosition'), N.new('GeometryNodeInputNormal')
    scarf.transform_space = 'RELATIVE'
    scarf.inputs['Object'].default_value = scene.objects[SCARF]
    near = N.new('GeometryNodeProximity')
    near.target_element = 'FACES'
    L.new(scarf.outputs['Geometry'], near.inputs[0])
    side = N.new('GeometryNodeSampleNearestSurface')
    side.data_type = 'FLOAT_VECTOR'
    L.new(scarf.outputs['Geometry'], side.inputs['Mesh'])
    L.new(normal.outputs[0], side.inputs['Value'])

    def vec(op, a, b):
        n = N.new('ShaderNodeVectorMath')
        n.operation = op
        L.new(a, n.inputs[0])
        L.new(b, n.inputs['Scale' if op == 'SCALE' else 1])
        return n.outputs['Value' if op == 'DOT_PRODUCT' else 'Vector']

    def math(op, a, b):
        n = N.new('ShaderNodeMath')
        n.operation = op
        for i, v in enumerate((a, b)):
            if isinstance(v, float):
                n.inputs[i].default_value = v
            else:
                L.new(v, n.inputs[i])
        return n.outputs[0]

    across = N.new('ShaderNodeSeparateXYZ')
    L.new(place.outputs[0], across.inputs[0])
    right = math('LESS_THAN', across.outputs['X'], -.3)
    mesh = gin.outputs[0]
    for _ in range(PASSES):                  # the folds are bumpy, so one push can land on the next ridge
        unit = N.new('ShaderNodeVectorMath')
        unit.operation = 'NORMALIZE'
        L.new(side.outputs['Value'], unit.inputs[0])
        away = unit.outputs['Vector']
        clear = vec('DOT_PRODUCT', vec('SUBTRACT', place.outputs[0], near.outputs['Position']), away)
        push = math('MAXIMUM', math('SUBTRACT', gap, clear), 0.)
        push = math('MULTIPLY', push, math('LESS_THAN', near.outputs['Distance'], REACH))
        push = math('MULTIPLY', push, right)
        move = N.new('GeometryNodeSetPosition')
        L.new(mesh, move.inputs['Geometry'])
        L.new(vec('SCALE', away, push), move.inputs['Offset'])
        mesh = move.outputs[0]
    L.new(mesh, out.inputs[0])
    m = tunic.modifiers.new(NAME, 'NODES')
    m.node_group = g
    tunic.modifiers.move(len(tunic.modifiers) - 1, list(tunic.modifiers.keys()).index('Drape') + 1)
