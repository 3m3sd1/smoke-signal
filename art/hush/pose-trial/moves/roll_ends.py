"""Keeps the flat ends of the scroll's rolls from turning into solid ink.

The roll's paint inks whatever faces away from the camera. On the flat end that is all or nothing, so the whole end went black
as the scroll tilted. This leaves the ink on the round side and takes it off the ends. Nothing else changes.

As a script: blender -b SCENE -P roll_ends.py -- save       patches and saves the opened scene (copies only)
"""
import sys

import bpy

NAME = 'Not on the flat ends'


def guard(m, axis):
    """Ink only where the surface does not point along `axis`; with no axis, no ink at all."""
    t = m.node_tree
    ink = next(n for n in t.nodes if n.type == 'MATH' and n.operation == 'GREATER_THAN')
    if axis is None:
        ink.inputs[1].default_value = 2.
        return
    target = ink.outputs[0].links[0].to_socket
    where = t.nodes.new('ShaderNodeTexCoord')       # surface direction in the piece's own space
    split = t.nodes.new('ShaderNodeSeparateXYZ')
    flat, side, both = (t.nodes.new('ShaderNodeMath') for _ in range(3))
    flat.operation = 'ABSOLUTE'
    side.operation, side.inputs[1].default_value = 'LESS_THAN', .8
    both.operation, both.name, both.label = 'MULTIPLY', NAME, NAME
    t.links.new(where.outputs['Normal'], split.inputs[0])
    t.links.new(split.outputs[axis], flat.inputs[0])
    t.links.new(flat.outputs[0], side.inputs[0])
    t.links.new(ink.outputs[0], both.inputs[0])
    t.links.new(side.outputs[0], both.inputs[1])
    t.links.new(both.outputs[0], target)


def install():
    """Every piece on the two spindles gets its own paint, so the sheet and the brush keep theirs."""
    done, made = [], {}
    for o in bpy.data.objects:
        if not (o.parent and o.parent.name in ('Upper | Spindle', 'Lower | Spindle')) or o.type != 'MESH':
            continue
        size = [max(v.co[i] for v in o.data.vertices) - min(v.co[i] for v in o.data.vertices) for i in range(3)]
        if o.name.startswith(('Tight paper coil', 'Spindle core')):
            axis = None                             # thin lines and dots drawn on the end itself
        else:
            axis = size.index(max(size) if 'vellum' in o.name else min(size))
        m = o.data.materials[0]
        if m.name.startswith('Roll end'):
            continue
        if (m.name, axis) not in made:
            made[m.name, axis] = m.copy()
            made[m.name, axis].name = f'Roll end {axis} | {m.name}'
            guard(made[m.name, axis], axis)
        o.data.materials[0] = made[m.name, axis]
        done.append(o.name)
    return f'{len(done)} pieces, {len(made)} paints'


if __name__ == '__main__' and sys.argv[-1] == 'save':
    print('ROLL', install())
    bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath, compress=True)
