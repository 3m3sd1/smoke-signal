# Whole-body comparison

Frames 160–214 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-159.blend

Candidate ..\..\reach-working-quiet-159.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 171–172, 194–214 | 202 | 0.47799 | 0.3024 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 170–172, 201–203 | 171 | 0.017937 | 0.092749 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 169–173, 200–214 | 170 | 148.38 | 123.83 | 15 |
| 4 | reversal | arm.L.elbow_angle_deg | 174 | 174 | -11.494 | 3.6631 | 15 |
| 5 | change | arm.L.elbow_z | 170–172, 174–175, 193–214 | 202 | 2.4391 | 2.141 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 170–171, 173–174 | 173 | 0.1056 | -0.042265 | 0.05 |
| 7 | change | arm.L.glove_length | 171–172 | 171 | 0.7616 | 0.85015 | 0.07616 |
| 8 | change | arm.L.shoulder_offset | 195–214 | 205 | 0.14448 | 2.9808e-07 | 0.055 |
| 9 | step | arm.L.sleeve_80_area | 171 | 171 | -0.003238 | -0.043521 | 0.033514 |
| 10 | change | arm.L.sleeve_80_fallback | 171–172 | 171 | 0 | 1 | 0.5 |
| 11 | step | arm.L.sleeve_80_fallback | 171 | 171 | 0 | 1 | 0.5 |
| 12 | reversal | arm.L.wrist_angle_deg | 170 | 170 | -4.0288 | 17.221 | 18 |
| 13 | change | arm.L.wrist_angle_deg | 171–172 | 172 | 8.7386 | 32.035 | 18 |
| 14 | change | arm.L.wrist_z | 168–171, 174–175, 192–214 | 202 | 2.7522 | 1.9502 | 0.05 |
| 15 | step | arm.L.wrist_z | 174 | 174 | -0.004825 | -0.057848 | 0.05 |
| 16 | reversal | arm.L.wrist_z | 199–200 | 199 | 0.048076 | -0.0083212 | 0.05 |
| 17 | angular speed (deg/s) | arm.R.elbow_angle_deg | 197 | 197 | 365.28 | 485.25 | 450 |
| 18 | change | arm.R.elbow_z | 172–173, 195–198 | 196 | 1.8126 | 1.7065 | 0.05 |
| 19 | reversal | arm.R.elbow_z | 195 | 195 | 0.070893 | -0.0097066 | 0.05 |
| 20 | step | arm.R.elbow_z | 198–199 | 199 | 0.040339 | 0.076161 | 0.065339 |
| 21 | change | arm.R.sleeve_80_area | 196 | 196 | 0.21275 | 0.17614 | 0.03404 |
| 22 | reversal | arm.R.sleeve_80_area | 197 | 197 | -0.015734 | 0.024078 | 0.03404 |
| 23 | reversal | arm.R.sleeve_80_aspect | 197 | 197 | -0.15038 | 0.068546 | 0.21533 |
| 24 | change | arm.R.sleeve_80_fallback | 193, 196 | 193 | 1 | 0 | 0.5 |
| 25 | step | arm.R.sleeve_80_fallback | 194, 197 | 194 | 0 | 1 | 0.5 |
| 26 | change | arm.R.wrist_z | 163–175, 187, 200–201 | 164 | 2.4975 | 2.3331 | 0.05 |
| 27 | reversal | arm.R.wrist_z | 163, 189 | 163 | 0.049769 | -0.055784 | 0.05 |
| 28 | step | arm.R.wrist_z | 198 | 198 | 0.026285 | 0.063679 | 0.051285 |
| 29 | change | boot.L.sole.ground_z | 195–197 | 196 | 0.043593 | 0.079778 | 0.015 |
| 30 | step | boot.L.sole.ground_z | 198 | 198 | -0.0087597 | -0.034545 | 0.01626 |
| 31 | change | boot.L.sole.top_z | 195–197 | 196 | 0.12204 | 0.15822 | 0.015 |
| 32 | step | boot.L.sole.top_z | 198 | 198 | -0.0087598 | -0.034545 | 0.01626 |
| 33 | change | boot.L.sole.world_x | 195–197 | 196 | 0.7697 | 0.73809 | 0.015 |
| 34 | step | boot.L.sole.world_x | 197–198 | 198 | 0.0039141 | 0.021473 | 0.015 |
| 35 | unverified | hips.hem.depth | 181–190 | 181 | unknown | unknown | unknown |
| 36 | change | hips.hem.drop.right_front | 168–173 | 171 | 0.43213 | 0.35439 | 0.04 |
| 37 | unverified | hips.hem.min_radius | 181–190 | 181 | unknown | unknown | unknown |
| 38 | unverified | hips.hem.off_center | 181–190 | 181 | unknown | unknown | unknown |
| 39 | unverified | hips.hem.width | 181–190 | 181 | unknown | unknown | unknown |
| 40 | change | leg.L.calf.min_radius | 169–171 | 170 | 0.22518 | 0.1866 | 0.031526 |
| 41 | change | leg.R.calf.min_radius | 196–198 | 197 | 0.17429 | 0.11114 | 0.024401 |
| 42 | step | leg.R.calf.min_radius | 199 | 199 | 0.026738 | 0.067824 | 0.045545 |
| 43 | change | leg.R.calf.off_center | 198 | 198 | 0.11051 | 0.17357 | 0.05 |
| 44 | step | leg.R.calf.off_center | 199 | 199 | -0.025864 | -0.061931 | 0.050864 |
| 45 | change | leg.R.cuff_overlap | 196–197 | 196 | 0.31006 | 0.3699 | 0.04 |
| 46 | step | leg.R.cuff_overlap | 198 | 198 | -2.4995e-07 | -0.05141 | 0.04 |
| 47 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 170–171, 183 | 170 | 188.14 | 495.08 | 450 |
| 48 | change | rig.Elbow.L.turn_deg | 173, 192–193 | 192 | 28.049 | 0.31327 | 15 |
| 49 | reversal | rig.Hand.L.turn_deg | 174 | 174 | 16.496 | -4.5307 | 15 |
| 50 | change | rig.Hand.L.turn_deg | 192–193, 195 | 192 | 31.418 | 0.21171 | 15 |
| 51 | angular speed (deg/s) | rig.Hand.R.turn_deg | 197 | 197 | 391.03 | 462.42 | 450 |
| 52 | change | rig.Hem.R.socket | 168–173 | 170 | 0.10372 | 0.21611 | 0.05 |
| 53 | change | rig.Pelvis.socket | 195–199 | 197 | 0.21709 | 0.3423 | 0.05 |
| 54 | step | rig.Pelvis.socket | 199–200 | 199 | -0.063196 | -0.10592 | 0.088196 |
| 55 | change | rig.Satchel.socket | 171–174, 195–197 | 196 | 0.37666 | 0.50973 | 0.05 |
| 56 | step | rig.Satchel.socket | 198 | 198 | -0.04243 | -0.12345 | 0.06743 |
| 57 | reversal | rig.Satchel.socket | 199 | 199 | 0.029082 | -0.043968 | 0.05 |
| 58 | angular speed (deg/s) | rig.Shin.L.turn_deg | 183 | 183 | 686.25 | 686.25 | 450 |
| 59 | angular speed (deg/s) | rig.Shin.R.turn_deg | 182–183, 198–199 | 183 | 540.55 | 540.55 | 450 |
| 60 | change | rig.Shoulder.L.socket | 195–214 | 205 | 0.14448 | 2.9808e-07 | 0.05 |
| 61 | change | rig.Shoulder.L.turn_deg | 173 | 173 | 27.088 | 7.3874 | 15 |
| 62 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 182–184 | 183 | 699.02 | 656.54 | 450 |
| 63 | shared risk | upper.collar.intersects.tunic | 160–184 | 160 | 1 | 1 | 0.5 |
| 64 | change | upper.collar.intersects.tunic | 195–214 | 195 | 1 | 0 | 0.5 |
| 65 | change | upper.eye.L.center_x | 162–168, 180, 192–193, 211–214 | 164 | 0.61332 | 0.67302 | 0.04 |
| 66 | step | upper.eye.L.center_x | 180 | 180 | -0.028422 | -0.058071 | 0.048422 |
| 67 | change | upper.eye.L.center_y | 162–168, 194–205 | 166 | 0.82498 | 0.75066 | 0.04 |
| 68 | change | upper.eye.L.span_y | 167–171, 189–193, 196–197 | 191 | 0.093603 | 0.50707 | 0.02 |
| 69 | change | upper.eye.R.center_x | 162–170, 192–193, 195–199 | 197 | -0.61332 | -0.50996 | 0.04 |
| 70 | step | upper.eye.R.center_x | 194 | 194 | 0.0077262 | 0.050964 | 0.04 |
| 71 | reversal | upper.eye.R.center_x | 195 | 195 | -0.0042834 | 0.062097 | 0.04 |
| 72 | change | upper.eye.R.center_y | 162–168, 194–205 | 166 | 0.82498 | 0.75008 | 0.04 |
| 73 | change | upper.eye.R.span_y | 167–171, 189–193 | 169 | 0.093377 | 0.51233 | 0.02 |
| 74 | change | upper.grip.intersects.hood | 193–197 | 193 | 1 | 0 | 0.5 |
| 75 | change | upper.guard.intersects.hood | 193–197 | 193 | 1 | 0 | 0.5 |
| 76 | change | upper.satchel.intersects.tunic | 196 | 196 | 0 | 1 | 0.5 |
| 77 | step | upper.satchel.intersects.tunic | 197 | 197 | 0 | -1 | 0.5 |
| 78 | change | upper.scarf.high.intersects.hood | 163–169 | 163 | 1 | 0 | 0.5 |
| 79 | change | upper.strap.front.center_x | 172–173, 175, 183–184, 188, 190, 193–196, 198–201 | 195 | 0.11173 | 0.020171 | 0.04 |
| 80 | reversal | upper.strap.front.center_x | 174 | 174 | -0.017591 | 0.026277 | 0.04 |
| 81 | step | upper.strap.front.center_x | 185, 187, 197 | 197 | 0.00060037 | 0.063831 | 0.04 |
| 82 | step | upper.strap.front.center_y | 185 | 185 | -0.035497 | -0.057453 | 0.055497 |
| 83 | change | upper.strap.front.center_y | 201 | 201 | 0.52962 | 0.48813 | 0.04 |
| 84 | change | upper.strap.front.intersects.strap.rear | 169, 179, 181 | 169 | 1 | 0 | 0.5 |
| 85 | step | upper.strap.front.intersects.strap.rear | 169, 179, 181 | 169 | 0 | -1 | 0.5 |
| 86 | change | upper.strap.front.max_edge | 171–174, 179, 181, 183, 197–198, 207–209 | 179 | 0.14354 | 0.059044 | 0.035886 |
| 87 | reversal | upper.strap.front.max_edge | 171, 173, 179–180, 184, 197, 210 | 180 | -0.021342 | 0.07286 | 0.035886 |
| 88 | step | upper.strap.front.max_edge | 182 | 182 | -0.020123 | -0.034687 | 0.030398 |
| 89 | change | upper.strap.rear.center_x | 195–197 | 196 | -0.28593 | -0.39861 | 0.04 |
| 90 | reversal | upper.strap.rear.center_x | 195 | 195 | 0.041394 | -0.022853 | 0.04 |
| 91 | step | upper.strap.rear.center_x | 197–198 | 197 | 0.049183 | 0.11939 | 0.069183 |
| 92 | change | upper.strap.rear.center_z | 196–197 | 196 | -0.12198 | -0.024222 | 0.04 |
| 93 | step | upper.strap.rear.center_z | 197 | 197 | -0.051192 | -0.10481 | 0.071192 |
| 94 | reversal | upper.strap.rear.center_z | 198 | 198 | 0.0097008 | -0.045424 | 0.04 |
| 95 | reversal | upper.strap.rear.max_edge | 176 | 176 | 0.010431 | -0.0060933 | 0.015 |
| 96 | change | upper.tip.intersects.hood | 193–197 | 193 | 1 | 0 | 0.5 |
