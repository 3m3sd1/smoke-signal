# Whole-body comparison

Frames 160–214 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-159.blend

Candidate ..\..\reach-working-attention-159.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 171–172, 194–214 | 202 | 0.3024 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 170–172, 201–203 | 171 | 0.092749 | 0.017937 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 173 | 173 | -0.0028998 | 0.061843 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 169–173, 200–214 | 170 | 123.83 | 148.38 | 15 |
| 5 | reversal | arm.L.elbow_angle_deg | 174 | 174 | 3.6631 | -11.494 | 15 |
| 6 | change | arm.L.elbow_z | 170–172, 174–175, 193–214 | 202 | 2.141 | 2.4391 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 170–171, 173–174 | 173 | -0.042265 | 0.1056 | 0.05 |
| 8 | step | arm.L.elbow_z | 176 | 176 | -0.025102 | -0.060757 | 0.050102 |
| 9 | change | arm.L.glove_length | 171–172 | 171 | 0.85015 | 0.7616 | 0.085015 |
| 10 | change | arm.L.shoulder_offset | 195–214 | 205 | 2.9808e-07 | 0.14448 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 199–214 | 210 | 0.21822 | 0.25432 | 0.034916 |
| 12 | change | arm.L.sleeve_80_area | 171–172 | 171 | 0.17616 | 0.20622 | 0.028186 |
| 13 | step | arm.L.sleeve_80_area | 173 | 173 | -2.5981e-05 | -0.029339 | 0.028172 |
| 14 | change | arm.L.sleeve_80_fallback | 171–172 | 171 | 1 | 0 | 0.5 |
| 15 | step | arm.L.sleeve_80_fallback | 173 | 173 | 0 | 1 | 0.5 |
| 16 | reversal | arm.L.wrist_angle_deg | 170 | 170 | 17.221 | -4.0288 | 18 |
| 17 | change | arm.L.wrist_angle_deg | 171–172 | 172 | 32.035 | 8.7386 | 18 |
| 18 | step | arm.L.wrist_angle_deg | 173 | 173 | -0.30925 | 23.746 | 18 |
| 19 | change | arm.L.wrist_z | 168–171, 174–175, 192–214 | 202 | 1.9502 | 2.7522 | 0.05 |
| 20 | step | arm.L.wrist_z | 172–173, 176, 192–198 | 196 | 0.0037954 | 0.11601 | 0.05 |
| 21 | reversal | arm.L.wrist_z | 199–200 | 199 | -0.0083212 | 0.048076 | 0.05 |
| 22 | angular speed (deg/s) | arm.R.elbow_angle_deg | 196 | 196 | 181.1 | 470.86 | 450 |
| 23 | step | arm.R.elbow_angle_deg | 196 | 196 | 6.0367 | 15.695 | 15 |
| 24 | change | arm.R.elbow_z | 172–173, 195–198 | 196 | 1.7065 | 1.8126 | 0.05 |
| 25 | reversal | arm.R.elbow_z | 195 | 195 | -0.0097066 | 0.070893 | 0.05 |
| 26 | step | arm.R.elbow_z | 196 | 196 | 0.070844 | 0.11308 | 0.095844 |
| 27 | change | arm.R.sleeve_80_area | 196 | 196 | 0.17614 | 0.21275 | 0.028182 |
| 28 | step | arm.R.sleeve_80_area | 196 | 196 | 4.7017e-05 | 0.036649 | 0.028182 |
| 29 | reversal | arm.R.sleeve_80_area | 197 | 197 | 0.024078 | -0.015734 | 0.032034 |
| 30 | change | arm.R.sleeve_80_aspect | 196 | 196 | 1.0048 | 1.1963 | 0.18086 |
| 31 | step | arm.R.sleeve_80_aspect | 196 | 196 | -0.00015168 | 0.19132 | 0.18088 |
| 32 | reversal | arm.R.sleeve_80_aspect | 197 | 197 | 0.068546 | -0.15038 | 0.19319 |
| 33 | change | arm.R.sleeve_80_fallback | 193, 196 | 193 | 0 | 1 | 0.5 |
| 34 | step | arm.R.sleeve_80_fallback | 193, 196 | 193 | 0 | 1 | 0.5 |
| 35 | change | arm.R.wrist_z | 163–175, 187, 200–201 | 164 | 2.3331 | 2.4975 | 0.05 |
| 36 | reversal | arm.R.wrist_z | 163, 189 | 163 | -0.055784 | 0.049769 | 0.05 |
| 37 | step | arm.R.wrist_z | 187 | 187 | -0.041135 | -0.074722 | 0.066135 |
| 38 | change | boot.L.sole.ground_z | 195–197 | 196 | 0.079778 | 0.043593 | 0.015 |
| 39 | step | boot.L.sole.ground_z | 195–196 | 195 | -0.0062507 | -0.023872 | 0.015 |
| 40 | change | boot.L.sole.top_z | 195–197 | 196 | 0.15822 | 0.12204 | 0.015 |
| 41 | step | boot.L.sole.top_z | 195–196 | 195 | -0.0062508 | -0.023872 | 0.015 |
| 42 | change | boot.L.sole.world_x | 195–197 | 196 | 0.73809 | 0.7697 | 0.015 |
| 43 | step | boot.L.sole.world_x | 195 | 195 | 0.0076644 | 0.026217 | 0.015164 |
| 44 | unverified | hips.hem.depth | 181–190 | 181 | unknown | unknown | unknown |
| 45 | change | hips.hem.drop.right_front | 168–173 | 171 | 0.35439 | 0.43213 | 0.04 |
| 46 | unverified | hips.hem.min_radius | 181–190 | 181 | unknown | unknown | unknown |
| 47 | unverified | hips.hem.off_center | 181–190 | 181 | unknown | unknown | unknown |
| 48 | unverified | hips.hem.width | 181–190 | 181 | unknown | unknown | unknown |
| 49 | change | leg.L.calf.min_radius | 169–171 | 170 | 0.1866 | 0.22518 | 0.026123 |
| 50 | change | leg.R.calf.min_radius | 196–198 | 198 | 0.17318 | 0.24194 | 0.024245 |
| 51 | step | leg.R.calf.min_radius | 196–197 | 197 | 0.0324 | 0.062824 | 0.0424 |
| 52 | change | leg.R.calf.off_center | 198 | 198 | 0.17357 | 0.11051 | 0.05 |
| 53 | change | leg.R.cuff_overlap | 196–197 | 196 | 0.3699 | 0.31006 | 0.04 |
| 54 | step | leg.R.cuff_overlap | 196 | 196 | -0.021878 | -0.059744 | 0.041878 |
| 55 | change | rig.Elbow.L.turn_deg | 173, 192–193 | 192 | 0.31327 | 28.049 | 15 |
| 56 | new risk | rig.Elbow.L.turn_deg | 173 | 173 | 10.871 | 38.58 | 35 |
| 57 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 173–175, 183, 192–193, 195–198 | 173 | 326.14 | 1157.4 | 450 |
| 58 | step | rig.Elbow.L.turn_deg | 173–174, 192 | 173 | -0.71403 | 30.712 | 15 |
| 59 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 195 | 195 | 337.54 | 474.15 | 450 |
| 60 | angular speed (deg/s) | rig.Hand.L.turn_deg | 174, 192–193, 195–199 | 192 | 6.3512 | 942.53 | 450 |
| 61 | reversal | rig.Hand.L.turn_deg | 174 | 174 | -4.5307 | 16.496 | 15 |
| 62 | change | rig.Hand.L.turn_deg | 192–193, 195 | 192 | 0.21171 | 31.418 | 15 |
| 63 | step | rig.Hand.L.turn_deg | 192 | 192 | -0.21085 | 22.476 | 15 |
| 64 | angular speed (deg/s) | rig.Hand.R.turn_deg | 196 | 196 | 375.53 | 489.83 | 450 |
| 65 | change | rig.Hem.R.socket | 168–173 | 170 | 0.21611 | 0.10372 | 0.05 |
| 66 | change | rig.Pelvis.socket | 195–199 | 197 | 0.3423 | 0.21709 | 0.05 |
| 67 | step | rig.Pelvis.socket | 195–196 | 195 | -0.023812 | -0.078846 | 0.05 |
| 68 | change | rig.Satchel.socket | 171–174, 195–197 | 196 | 0.50973 | 0.37666 | 0.05 |
| 69 | step | rig.Satchel.socket | 195–196 | 195 | -0.019226 | -0.082208 | 0.05 |
| 70 | reversal | rig.Satchel.socket | 199 | 199 | -0.043968 | 0.029082 | 0.05 |
| 71 | angular speed (deg/s) | rig.Shin.L.turn_deg | 183 | 183 | 686.25 | 686.25 | 450 |
| 72 | angular speed (deg/s) | rig.Shin.R.turn_deg | 182–183, 197–198 | 183 | 540.55 | 540.55 | 450 |
| 73 | change | rig.Shoulder.L.socket | 195–214 | 205 | 2.9808e-07 | 0.14448 | 0.05 |
| 74 | change | rig.Shoulder.L.turn_deg | 173 | 173 | 7.3874 | 27.088 | 15 |
| 75 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 173–175, 181–183 | 173 | 221.62 | 812.63 | 450 |
| 76 | step | rig.Shoulder.L.turn_deg | 173 | 173 | 0.97158 | 17.114 | 15 |
| 77 | shared risk | upper.collar.intersects.tunic | 160–184 | 160 | 1 | 1 | 0.5 |
| 78 | change | upper.collar.intersects.tunic | 195–214 | 195 | 0 | 1 | 0.5 |
| 79 | new risk | upper.collar.intersects.tunic | 195–214 | 195 | 0 | 1 | 0.5 |
| 80 | step | upper.collar.intersects.tunic | 195 | 195 | 0 | 1 | 0.5 |
| 81 | change | upper.eye.L.center_x | 162–168, 180, 192–193, 211–214 | 164 | 0.67302 | 0.61332 | 0.04 |
| 82 | step | upper.eye.L.center_x | 181 | 181 | -0.011529 | -0.048545 | 0.04 |
| 83 | change | upper.eye.L.center_y | 162–168, 194–205 | 166 | 0.75066 | 0.82498 | 0.04 |
| 84 | change | upper.eye.L.span_y | 167–171, 189–193, 196–197 | 191 | 0.50707 | 0.093603 | 0.060848 |
| 85 | step | upper.eye.L.span_y | 167–172, 189–194 | 193 | -2.1295e-07 | 0.1608 | 0.060848 |
| 86 | step | upper.eye.R.center_x | 161–162 | 162 | -0.0025088 | -0.04737 | 0.04 |
| 87 | change | upper.eye.R.center_x | 162–170, 192–193, 195–199 | 197 | -0.50996 | -0.61332 | 0.04 |
| 88 | reversal | upper.eye.R.center_x | 195 | 195 | 0.062097 | -0.0042834 | 0.04 |
| 89 | change | upper.eye.R.center_y | 162–168, 194–205 | 166 | 0.75008 | 0.82498 | 0.04 |
| 90 | change | upper.eye.R.span_y | 167–171, 189–193 | 169 | 0.51233 | 0.093377 | 0.06148 |
| 91 | step | upper.eye.R.span_y | 167–172, 189–194 | 193 | 0.0002239 | 0.16106 | 0.060875 |
| 92 | change | upper.grip.intersects.hood | 193–197 | 193 | 0 | 1 | 0.5 |
| 93 | new risk | upper.grip.intersects.hood | 193–197 | 193 | 0 | 1 | 0.5 |
| 94 | step | upper.grip.intersects.hood | 193, 198 | 193 | 0 | 1 | 0.5 |
| 95 | change | upper.guard.intersects.hood | 193–197 | 193 | 0 | 1 | 0.5 |
| 96 | new risk | upper.guard.intersects.hood | 193–197 | 193 | 0 | 1 | 0.5 |
| 97 | step | upper.guard.intersects.hood | 193, 198 | 193 | 0 | 1 | 0.5 |
| 98 | change | upper.satchel.intersects.tunic | 196 | 196 | 1 | 0 | 0.5 |
| 99 | step | upper.satchel.intersects.tunic | 196 | 196 | 0 | -1 | 0.5 |
| 100 | change | upper.scarf.high.intersects.hood | 163–169 | 163 | 0 | 1 | 0.5 |
| 101 | new risk | upper.scarf.high.intersects.hood | 163–169 | 163 | 0 | 1 | 0.5 |
| 102 | step | upper.scarf.high.intersects.hood | 163, 170 | 163 | 0 | 1 | 0.5 |
| 103 | change | upper.strap.front.center_x | 172–173, 175, 183–184, 188, 190, 193–196, 198–201 | 195 | 0.020171 | 0.11173 | 0.04 |
| 104 | reversal | upper.strap.front.center_x | 174 | 174 | 0.026277 | -0.017591 | 0.04 |
| 105 | step | upper.strap.front.center_x | 183, 195 | 195 | 0.01846 | 0.069842 | 0.04 |
| 106 | change | upper.strap.front.center_y | 201 | 201 | 0.48813 | 0.52962 | 0.04 |
| 107 | change | upper.strap.front.intersects.strap.rear | 169, 179, 181 | 169 | 0 | 1 | 0.5 |
| 108 | step | upper.strap.front.intersects.strap.rear | 170, 180, 182 | 170 | 0 | -1 | 0.5 |
| 109 | change | upper.strap.front.max_edge | 171, 173–174, 179, 195, 197–198, 200–201, 203–204, 207–209 | 179 | 0.059044 | 0.14354 | 0.015 |
| 110 | reversal | upper.strap.front.max_edge | 173, 179–180, 184, 197, 210 | 179 | -0.0096579 | 0.076014 | 0.017175 |
| 111 | step | upper.strap.front.max_edge | 174–175 | 175 | -0.0074248 | -0.05963 | 0.020072 |
| 112 | change | upper.strap.front.span_y | 197 | 197 | 0.99456 | 1.1264 | 0.11935 |
| 113 | change | upper.strap.front.span_z | 197 | 197 | 0.6907 | 0.77696 | 0.082884 |
| 114 | change | upper.strap.rear.center_x | 195–197 | 196 | -0.39861 | -0.28593 | 0.04 |
| 115 | reversal | upper.strap.rear.center_x | 195 | 195 | -0.022853 | 0.041394 | 0.04 |
| 116 | step | upper.strap.rear.center_x | 196 | 196 | 0.047682 | 0.12013 | 0.067682 |
| 117 | change | upper.strap.rear.center_z | 196–197 | 196 | -0.024222 | -0.12198 | 0.04 |
| 118 | step | upper.strap.rear.center_z | 196 | 196 | -0.011847 | -0.085173 | 0.04 |
| 119 | reversal | upper.strap.rear.center_z | 198 | 198 | -0.045424 | 0.0097008 | 0.04 |
| 120 | reversal | upper.strap.rear.max_edge | 176 | 176 | -0.0060933 | 0.010431 | 0.015 |
| 121 | change | upper.strap.rear.max_edge | 201 | 201 | 0.058655 | 0.077887 | 0.015 |
| 122 | change | upper.tip.intersects.hood | 193–197 | 193 | 0 | 1 | 0.5 |
| 123 | new risk | upper.tip.intersects.hood | 193–197 | 193 | 0 | 1 | 0.5 |
| 124 | step | upper.tip.intersects.hood | 193, 198 | 193 | 0 | 1 | 0.5 |
