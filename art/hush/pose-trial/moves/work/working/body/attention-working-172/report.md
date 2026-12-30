# Whole-body comparison

Frames 173–227 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-172.blend

Candidate ..\..\reach-attention-working-172.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 173–177 | 174 | 0.30238 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 177 | 177 | -8.5792e-06 | -0.056063 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 173–178 | 177 | 158.19 | 117.62 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 178–179 | 179 | 1.0289 | 562.73 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 178–179 | 179 | -0.034296 | 18.758 | 15 |
| 6 | change | arm.L.elbow_z | 173–177 | 174 | 2.0124 | 2.2736 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 176–177 | 177 | 0.012548 | -0.086386 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 173–177 | 174 | 5.3333e-07 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 173–174 | 173 | 0.21885 | 0.25432 | 0.035015 |
| 10 | change | arm.L.wrist_z | 173–179 | 174 | 1.7752 | 2.5492 | 0.05 |
| 11 | reversal | arm.L.wrist_z | 176–180 | 178 | 0.017716 | -0.23561 | 0.05 |
| 12 | unverified | hips.hem.depth | 184–197 | 184 | unknown | unknown | unknown |
| 13 | unverified | hips.hem.min_radius | 184–197 | 184 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.off_center | 184–197 | 184 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.width | 184–197 | 184 | unknown | unknown | unknown |
| 16 | change | rig.Elbow.L.turn_deg | 175–179 | 178 | 3.3362 | 45.369 | 15 |
| 17 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 175–179, 197–198, 208–210 | 178 | 100.09 | 1361.1 | 450 |
| 18 | new risk | rig.Elbow.L.turn_deg | 178 | 178 | 3.3362 | 45.369 | 35 |
| 19 | step | rig.Elbow.L.turn_deg | 180 | 180 | 0.19211 | -17.975 | 15 |
| 20 | change | rig.Hand.L.turn_deg | 175–179 | 177 | 2.5021 | 45.316 | 15 |
| 21 | angular speed (deg/s) | rig.Hand.L.turn_deg | 175–180 | 178 | 100.51 | 1376.7 | 450 |
| 22 | new risk | rig.Hand.L.turn_deg | 177–178 | 178 | 3.3502 | 45.892 | 35 |
| 23 | step | rig.Hand.L.turn_deg | 177, 180 | 177 | 1.0788 | 20.443 | 15 |
| 24 | angular speed (deg/s) | rig.Shin.L.turn_deg | 198 | 198 | 451.68 | 451.68 | 450 |
| 25 | change | rig.Shoulder.L.socket | 173–177 | 174 | 5.3333e-07 | 0.14448 | 0.05 |
| 26 | change | rig.Shoulder.L.turn_deg | 177 | 177 | 2.5059 | 17.917 | 15 |
| 27 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 177, 197–199 | 198 | 684.86 | 684.86 | 450 |
| 28 | change | upper.collar.intersects.tunic | 173–176 | 173 | 0 | 1 | 0.5 |
| 29 | new risk | upper.collar.intersects.tunic | 173–176 | 173 | 0 | 1 | 0.5 |
| 30 | step | upper.collar.intersects.tunic | 177 | 177 | 0 | -1 | 0.5 |
| 31 | shared risk | upper.collar.intersects.tunic | 195–227 | 195 | 1 | 1 | 0.5 |
| 32 | change | upper.eye.L.center_x | 176–178 | 177 | 0.53725 | 0.60473 | 0.04 |
| 33 | change | upper.eye.L.center_y | 176 | 176 | 0.76381 | 0.80936 | 0.04 |
| 34 | change | upper.eye.L.span_y | 177–181 | 179 | 0.50707 | 0.09348 | 0.060848 |
| 35 | step | upper.eye.L.span_y | 177–182 | 178 | -3.232e-07 | -0.13949 | 0.060848 |
| 36 | change | upper.eye.L.span_z | 177 | 177 | 0.20605 | 0.23624 | 0.024726 |
| 37 | change | upper.eye.R.center_x | 176–178 | 177 | -0.6894 | -0.62191 | 0.04 |
| 38 | change | upper.eye.R.center_y | 176 | 176 | 0.7638 | 0.80936 | 0.04 |
| 39 | change | upper.eye.R.span_y | 177–181 | 179 | 0.50707 | 0.093589 | 0.060848 |
| 40 | step | upper.eye.R.span_y | 177–182 | 178 | -3.2285e-07 | -0.13949 | 0.060848 |
| 41 | change | upper.scarf.high.intersects.hood | 173–177 | 173 | 0 | 1 | 0.5 |
| 42 | new risk | upper.scarf.high.intersects.hood | 173–177 | 173 | 0 | 1 | 0.5 |
| 43 | step | upper.scarf.high.intersects.hood | 178 | 178 | 0 | -1 | 0.5 |
| 44 | change | upper.strap.front.intersects.strap.rear | 213 | 213 | 0 | 1 | 0.5 |
| 45 | step | upper.strap.front.intersects.strap.rear | 213 | 213 | 0 | 1 | 0.5 |
| 46 | change | upper.strap.front.max_edge | 174–178 | 176 | 0.033334 | 0.062204 | 0.015 |
| 47 | step | upper.strap.front.max_edge | 174 | 174 | 4.5013e-06 | 0.024002 | 0.015 |
| 48 | change | upper.strap.rear.max_edge | 174–178 | 175 | 0.062115 | 0.032549 | 0.015529 |
| 49 | reversal | upper.strap.rear.max_edge | 179 | 179 | -0.0026423 | 0.01658 | 0.015607 |
