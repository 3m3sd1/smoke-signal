# Whole-body comparison

Frames 173–227 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-172.blend

Candidate ..\..\reach-quiet-working-172.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 173–177 | 174 | 0.47696 | 0.30238 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 173–178 | 177 | 117.62 | 158.19 | 15 |
| 3 | change | arm.L.elbow_z | 173–177 | 174 | 2.2736 | 2.0124 | 0.05 |
| 4 | reversal | arm.L.elbow_z | 176–177 | 177 | -0.086386 | 0.012548 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 173–177 | 174 | 0.14448 | 5.3333e-07 | 0.055 |
| 6 | change | arm.L.wrist_z | 173–179 | 174 | 2.5492 | 1.7752 | 0.05 |
| 7 | reversal | arm.L.wrist_z | 176–180 | 178 | -0.23561 | 0.017716 | 0.05 |
| 8 | unverified | hips.hem.depth | 184–197 | 184 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.min_radius | 184–197 | 184 | unknown | unknown | unknown |
| 10 | unverified | hips.hem.off_center | 184–197 | 184 | unknown | unknown | unknown |
| 11 | unverified | hips.hem.width | 184–197 | 184 | unknown | unknown | unknown |
| 12 | change | rig.Elbow.L.turn_deg | 175–179 | 178 | 45.369 | 3.3362 | 15 |
| 13 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 197–198, 208–210 | 209 | 668.73 | 668.73 | 450 |
| 14 | change | rig.Hand.L.turn_deg | 175–179 | 177 | 45.316 | 2.5021 | 15 |
| 15 | angular speed (deg/s) | rig.Shin.L.turn_deg | 198 | 198 | 451.68 | 451.68 | 450 |
| 16 | change | rig.Shoulder.L.socket | 173–177 | 174 | 0.14448 | 5.3333e-07 | 0.05 |
| 17 | change | rig.Shoulder.L.turn_deg | 177 | 177 | 17.917 | 2.5059 | 15 |
| 18 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 197–199 | 198 | 684.86 | 684.86 | 450 |
| 19 | change | upper.collar.intersects.tunic | 173–176 | 173 | 1 | 0 | 0.5 |
| 20 | shared risk | upper.collar.intersects.tunic | 195–227 | 195 | 1 | 1 | 0.5 |
| 21 | change | upper.eye.L.center_x | 176–178 | 177 | 0.60473 | 0.53725 | 0.04 |
| 22 | change | upper.eye.L.center_y | 176 | 176 | 0.80936 | 0.76381 | 0.04 |
| 23 | change | upper.eye.L.span_y | 177–181 | 179 | 0.09348 | 0.50707 | 0.02 |
| 24 | change | upper.eye.L.span_z | 177 | 177 | 0.23624 | 0.20605 | 0.028349 |
| 25 | change | upper.eye.R.center_x | 176–178 | 177 | -0.62191 | -0.6894 | 0.04 |
| 26 | change | upper.eye.R.center_y | 176 | 176 | 0.80936 | 0.7638 | 0.04 |
| 27 | change | upper.eye.R.span_y | 177–181 | 179 | 0.093589 | 0.50707 | 0.02 |
| 28 | change | upper.eye.R.span_z | 176–177 | 176 | 0.236 | 0.26594 | 0.02832 |
| 29 | change | upper.scarf.high.intersects.hood | 173–177 | 173 | 1 | 0 | 0.5 |
| 30 | change | upper.strap.front.intersects.strap.rear | 213 | 213 | 1 | 0 | 0.5 |
| 31 | step | upper.strap.front.intersects.strap.rear | 214 | 214 | 0 | 1 | 0.5 |
| 32 | change | upper.strap.front.max_edge | 174–178 | 176 | 0.062204 | 0.033334 | 0.015551 |
| 33 | change | upper.strap.rear.max_edge | 174–178 | 175 | 0.032549 | 0.062115 | 0.015 |
| 34 | step | upper.strap.rear.max_edge | 174, 197 | 174 | 1.0712e-05 | 0.020612 | 0.015 |
| 35 | reversal | upper.strap.rear.max_edge | 179 | 179 | 0.01658 | -0.0026423 | 0.015 |
