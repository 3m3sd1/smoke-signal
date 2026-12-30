"""Livelier Quiet -> Attention timing on the v6 arms, with the belt keys restored. Writes new copies only.

blender -b --factory-startup --disable-autoexec -P build.py -- quiet|bridge|attention
"""
import json
from pathlib import Path
import sys

import bpy
import numpy as np

OUT = Path(__file__).resolve().parent
SRC = OUT.parent / 'v6/context'
RIG = '22 | Body rig'
BELT = ('Crossbody • front', 'Crossbody • rear', 'Buckle')
SCARF = ('Scarf • fold', 'Scarf • windward')
P1, P2, P3, P4 = 120, 134, 148, 162            # approved poses in the source lift
ARM = ('Shoulder Move.L', 'Upper FK.L', 'Bend FK.L', 'Forearm Roll.L', 'Wrist FK.L')
HEAD = ('Neck', 'Head')
HEAD_CLOCK = ((120, 120), (131, 137), (162, 162))   # new frame, source frame: head arrives about 6 frames sooner
# New frame, then the pose: approved poses 1-4, a dip below pose 1, and a small rise past pose 4.
TIMES = dict(rest=120, dip=129, linger=133, lift=137, high=146, over=152, settle=158, end=162)
DIP, DIP_ROLL, OVER, OVER_ROLL = 1.1, .2, .2, .03
# Scarf wave: tail, bend at the tip in radians, frames it lags the upper tail. One swing takes PERIOD frames.
WAVE, PERIOD, TRAVEL = (('Scarf • windward', .62, 0), ('Scarf • fold', .55, 2.5)), 15, 1.9


def pchip(x, y, xs, ends=(None, None)):
    """Shape-preserving cubic: no wobble between keys, flat at turning points."""
    x, y = np.array(x, float), np.array(y, float)
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    m[0] = d[0] if ends[0] is None else ends[0]
    m[-1] = d[-1] if ends[1] is None else ends[1]
    out = []
    for v in xs:
        i = min(max(int(np.searchsorted(x, v, 'right')) - 1, 0), len(h) - 1)
        t = (v - x[i]) / h[i]
        out.append((2*t**3-3*t*t+1)*y[i] + (t**3-2*t*t+t)*h[i]*m[i] + (3*t*t-2*t**3)*y[i+1] + (t**3-t*t)*h[i]*m[i+1])
    return out


def rewrite(curve, frames, values):
    curve.keyframe_points.clear()
    curve.keyframe_points.add(len(frames))
    curve.keyframe_points.foreach_set('co', [v for pair in zip(frames, values) for v in pair])
    for p in curve.keyframe_points:
        p.interpolation = 'LINEAR'
    curve.update()


def cache(scene, names, frames):
    for name in names:
        shape = scene.objects[name].data.shape_keys
        assert not shape.use_relative
        for frame in frames:
            shape.eval_time = 10 * frame
            shape.keyframe_insert('eval_time', frame=frame)
        for p in shape.animation_data.action.fcurves.find('eval_time').keyframe_points:
            p.interpolation = 'LINEAR'


