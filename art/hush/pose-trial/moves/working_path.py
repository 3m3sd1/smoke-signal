"""Brush angle per frame for the writing loop, with the human grip: clear of the scroll's roller, the face, the hood and the scarf.

blender -b --factory-startup --disable-autoexec work/working/working.blend --python-exit-code 1 -P working_path.py -- HEIGHT OUT.json [DX DY DZ of the scroll]
The tip path is not touched. Writes {height, frames: {f: [axis x, y, z, height]}} for working_grip.py.
"""
import json
from math import degrees
from pathlib import Path
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / 'landed/arm-match/work')]
import brush_grip
from working_grip import grip_arm

height, out, *OFF = sys.argv[sys.argv.index('--') + 1:]
height, OFF = float(height), Vector(map(float, OFF or (0, 0, 0)))      # OFF moves the paper, scroll and strokes together
STEP, LAST, SECONDS = 6, 298, 75
s = bpy.context.scene
s.render.use_simplify, s.render.simplify_subdivision = True, 0
rig, brush = s.objects['22 | Body rig'], s.objects['Brush | Ink tip']
P = rig.pose.bones
rest = {b.name: b.bone.matrix_local.copy() for b in P}
BODY, ROLL = ('Pine hood', 'Face wrap', 'Scarf \u2022 bias folds'), 'Upper | Rolled vellum'
SHEET = 'Parchment'
for o in s.objects:
    if o.type in ('MESH', 'CURVE') and o.name not in (*BODY, ROLL, SHEET):
        o.hide_viewport = True
brush_grip.dent(s, rig)
g = s.objects['Glove'].data
v = np.empty(len(g.vertices) * 3)
g.shape_keys.key_blocks[brush_grip.KEY].data.foreach_get('co', v)
m = np.array(rig.data.bones['Hand.R'].matrix_local.inverted() @ rig.matrix_world.inverted() @ s.objects['Glove'].matrix_world)
v = v.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
rng = np.random.default_rng(1)
GLOVE = [v[0]]                    # 40 points spread over the glove
d = np.linalg.norm(v - v[0], axis=1)
for _ in range(39):
    GLOVE.append(v[d.argmax()])
    d = np.minimum(d, np.linalg.norm(v - GLOVE[-1], axis=1))
GLOVE = [Vector(p.tolist()) for p in GLOVE]


def tree(n):
    e = s.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get())
    e.data.calc_loop_triangles()
    return BVHTree.FromPolygons([e.matrix_world @ p.co + (OFF if n == ROLL else Vector()) for p in e.data.vertices], [tuple(t.vertices) for t in e.data.loop_triangles], all_triangles=True)


def room(t, p):
    hit, n, _, far = t.find_nearest(p, .5)
    return .5 if hit is None or far > .1 else far if (p - hit).dot(n) > 0 else -far


def head():
    """The hood as an ellipsoid: centre and half sizes. Sure about inside and outside, unlike the open meshes."""
    e = s.objects['Pine hood'].evaluated_get(bpy.context.evaluated_depsgraph_get())
    p = np.array([e.matrix_world @ v.co for v in e.data.vertices])
    return (p.min(0) + p.max(0)) / 2, (p.max(0) - p.min(0)) / 2


def outside(h, pts):
    d = (np.array(pts) - h[0]) / h[1]
    r = np.linalg.norm(d, axis=1)
    return float(((r - 1) * h[1].min()).min())


def sheet():
    """Centre, two half-length edges and the outward normal of the paper."""
    e = s.objects[SHEET].evaluated_get(bpy.context.evaluated_depsgraph_get())
    p = np.array([e.matrix_world @ v.co + OFF for v in e.data.vertices])
    c = (p.min(0) + p.max(0)) / 2
    ax = np.linalg.svd(p - p.mean(0), full_matrices=False)[2]
    n = ax[2] * np.sign(ax[2] @ np.array((0, -1, 1.)))
    q = (p - p.mean(0)) @ ax[:2].T
    return p.mean(0), ax[:2], np.abs(q).max(0), n


def front(sh, pts):
    """Least height in front of the sheet, over points within its outline (grown a little)."""
    c, ax, half, n = sh
    d = np.array(pts) - c
    inside = (np.abs(d @ ax.T) < half + .08).all(1)
    return float((d[inside] @ n).min()) if inside.any() else .5


frames, data = list(range(1, LAST + 1, STEP)), []
for f in frames:
    s.frame_set(f)
    arm = {n + '.R': P[n + '.R'].matrix.copy() for n in ('Shoulder', 'Elbow', 'Hand')}
    arm['Torso'] = P['Torso'].matrix.copy()
    data.append((brush.matrix_world.translation + OFF, arm, [tree(n) for n in BODY], tree(ROLL), sheet(), head()))
START = Vector((-.45, .30, .84)).normalized()


