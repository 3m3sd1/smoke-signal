import bpy
s = bpy.context.scene
for n in ('Crossbody • front', 'Crossbody • rear', 'Buckle', 'Satchel', 'Foldover flap', 'Tunic', 'Gauntlet'):
    o = s.objects[n]
    sk = getattr(o.data, 'shape_keys', None)
    print('O', n, o.type, 'parent', getattr(o.parent, 'name', None), o.parent_type, o.parent_bone, 'mods', [(m.name, m.type) for m in o.modifiers],
          'keys', len(sk.key_blocks) if sk else 0, 'groups', [g.name for g in o.vertex_groups][:8], 'cons', [c.type for c in o.constraints])
