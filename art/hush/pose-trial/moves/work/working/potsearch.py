"""Which lean reaches the brush in the pot with the new grip and a relaxed wrist? blender -b quiet-working-060.blend -P potsearch.py -- SEED"""
import sys
from math import degrees, radians
from random import Random
import bpy, numpy as np
from mathutils import Matrix, Quaternion, Vector
sys.path[:0] = ['.', '../../landed/arm-match/work', '../../working-table']
from table import NIB, WELL_AXIS
from working_grip import grip_arm
s = bpy.context.scene; rig = s.objects['22 | Body rig']; P = rig.pose.bones; rest = {b.name: b.bone.matrix_local.copy() for b in P}
s.frame_set(71)
arm0 = {n + '.R': P[n + '.R'].matrix.copy() for n in ('Shoulder', 'Elbow', 'Hand')}; arm0['Torso'] = P['Torso'].matrix.copy()
def posed(x):
    q = Quaternion((0, 0, 1), radians(x[3])) @ Quaternion((1, 0, 0), radians(x[4])) @ Quaternion((0, 1, 0), radians(-x[5]))
    hip = Vector((0, 0, 1.42)); return Matrix.Translation(hip + Vector(x[:3])) @ q.to_matrix().to_4x4() @ Matrix.Translation(-hip)
up = WELL_AXIS.to_track_quat('Z', 'Y').to_matrix().to_4x4()
OLD = np.array((-.22, -.13, -.20, 19., 18., 14.)); SIZE = np.array((.05, .05, .06, 7., 6., 6.))
def look(x, h, rise):
    m = posed(x); arm = {k: m @ v for k, v in arm0.items()}
    H, k = grip_arm(arm, rest, Matrix.Translation(NIB + WELL_AXIS * rise) @ up, h)
    y = H.to_quaternion() @ Vector((0, 1, 0)); f = k['w'] - k['e']
    return degrees(y.angle(f)), k['short'], degrees((k['e'] - k['a']).angle(f)), k
def cost(v):
    x, h = v[:6], v[6]; c = .25 * float((((x - OLD) / SIZE) ** 2).sum()) + ((h - 1.2) / .15) ** 2 * .5
    for rise, w in ((0, 1), (.36, .5)):
        a, sh, b, _ = look(x, h, rise); c += w * ((sh * 80) ** 2 + max(0, a - 38) ** 2 / 20 + max(0, 14 - b) / 4)
    return c
if __name__ == '__main__':
    print('NIB', [round(v, 2) for v in NIB], 'axis', [round(v, 2) for v in WELL_AXIS], 'S', [round(v, 2) for v in (posed(OLD) @ arm0['Shoulder.R']).translation])
    for h in (.9, 1., 1.1, 1.2, 1.28):
        print('OLD lean h', h, *(f'rise {z}: wrist {a:.0f} short {b:.3f} bend {c:.0f}' for z in (0, .15, .36) for a, b, c, _ in [look(OLD, h, z)]))
    R = Random(int(sys.argv[-1])); best = np.array([*OLD, 1.15]); c = cost(best); w = 1.
    for _ in range(1500):
        n = best + np.array([R.gauss(0, 1) for _ in range(7)]) * np.array([*SIZE, .08]) * w * .6
        n[6] = min(1.3, max(.8, n[6])); d = cost(n)
        if d < c: best, c = n, d
        else: w = max(.05, w * .996)
    print('BEST', round(c, 2), best.round(3).tolist(), *(f'rise {z}: wrist {a:.0f} short {b:.3f} bend {d:.0f}' for z in (0, .15, .36) for a, b, d, _ in [look(best[:6], best[6], z)]))