def look(i, x):
    ax, height = Vector(x[:3]), x[3]
    tip, arm, body, roll, sh, hd = data[i]
    hand, k = grip_arm(arm, rest, Matrix.Translation(tip) @ ax.to_track_quat('Z', 'Y').to_matrix().to_4x4(), height)
    pts = [hand @ p for p in GLOVE]
    stick = [tip + ax * z for z in np.arange(.4, 1.95, .14)]
    face = min(min(room(t, p) for t in body for p in pts), min(room(t, p) - .07 for t in body for p in stick[6:]))
    face = min(face, outside(hd, pts), outside(hd, stick[6:]) - .07)
    paper = min(min(room(roll, p) for p in pts), min(room(roll, p) - .07 for p in stick))
    hold = float((np.array(tip + ax * height) - sh[0]) @ sh[3])         # the grip itself stays on his side of the paper's face
    paper = min(paper, front(sh, pts) - .02, front(sh, stick) - .07, hold - .10)
    wrist = degrees((hand.to_quaternion() @ Vector((0, 1, 0))).angle(k['w'] - k['e']))
    return face, paper, k['short'], wrist, degrees((k['e'] - k['a']).angle(k['w'] - k['e']))


def cost(i, x, near):
    face, paper, short, wrist, bend = look(i, x)
    ax = Vector(x[:3])
    return (max(0, .02 - face) * 30) ** 2 + (max(0, .08 - paper) * 30) ** 2 + (short * 130) ** 2 + max(0, wrist - 36) ** 2 / 25 + max(0, 14 - bend) / 6 + max(0, bend - 95) ** 2 / 100 \
        + sum(w * (degrees(ax.angle(Vector(n[:3]))) ** 2 + ((x[3] - n[3]) * 150) ** 2) for n, w in near)


# The grip follows the place on the page: axis and height are a smooth curved sheet over the tip's position, so quick jumps between lines never lag.
def place(f_tip, sh):
    d = np.array(f_tip) - sh[0]
    u, w, up = d @ sh[1][0] / sh[2][0], d @ sh[1][1] / sh[2][1], d @ sh[3]
    return np.array((1., u, w, u * u, u * w, w * w, up * 4))


for i in range(1, len(data)):               # keep the page axes pointing the same way on every frame
    for j in range(2):
        if data[i][4][1][j] @ data[0][4][1][j] < 0:
            data[i][4][1][j] *= -1
X = np.array([place(r[0], r[4]) for r in data])
R = np.random.default_rng(int(sys.argv[-1]) if OFF.length else int(height * 1000))
N = len(frames)


def unit(x):
    return [*Vector(x[:3]).normalized(), min(1.65, max(1.1, x[3]))]


def total(C):
    return sum(min(60., cost(i, unit(x), [([*START, height], 1 / 3000)])) for i, x in enumerate((X @ C.T).tolist())) / N


C = np.zeros((4, 7))
C[:, 0] = (*START, height)
SIZE = np.array((.12, .1, .1, .06, .06, .06, .06)) * np.array((1, 1, 1, .8))[:, None]
c, w, t0 = total(C), 1., time.time()
tries = 0
while time.time() - t0 < SECONDS:
    mask = R.random(C.shape) < .3
    n = C + R.normal(size=C.shape) * SIZE * w * mask
    e = total(n)
    tries += 1
    if e < c:
        C, c, w = n, e, min(1.5, w * 1.15)
    else:
        w = max(.04, w * .985)
rows = np.array([look(i, unit(x)) for i, x in enumerate((X @ C.T).tolist())])
print('PATH cost', round(c, 2), 'tries', tries, 'height', height, 'worst: face', rows[:, 0].min().round(3), 'roller', rows[:, 1].min().round(3), 'short', rows[:, 2].max().round(3), 'wrist', rows[:, 3].max().round(), 'bend', rows[:, 4].min().round(), rows[:, 4].max().round())
print('PATH face hits', [(frames[i], round(r[0], 2)) for i, r in enumerate(rows.tolist()) if r[0] < 0], 'roller hits', [(frames[i], round(r[1], 2)) for i, r in enumerate(rows.tolist()) if r[1] < 0],
      'short', [(frames[i], round(r[2], 2)) for i, r in enumerate(rows.tolist()) if r[2] > .004])
full, ax0 = {}, data[0][4][1]
for f in range(1, LAST + 1):
    s.frame_set(f)
    sh = sheet()
    for j in range(2):
        if sh[1][j] @ ax0[j] < 0:
            sh[1][j] *= -1
    full[str(f)] = [round(v, 5) for v in unit((C @ place(brush.matrix_world.translation + OFF, sh)).tolist())]
(HERE / 'work/working' / out).write_text(json.dumps(dict(height=height, offset=list(OFF), cost=c, frames=full)))
