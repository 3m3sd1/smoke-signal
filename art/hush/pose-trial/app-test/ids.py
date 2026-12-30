"""Which part is seen where, as flat colours: blender -b SCENE -P ids.py -- OUT frame ...
Red satchel, green scarf, blue everything else. Same camera and 200% size as the sleep renders. The scene is never saved."""
import sys
from pathlib import Path

import bpy

a = sys.argv[sys.argv.index('--') + 1:]
out, frames = Path(a[0]), [int(x) for x in a[1:]]
s = bpy.context.scene
r = s.render


def family(o):
    names = []
    while o:
        names.append(o.name.lower())
        o = o.parent
    return names


count = {}
for o in bpy.data.objects:
    if o.type not in ('MESH', 'CURVE', 'SURFACE'):
        continue
    n = o.name.lower()
    k = 'scarf' if 'scarf' in n else 'bag' if any(w in n for w in ('satchel', 'bag', 'pouch', 'flap')) else 'rest'
    count.setdefault(k, []).append(o.name.encode('ascii', 'replace').decode())
    o.color = {'bag': (1, 0, 0, 1), 'scarf': (0, 1, 0, 1), 'rest': (0, 0, 1, 1)}[k]
    if o.name.startswith(('Fly ', 'Slash trail')):
        o.hide_render = True
        o.animation_data_clear()
print('PARTS', {k: v if k != 'rest' else len(v) for k, v in count.items()})
if a[-1] == '0':
    print('NAMES', sorted(count['rest']))
    sys.exit()
r.engine = 'BLENDER_WORKBENCH'
r.use_freestyle = False
r.use_compositing = False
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
print('DONE', len(frames))
