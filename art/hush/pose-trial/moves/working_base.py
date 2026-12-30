"""Working and its moves in and out on the v6 arms. New files only; the originals are read, never saved.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P working_base.py -- NAME
NAME is working (298-frame loop) or a move such as quiet-working-060 (original generators, 55 frames).

The v6 arms are shorter than the reach the old rig allowed, so the scroll is held .043 closer, .059 higher and 7 degrees flatter, and the
writing palm comes .196 in, .088 out and .108 down (found with working_search.py). The brush is aimed from its tip to the palm, so every
stroke, its timing and the ink stay the same.
Writes work/working/NAME-legacy.blend (old rig, new reach), NAME-context.blend (v6 arms) and NAME.blend (round eyes, collar, mask shine).
"""
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Matrix

HERE = Path(__file__).resolve().parent
HUSH = HERE.parents[1]
OUT = HERE / 'work/working'
OUT.mkdir(parents=True, exist_ok=True)
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
name = sys.argv[-1]
EDITS = (('centre=Vector((-.12,-1.635,1.615))', 'centre=Vector((-.12,-1.592,1.674))'),
         ('page=centre+pitch@Vector((uv.x,uv.y,.009+height))', 'page=centre+pitch@Vector((uv.x,uv.y,.013+height))'),
         ('palm+=Vector((-.022,-.085,-.052))*sweep', 'palm+=Vector((-.03,-.02,-.052))*sweep'),   # the old push out snapped the shorter arm straight
         ('pitch=rot(43+1.5', 'pitch=rot(36+1.5'),
         ('+.037*sin(4*pi*t/149)))\n', '+.037*sin(4*pi*t/149)))+Vector((-.088,.196,-.108))\n'))


def edited(path, *extra):
    text = path.read_text(encoding='utf8')
    for old, new in (*EDITS, *extra):
        assert text.count(old) == 1, (path.name, old, text.count(old))
        text = text.replace(old, new)
    return compile(text, str(path), 'exec')


bpy.context.preferences.filepaths.save_version = 0
legacy = OUT / f'{name}-legacy.blend'
if name == 'working':
    build = HUSH / 'working-table/build.py'
    code = edited(build, ("str(root/(title+'.blend'))", f'{str(legacy)!r}'),
                  ("perform('Pickup')\nif 'draft' not in sys.argv:\n    perform('Quiet')\n    perform('Writing')", "perform('Writing')"))
    exec(code, {'__name__': 'working_build', '__file__': str(build)})
    frames = tuple(range(1, 299))
else:
    source, target, start = name.split('-')
    folder = HUSH / 'transitions/motion'
    sys.path.insert(0, str(folder))
    from layout import DESK, bridges
    module = {'__name__': 'desk', '__file__': str(folder / 'desk.py')}
    exec(edited(folder / 'desk.py'), module)
    clip = next(c for c in bridges if (c['source'], c['target'], c['start']) == (source, target, int(start)))
    bpy.ops.wm.open_mainfile(filepath=str(DESK / 'Desk-Quiet.blend'))
    s = bpy.context.scene
    frames = tuple(f for f, _ in module['Desk'](s).bake(clip))
    assert frames == tuple(range(frames[0], frames[0] + len(frames))), 'choose a move that does not cross the loop seam'
    s.frame_start, s.frame_end = frames[0], frames[-1]
    s.frame_set(frames[0])
    bpy.ops.wm.save_as_mainfile(filepath=str(legacy), compress=True)
print('LEGACY', name, frames[0], frames[-1], flush=True)

# The same conversion Quiet used, without an approved pose to join.
context = HERE.parent / 'v6/context/build.py'
prefix = context.read_text(encoding='utf8').split('assert bpy.app.background\n', 1)[0]
C = {'__name__': 'context', '__file__': str(context)}
exec(compile(prefix, str(context), 'exec'), C)
bpy.ops.wm.open_mainfile(filepath=str(legacy))
s = bpy.context.scene
rig = s.objects[C['RIG']]
values, arms = {}, {}
for f in frames:
    s.frame_set(f)
    values[f] = C['snapshot'](s)
    arms[f] = {b.name: b.matrix.copy() for b in rig.pose.bones if b.name.split('.')[0] in C['ARM'] + ('Torso',)}
bpy.ops.wm.open_mainfile(filepath=str(C['V6'] / 'Quiet-119.blend'))
s = bpy.context.scene
rig = s.objects[C['RIG']]
rest = {b.name: b.bone.matrix_local.copy() for b in rig.pose.bones}
missing = [k for k in values[frames[0]] if C['lookup'](s, k) is None and k[0] != 'bone']
print('NOT IN V6 SCENE', missing[:10], len(missing), flush=True)
samples, short, bend = {}, [], []
s.frame_start, s.frame_end = frames[0], frames[-1]
for f in frames:
    s.frame_set(f)
    C['transfer_body'](s, values[f])
    row, bent = [], []
    for side in ('.L', '.R'):
        k = C['solve'](arms[f], rest, side)
        row.append(k['short'])
        bent.append(C['controls'](rig, rest, k, side)[0])
    short.append(row)
    bend.append(bent)
    bpy.context.view_layer.update()
    samples[f] = C['snapshot'](s)
short, bend = np.array(short), np.array(bend)
for i, side in enumerate(('left, scroll', 'right, brush')):
    print('SHORT', name, side, 'most', short[:, i].max().round(4), 'frames over .002', [f for f, v in zip(frames, short[:, i]) if v > .002][:60],
          'elbow bend', bend[:, i].min().round(1), bend[:, i].max().round(1), flush=True)
C['save_samples'](s, samples, frames)
s.timeline_markers.clear()
s.use_preview_range = False

# Belt timing and buckle raise, as in quiet_base.py.
for part in ('Crossbody \u2022 front', 'Crossbody \u2022 rear', 'Buckle'):
    shape = s.objects[part].data.shape_keys
    for f in frames:
        shape.eval_time = 10 * f
        shape.keyframe_insert('eval_time', frame=f)
    for p in shape.animation_data.action.fcurves.find('eval_time').keyframe_points:
        p.interpolation = 'LINEAR'
for block in s.objects['Buckle'].data.shape_keys.key_blocks:
    p = np.array([x.co for x in block.data])
    n = np.linalg.svd(p - p.mean(0), full_matrices=False)[2][2]
    n *= -np.sign(n[1]) * .012
    for x in block.data:
        x.co = np.array(x.co) + n
        if hasattr(x, 'handle_left'):
            x.handle_left, x.handle_right = np.array(x.handle_left) + n, np.array(x.handle_right) + n
s.frame_set(frames[0])
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f'{name}-context.blend'), compress=True)

import collar_clearance
import kling_eyes
import mask_shine
head = rig.pose.bones['Head']
curves = rig.animation_data.action.fcurves
for prop in ('Squint', 'Concerned'):     # both narrow the eyes; the user wants them round
    c = curves.find(f'pose.bones["Head"]["{prop}"]')
    if c:
        print('EYES', prop, 'was', round(min(p.co.y for p in c.keyframe_points), 3), round(max(p.co.y for p in c.keyframe_points), 3))
        curves.remove(c)
    head[prop] = 0.
kling_eyes.install(s)
collar_clearance.install(s)
mask_shine.install(s, *mask_shine.SOFT)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f'{name}.blend'), compress=True)
print('SAVED', name, flush=True)
