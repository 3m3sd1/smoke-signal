"""Where body, hands and tools are in each accepted scene: blender -b SCENE -P att_facts.py -- frame..."""
import sys
from math import degrees
import bpy
s = bpy.context.scene
for o in s.objects:
    if o.type in ('MESH', 'CURVE', 'GREASEPENCIL'):
        o.hide_viewport = True
P = s.objects['22 | Body rig'].pose.bones
v = lambda x: ' '.join(f'{a:6.3f}' for a in x)
print('RANGE', s.frame_start, s.frame_end, bpy.data.filepath[-30:])
for f in map(int, sys.argv[sys.argv.index('--') + 1:]):
    s.frame_set(f)
    e = lambda b: v(degrees(a) for a in P[b].matrix.to_euler())
    print('AT', f, '| torso', v(P['Torso'].matrix.translation), e('Torso'), '| head', e('Head'), '| gaze', *(round(P['Head'].get(k, 0), 2) for k in ('Gaze X', 'Gaze Y')))
    print('   L', v(P['Shoulder.L'].matrix.translation), '|', v(P['Elbow.L'].matrix.translation), '|', v(P['Hand.L'].matrix.translation), '| R', v(P['Hand.R'].matrix.translation),
          '| scroll', v(s.objects['Scroll | Paper centre'].matrix_world.translation), '| brush', v(s.objects['Brush | Ink tip'].matrix_world.translation))
