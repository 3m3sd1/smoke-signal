"""Search the scroll and hand placement for Working on the v6 arms. Reads only, saves nothing.

blender -b --factory-startup --disable-autoexec work/working/working.blend -P working_search.py -- PART/PARTS
Prints, for each placement: hits per pair of parts over 12 frames, and whether both grips still touch.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import math
import pickle
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree

HUSH = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HUSH / 'landed/arm-match/work'), str(HUSH / 'mixamo'), str(HUSH / 'working-table')]
from satchel import points
from transfer import CAP, GUARD, M, controls, solve

part, parts = map(int, sys.argv[-1].split('/'))
FRAMES = (1, 45, 66, 102, 114, 130, 146, 150, 157, 165, 205, 250)
AIM = Vector((.024, -.148, .018))
s = bpy.context.scene
rig = s.objects['22 | Body rig']
data = pickle.load(open(HUSH / 'landed/arm-match/work/working.pkl', 'rb'))
rest = {b.name: b.bone.matrix_local.copy() for b in rig.pose.bones}
s.render.use_simplify, s.render.simplify_subdivision = True, 0


def curve(obj, path, n, f):
    c = obj.animation_data.action.fcurves
    return [c.find(path, index=i).evaluate(f) for i in range(n)]


with bpy.data.libraries.load(str(HUSH / 'working-table/Desk-Writing.blend')) as (a, b):
    b.objects = ['Scroll | Paper centre', 'Brush | Ink tip']
old_scroll, old_brush = b.objects
scroll, brush = s.objects['Scroll | Paper centre'], s.objects['Brush | Ink tip']


def base(f):
    arm = {k: M(v) for k, v in data['arms'][f].items()}
    chest = arm['Torso'] @ rest['Torso'].inverted()
    inv = chest.inverted()
    at = [Matrix.Translation(curve(o, 'location', 3, f)) @ Quaternion(curve(o, 'rotation_quaternion', 4, f)).to_matrix().to_4x4() for o in (old_scroll, old_brush)]
    page = inv @ at[0]
    local = at[0].inverted() @ at[1].translation
    palm = inv @ (arm['Hand.R'] @ (rest['Hand.R'].inverted() @ Vector((-1.33, -.072, 1.435))))
    return arm, chest, inv, page, local, palm


B = {f: base(f) for f in range(1, 299)}
l = (rest['Elbow.R'].translation - rest['Shoulder.R'].translation).length
h = (rest['Hand.R'].translation - rest['Elbow.R'].translation).length
FULL = math.sqrt(l * l + h * h + 2 * l * h * math.cos(GUARD)) + CAP - .002
wrist = np.array([list(B[f][2] @ B[f][0]['Hand.R'].translation - rest['Shoulder.R'].translation) for f in B])


def inward(dx, dz):
    for y in np.arange(0, .6, .005):
        if (np.linalg.norm(wrist + (dx, y, dz), axis=1) < FULL).all():
            return y


BRUSH = ['Handle | Lacquer', 'Bound grip', 'Cap | Pine', 'Tip | Wet ink', 'Hair | Tawny', 'Ferrule | Pine']
SHEET = ['Upper | Rolled vellum', 'Lower | Rolled vellum', 'Parchment']
BODY = ['Tunic', 'Scarf \u2022 bias folds', 'Pine hood', 'Face wrap', 'Satchel', 'Foldover flap', 'Crossbody \u2022 front']
H, L = 'Glove', 'Glove.001'
PAIRS = [(b, x) for b in BRUSH for x in (*SHEET, *BODY, L, 'Gauntlet')] + [(p, x) for p in SHEET for x in (*BODY, H, 'Gauntlet', 'Gauntlet.001')] \
    + [(g, x) for g in (H, L) for x in BODY] + [(g, x) for g in ('Gauntlet', 'Gauntlet.001') for x in BODY[1:]] + [(x, 'Walnut writing surface') for x in (*SHEET, H, L)]


def trial(back, up, pitch, dx, dz):
    y = inward(dx, dz)
    if y is None:
        return None
    hits, grips = Counter(), Counter()
    lean = []
    for f in FRAMES:
        s.frame_set(f)
        arm, chest, inv, page, local, palm = B[f]
        q = Quaternion((1, 0, 0), math.radians(pitch - 43)) @ page.to_quaternion()
        new = Matrix.Translation(page.translation + Vector((0, back, up))) @ q.to_matrix().to_4x4()
        moved = chest @ new
        tip = moved @ local
        aim = chest @ (palm + Vector((dx, y, dz)) + AIM)
        scroll.location, scroll.rotation_quaternion = moved.translation, moved.to_quaternion()
        brush.location, brush.rotation_quaternion = tip, (aim - tip).to_track_quat('Z', 'Y')
        lean.append(math.degrees((aim - tip).angle(moved.to_quaternion() @ Vector((0, 0, 1)))))
        turn = chest.to_quaternion()
        shift = {'.R': turn @ Vector((dx, y, dz))}
        grip = Vector((.967, .519, .049))
        shift['.L'] = chest @ (new @ grip) - chest @ (page @ grip)
        for side in ('.L', '.R'):
            a = dict(arm)
            a['Hand' + side] = Matrix.Translation(shift[side]) @ arm['Hand' + side]
            k = solve(a, rest, side)
            hits['short' + side] += k['short'] > .004
            controls(rig, rest, k, side)
        bpy.context.view_layer.update()
        graph = bpy.context.evaluated_depsgraph_get()
        made = {}

        def surface(n):
            if n not in made:
                o = s.objects[n].evaluated_get(graph)
                o.data.calc_loop_triangles()
                ii = np.empty(len(o.data.loop_triangles) * 3, 'i')
                o.data.loop_triangles.foreach_get('vertices', ii)
                made[n] = BVHTree.FromPolygons(points(o, Matrix.Identity(4)).tolist(), ii.reshape(-1, 3).tolist(), all_triangles=True)
            return made[n]

        for a, b in PAIRS:
            if surface(a).overlap(surface(b)):
                hits[f'{a[:9]}/{b[:12]}'] += 1
        grips['scroll'] += bool(surface('Upper | Rolled vellum').overlap(surface(L)))
        grips['brush'] += any(surface(H).overlap(surface(n)) for n in BRUSH[:2] + BRUSH[-1:])
    hits = {k: v for k, v in hits.items() if v}
    return sum(hits.values()), round(float(y), 3), round(max(lean)), dict(grips), hits


if __name__ == '__main__':
    # the script takes the scroll and brush over from their keys
    for o in (scroll, brush, rig):
        if o is not rig:
            o.animation_data_clear()
    # first pass: list(product((.06, .11, .16, .2), (0., -.06), (43, 37, 31), (0., -.08), (0., -.1)))
    grid = list(product((.045, .065), (0., .04), (43, 40, 37), (-.08,), (-.1, -.15)))
    for job in grid[part::parts]:
        print('TRY', job, trial(*job), flush=True)
