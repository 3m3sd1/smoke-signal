"""A human grip on the brush: the handle runs through the gap between thumb and fingers, thumb side up, never through the hand.

The user, 28 December 2026: "the hand is wrongly oriented / even the brush pierces through / do you know how humans pick a brush".
In the right hand's own space the fingers point along +y and curl to +x, and the thumb sits at -z. So the brush's cap points along -z.
"""
from math import radians
import numpy as np
from mathutils import Matrix, Quaternion, Vector

RADIUS = .066                       # the red grip band, where he holds it
HOLD = Vector((.112, .450, -.03))   # where the handle's middle passes: against the finger pad, thumb on its other side
KEY = 'Brush grip'
OPEN = .062                         # how far the thumb opens
TILT = 18.                          # the handle leans this much towards the wrist, which keeps the wrist straight


def hand_on(brush, height, fingers, tilt=TILT):
    """Right hand matrix gripping brush (tip at its origin, cap along +z) at height. fingers: world direction the fingers should point."""
    q = brush.to_quaternion()
    axis = q @ Vector((0, 0, 1))
    z = -axis
    y = (fingers - fingers.dot(axis) * axis).normalized()
    m = Matrix((y.cross(z), y, z)).transposed()
    if tilt:
        m = Quaternion(m.col[0], radians(tilt)).to_matrix() @ m
    return Matrix.Translation(brush.translation + axis * height - m @ HOLD) @ m.to_4x4()


def in_hand(scene, rig):
    """Glove points in the resting hand's space."""
    g = scene.objects['Glove']
    v = np.empty(len(g.data.vertices) * 3)
    g.data.vertices.foreach_get('co', v)
    m = np.array(rig.data.bones['Hand.R'].matrix_local.inverted() @ rig.matrix_world.inverted() @ g.matrix_world)
    return v.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3], np.linalg.inv(m)


def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def dent(scene, rig, tilt=TILT):
    """Add the shape in which the thumb opens and the soft glove closes round the handle. Points inside the handle move out to its surface, neighbours ease along."""
    g = scene.objects['Glove']
    v, back = in_hand(scene, rig)
    axis = np.array(Quaternion((1, 0, 0), radians(-tilt)) @ Vector((0, 0, 1)))
    x, y, z = v.T
    edge = np.interp(y, (.44, .50, .54), (0, .027, .06))
    thumb = smooth(y, .24, .42) * smooth(x - edge, .062, .078) * (1 - smooth(z, .0, .05))
    curl = thumb * smooth(y, .44, .52)              # the thumb tip bends back over the handle
    tips = smooth(y, .49, .56) * (1 - smooth(x - edge, .062, .078)) * smooth(x, -.12, .04)      # and the fingertips close down to it
    v = v + np.outer(thumb * OPEN - curl * .035 + tips * .03, (1, 0, 0))
    rel = v - np.array(HOLD)
    side = rel - np.outer(rel @ axis, axis)
    r = np.linalg.norm(side, axis=1)
    push = side / np.maximum(r, 1e-6)[:, None] * np.maximum(RADIUS - r, 0)[:, None]     # only what is inside the handle moves out to touch it
    if not g.data.shape_keys:
        g.shape_key_add(name='Basis', from_mix=False)
    k = g.shape_key_add(name=KEY, from_mix=False)
    new = v + push
    k.data.foreach_set('co', (new @ back[:3, :3].T + back[:3, 3]).ravel())
    k.value = 0.
    return int((r < RADIUS).sum()), float((RADIUS - r).max())
