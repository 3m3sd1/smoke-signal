"""Like ids.py but one flat colour per part group, to look for bare edges anywhere: blender -b SCENE -P ids_parts.py -- OUT frame ..."""
import sys
from pathlib import Path

import bpy

a = sys.argv[sys.argv.index('--') + 1:]
out, frames = Path(a[0]), [int(x) for x in a[1:]]
s = bpy.context.scene
r = s.render
# group number = red / 16. 0 is for parts that carry no ink by design or lie flat on another part
GROUPS = [('satchel', 'foldover'), ('scarf', 'knot'), ('pine hood',), ('tunic',), ('glove', 'glove.001'), ('gauntlet',), ('trouser',), ('boot upper', 'sole', 'folded boot'),
          ('sheath', 'brass end', 'cap trim', 'tip', 'wrap', 'gold accent', 'diamond'), ('crossbody', 'buckle'), ('blade',)]
for o in bpy.data.objects:
    if o.type not in ('MESH', 'CURVE', 'SURFACE'):
        continue
    k = next((i + 1 for i, g in enumerate(GROUPS) if o.name.lower().startswith(g)), 0)
    o.color = (k * 16 / 255, 0, 0, 1)
    if o.name.startswith(('Fly ', 'Slash trail')):
        o.animation_data_clear()
        o.hide_render = True
r.engine = 'BLENDER_WORKBENCH'
r.use_freestyle = r.use_compositing = False
r.film_transparent = True
r.resolution_percentage = 200
sh = s.display.shading
sh.light, sh.color_type = 'FLAT', 'OBJECT'
sh.show_shadows = sh.show_cavity = sh.show_object_outline = sh.show_specular_highlight = False
s.display.render_aa = 'OFF'
s.view_settings.view_transform = 'Raw'
s.view_settings.look = 'None'
r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGBA'
for f in frames:
    s.frame_set(f)
    r.filepath = str(out / f'{f:03d}.png')
    bpy.ops.render.render(write_still=True)
