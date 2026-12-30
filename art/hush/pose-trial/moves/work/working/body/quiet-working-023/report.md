# Whole-body comparison

Frames 24–78 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-023.blend

Candidate ..\..\reach-quiet-working-023.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 24–28 | 25 | 0.47696 | 0.30217 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 24–29 | 28 | 117.59 | 158.86 | 15 |
| 3 | change | arm.L.elbow_z | 24–28 | 25 | 2.2996 | 2.0327 | 0.05 |
| 4 | reversal | arm.L.elbow_z | 28 | 28 | -0.094153 | 0.0076141 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 24–28 | 25 | 0.14448 | 2.6666e-07 | 0.055 |
| 6 | change | arm.L.wrist_z | 24–30 | 25 | 2.5794 | 1.7989 | 0.05 |
| 7 | reversal | arm.L.wrist_z | 28–31 | 29 | -0.24098 | 0.01358 | 0.05 |
| 8 | unverified | hips.hem.depth | 37–48 | 37 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.min_radius | 37–48 | 37 | unknown | unknown | unknown |
| 10 | unverified | hips.hem.off_center | 37–48 | 37 | unknown | unknown | unknown |
| 11 | unverified | hips.hem.width | 37–48 | 37 | unknown | unknown | unknown |
| 12 | change | rig.Elbow.L.turn_deg | 26–30 | 29 | 45.676 | 3.0904 | 15 |
| 13 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 48–49, 59–60 | 60 | 715.59 | 715.59 | 450 |
| 14 | change | rig.Hand.L.turn_deg | 26–30 | 28 | 45.482 | 2.2873 | 15 |
| 15 | angular speed (deg/s) | rig.Shin.L.turn_deg | 49 | 49 | 512.52 | 512.52 | 450 |
| 16 | change | rig.Shoulder.L.socket | 24–28 | 25 | 0.14448 | 2.6666e-07 | 0.05 |
| 17 | change | rig.Shoulder.L.turn_deg | 28 | 28 | 18.22 | 2.2197 | 15 |
| 18 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 48–50 | 49 | 684.68 | 684.68 | 450 |
| 19 | change | upper.collar.intersects.tunic | 24–27 | 24 | 1 | 0 | 0.5 |
| 20 | shared risk | upper.collar.intersects.tunic | 47–78 | 47 | 1 | 1 | 0.5 |
| 21 | change | upper.eye.L.center_x | 27–29 | 28 | 0.60473 | 0.53725 | 0.04 |
| 22 | change | upper.eye.L.center_y | 27 | 27 | 0.80936 | 0.76381 | 0.04 |
| 23 | change | upper.eye.L.span_y | 28–32 | 30 | 0.09348 | 0.50707 | 0.02 |
| 24 | change | upper.eye.L.span_z | 28 | 28 | 0.23624 | 0.20605 | 0.028349 |
| 25 | change | upper.eye.R.center_x | 24, 27–29 | 28 | -0.62191 | -0.6894 | 0.04 |
| 26 | step | upper.eye.R.center_x | 26 | 26 | 1.7019e-08 | -0.051568 | 0.04 |
| 27 | change | upper.eye.R.center_y | 27 | 27 | 0.80936 | 0.7638 | 0.04 |
| 28 | change | upper.eye.R.span_y | 28–32 | 30 | 0.093589 | 0.50707 | 0.02 |
| 29 | change | upper.eye.R.span_z | 27–28 | 27 | 0.236 | 0.26594 | 0.02832 |
| 30 | change | upper.scarf.high.intersects.hood | 24–28 | 24 | 1 | 0 | 0.5 |
| 31 | change | upper.strap.front.max_edge | 25–28 | 27 | 0.060924 | 0.033242 | 0.015231 |
| 32 | change | upper.strap.rear.max_edge | 25, 27 | 25 | 0.041631 | 0.059443 | 0.015 |
| 33 | step | upper.strap.rear.max_edge | 25 | 25 | 0.008785 | 0.026597 | 0.016285 |
