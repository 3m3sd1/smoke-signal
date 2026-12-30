"""How far must he lean from the hips for the v6 arms to reach the tools on the desk? Joint sums only.

blender -b --factory-startup --disable-autoexec work/working/quiet-working-060-legacy.blend -P working_lean.py
"""
from pathlib import Path
import math
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

HUSH = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HUSH / 'landed/arm-match/work'))
from transfer import CAP, GUARD

s = bpy.context.scene
rig = s.objects['22 | Body rig']
rest = {b.name: b.bone.matrix_local.copy() for b in rig.pose.bones}
print('BONES', {n: [round(x, 2) for x in rest[n].translation] for n in ('Root', 'Pelvis', 'Torso', 'Neck', 'Head', 'Shoulder.R')},
      'parents', {n: getattr(rig.pose.bones[n].parent, 'name', None) for n in ('Torso', 'Neck', 'Head', 'Pelvis')})
l = (rest['Elbow.R'].translation - rest['Shoulder.R'].translation).length
h = (rest['Hand.R'].translation - rest['Elbow.R'].translation).length
FULL = math.sqrt(l * l + h * h + 2 * l * h * math.cos(GUARD)) + CAP - .004
worst = {}
for f in range(s.frame_start, s.frame_end + 1):
    s.frame_set(f)
    m = {n: rig.pose.bones[n].matrix.copy() for n in ('Torso', 'Hand.L', 'Hand.R')}
    hip = m['Torso'].translation
    chest = m['Torso'] @ rest['Torso'].inverted()
    row = []
    for side in ('.L', '.R'):
        piv = chest @ rest['Shoulder' + side].translation
        w = m['Hand' + side].translation
        lean = next((a for a in np.arange(0, 60, .5) if (w - hip - Quaternion((1, 0, 0), math.radians(a)) @ (piv - hip)).length <= FULL), None)
        row.append((round((w - piv).length - FULL, 2), lean, tuple(round(x, 2) for x in w)))
    if f % 3 == 1:
        print('LEAN', f, row)