def retime(scene, frames):
    clock = pchip(*zip(*HEAD_CLOCK), frames, (1, None))
    rig = scene.objects[RIG].animation_data.action
    curves = list(rig.fcurves)
    # Head group: head, neck, face, eyes and the matching view correction and hood shapes.
    head = [c for c in curves if any(c.data_path.startswith(f'pose.bones["{b}"]') for b in HEAD)]
    head += list(scene.objects['22 | View correction'].animation_data.action.fcurves)
    for obj in scene.objects:
        shape = getattr(obj.data, 'shape_keys', None)
        if shape and shape.animation_data and shape.animation_data.action:
            head += [c for c in shape.animation_data.action.fcurves if c.data_path.startswith('key_blocks')]
    for c in head:
        rewrite(c, frames, [c.evaluate(t) for t in clock])
    arm = [c for c in curves if any(c.data_path.startswith(f'pose.bones["{b}"]') for b in ARM)]
    groups = {}
    for c in arm:
        groups.setdefault(c.data_path, []).append(c)
    times = list(TIMES.values())
    for path, group in groups.items():
        a, b, c3, d = (np.array([c.evaluate(f) for c in group]) for f in (P1, P2, P3, P4))
        slopes = [np.array([c.evaluate(f) - c.evaluate(g) for c in group]) for f, g in ((P1 + 1, P1), (P4, P4 - 1))]
        if 'quaternion' in path:                 # keep neighbouring poses on the same side
            for prev, q in ((a, b), (b, c3), (c3, d)):
                if prev @ q < 0:
                    q *= -1
        kd, ko = (DIP_ROLL, OVER_ROLL) if 'Roll' in path else (DIP, OVER)
        if 'Shoulder Move' in path:
            kd, ko = 0, 0                        # stay inside the native shoulder limit
        dip, over = a + kd * (a - b), d + ko * (d - c3)
        keys = [a, dip, a + .8 * (dip - a), b, c3, over, d + .15 * (over - d), d]
        result = np.array([pchip(times, [k[i] for k in keys], frames, (slopes[0][i], slopes[1][i]))
                           for i in range(len(group))])
        if 'quaternion' in path:
            result /= np.linalg.norm(result, axis=0)
        for i, c in enumerate(group):
            rewrite(c, frames, result[i])
    print('RETIMED', len(head), 'head curves,', len(arm), 'arm curves', flush=True)


def wave(scene, frames):
    """Bend each tail in the picture plane without stretching it. Still at both joins, liveliest in the middle."""
    view = np.array(scene.camera.matrix_world)[:3, :3]
    up, axis = view[:, 1], view[:, 2] / np.linalg.norm(view[:, 2])
    smooth = lambda t: (lambda x: x**3 * (x * (6 * x - 15) + 10))(min(max(t, 0), 1))

    def turn(a, v):                              # rotate rows of v about the view axis by angles a
        c, s = np.cos(a)[:, None], np.sin(a)[:, None]
        return v * c + np.cross(axis, v) * s + axis * (v @ axis)[:, None] * (1 - c)

    for name, bend, lag in WAVE:
        obj = scene.objects[name]
        keys, n = obj.data.shape_keys.key_blocks, len(obj.data.vertices)
        travel = []
        for frame in frames:
            block = keys[frame]
            assert abs(block.frame - 10 * frame) < .1
            p = np.empty(n * 3)
            block.data.foreach_get('co', p)
            p = p.reshape(-1, 3)
            root = p[np.argsort(-p[:, 0])[:n // 20]].mean(0)
            reach = np.linalg.norm(p - root, axis=1)
            u = reach / reach.max()
            grid = np.linspace(0, 1, 25)
            mid = np.array([p[np.abs(u - g) < .05].mean(0) for g in grid])
            strength = smooth((frame - 120) / 7) * smooth((162 - frame) / 16)
            phase = 2 * np.pi * (frame - 120 - lag) / PERIOD

            def theta(v):                        # the tails point left, so a negative turn lifts the tip
                return -bend * strength * v**1.2 * (np.sin(phase - TRAVEL * v) + .2)

            steps = turn(theta((grid[1:] + grid[:-1]) / 2), np.diff(mid, axis=0))
            bent = np.vstack([mid[:1], mid[0] + np.cumsum(steps, 0)])
            along = lambda c: np.column_stack([np.interp(u, grid, c[:, i]) for i in range(3)])
            q = along(bent) + turn(theta(u), p - along(mid)) if strength else p
            block.data.foreach_set('co', q.ravel())
            tip = int(np.argmax(u))
            travel.append(float((q - p)[tip] @ up) * 448 / scene.camera.data.ortho_scale)
        print('WAVE', ascii(name), 'tip lift px', ' '.join(f'{t:.0f}' for t in travel), flush=True)


route = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.open_mainfile(filepath=str(SRC / f'{route}-context.blend'))
scene = bpy.context.scene
frames = list(range(scene.frame_start, scene.frame_end + 1))
if route == 'bridge':
    retime(scene, frames)
    cache(scene, SCARF, frames)                  # the source snaps to an old scarf shape at 134 and 148
    wave(scene, frames)
cache(scene, BELT, frames)
scene.frame_set(frames[0])
bpy.context.preferences.filepaths.save_version = 0
target = OUT / f'{route}-context.blend'
assert target.parent != SRC
bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
print('SAVED', target.name, frames[0], frames[-1], flush=True)
