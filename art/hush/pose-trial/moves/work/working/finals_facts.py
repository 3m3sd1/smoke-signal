import bpy, sys
from pathlib import Path
for p in sys.argv[sys.argv.index('--') + 1:]:
    bpy.ops.wm.open_mainfile(filepath=p)
    ends = sum(o.type == 'MESH' and bool(o.data.materials) and bool(o.data.materials[0]) and o.data.materials[0].name.startswith('Roll end') for o in bpy.data.objects)
    paints = sorted((m.name, round(float(n.inputs[1].default_value), 3)) for m in bpy.data.materials if m.node_tree for n in m.node_tree.nodes if n.type == 'MATH' and n.operation == 'GREATER_THAN')
    ramps = [(m.name, n.name, tuple(round(c, 3) for e in n.color_ramp.elements for c in (e.position, *e.color))) for m in bpy.data.materials if m.node_tree for n in m.node_tree.nodes if n.type == 'VALTORGB']
    vals = sorted((m.name, n.name, tuple(round(float(x), 3) for i in n.inputs if hasattr(i, 'default_value') and i.type in ('VALUE', 'RGBA') for x in (i.default_value if i.type == 'RGBA' else [i.default_value]))) for m in bpy.data.materials if m.node_tree and not m.name.startswith('Roll end') for n in m.node_tree.nodes)
    import hashlib
    each = {}
    for v in vals + ramps: each.setdefault(v[0], []).append(v)
    print('FACT', Path(p).stem, 'rollends', ends, 'paint', hashlib.md5(repr(sorted((k, sorted(map(repr, v))) for k, v in each.items())).encode()).hexdigest()[:8], len(each), flush=True)
