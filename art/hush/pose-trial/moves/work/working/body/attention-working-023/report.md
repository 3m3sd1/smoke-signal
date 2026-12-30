# Whole-body comparison

Frames 24–78 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-023.blend

Candidate ..\..\reach-attention-working-023.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 24–28 | 25 | 0.30217 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 28 | 28 | -8.1832e-06 | -0.05648 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 24–29 | 28 | 158.86 | 117.59 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 29–30 | 30 | 1.7927 | 572.65 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 29–30 | 30 | 0.059757 | 19.088 | 15 |
| 6 | change | arm.L.elbow_z | 24–28 | 25 | 2.0327 | 2.2996 | 0.05 |
| 7 | step | arm.L.elbow_z | 27 | 27 | 0.0037153 | -0.082489 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 28 | 28 | 0.0076141 | -0.094153 | 0.05 |
| 9 | change | arm.L.shoulder_offset | 24–28 | 25 | 2.6666e-07 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 24–25 | 24 | 0.21882 | 0.25432 | 0.035012 |
| 11 | change | arm.L.wrist_z | 24–30 | 25 | 1.7989 | 2.5794 | 0.05 |
| 12 | step | arm.L.wrist_z | 27 | 27 | 0.0046759 | -0.082295 | 0.05 |
| 13 | reversal | arm.L.wrist_z | 28–31 | 29 | 0.01358 | -0.24098 | 0.05 |
| 14 | unverified | hips.hem.depth | 37–48 | 37 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.min_radius | 37–48 | 37 | unknown | unknown | unknown |
| 16 | unverified | hips.hem.off_center | 37–48 | 37 | unknown | unknown | unknown |
| 17 | unverified | hips.hem.width | 37–48 | 37 | unknown | unknown | unknown |
| 18 | change | rig.Elbow.L.turn_deg | 26–30 | 29 | 3.0904 | 45.676 | 15 |
| 19 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 26–30, 48–49, 59–60 | 29 | 92.713 | 1370.3 | 450 |
| 20 | new risk | rig.Elbow.L.turn_deg | 29 | 29 | 3.0904 | 45.676 | 35 |
| 21 | step | rig.Elbow.L.turn_deg | 31 | 31 | 0.19684 | -18.078 | 15 |
| 22 | change | rig.Hand.L.turn_deg | 26–30 | 28 | 2.2873 | 45.482 | 15 |
| 23 | angular speed (deg/s) | rig.Hand.L.turn_deg | 26–31 | 29 | 92.469 | 1381.6 | 450 |
| 24 | new risk | rig.Hand.L.turn_deg | 28–29 | 29 | 3.0823 | 46.055 | 35 |
| 25 | step | rig.Hand.L.turn_deg | 28, 31 | 28 | 0.99569 | 20.42 | 15 |
| 26 | angular speed (deg/s) | rig.Shin.L.turn_deg | 49 | 49 | 512.52 | 512.52 | 450 |
| 27 | change | rig.Shoulder.L.socket | 24–28 | 25 | 2.6666e-07 | 0.14448 | 0.05 |
| 28 | change | rig.Shoulder.L.turn_deg | 28 | 28 | 2.2197 | 18.22 | 15 |
| 29 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 28, 48–50 | 49 | 684.68 | 684.68 | 450 |
| 30 | change | upper.collar.intersects.tunic | 24–27 | 24 | 0 | 1 | 0.5 |
| 31 | new risk | upper.collar.intersects.tunic | 24–27 | 24 | 0 | 1 | 0.5 |
| 32 | step | upper.collar.intersects.tunic | 28 | 28 | 0 | -1 | 0.5 |
| 33 | shared risk | upper.collar.intersects.tunic | 47–78 | 47 | 1 | 1 | 0.5 |
| 34 | change | upper.eye.L.center_x | 27–29 | 28 | 0.53725 | 0.60473 | 0.04 |
| 35 | change | upper.eye.L.center_y | 27 | 27 | 0.76381 | 0.80936 | 0.04 |
| 36 | change | upper.eye.L.span_y | 28–32 | 30 | 0.50707 | 0.09348 | 0.060848 |
| 37 | step | upper.eye.L.span_y | 28–33 | 29 | -4.6521e-07 | -0.13949 | 0.060848 |
| 38 | change | upper.eye.L.span_z | 28 | 28 | 0.20605 | 0.23624 | 0.024726 |
| 39 | change | upper.eye.R.center_x | 24, 27–29 | 28 | -0.6894 | -0.62191 | 0.04 |
| 40 | change | upper.eye.R.center_y | 27 | 27 | 0.7638 | 0.80936 | 0.04 |
| 41 | change | upper.eye.R.span_y | 28–32 | 30 | 0.50707 | 0.093589 | 0.060848 |
| 42 | step | upper.eye.R.span_y | 28–33 | 29 | -4.6363e-07 | -0.13949 | 0.060848 |
| 43 | change | upper.scarf.high.intersects.hood | 24–28 | 24 | 0 | 1 | 0.5 |
| 44 | new risk | upper.scarf.high.intersects.hood | 24–28 | 24 | 0 | 1 | 0.5 |
| 45 | step | upper.scarf.high.intersects.hood | 29 | 29 | 0 | -1 | 0.5 |
| 46 | change | upper.strap.front.max_edge | 25–28 | 27 | 0.033242 | 0.060924 | 0.015 |
| 47 | step | upper.strap.front.max_edge | 25 | 25 | 8.7398e-06 | 0.02503 | 0.015 |
| 48 | change | upper.strap.rear.max_edge | 25, 27 | 25 | 0.059443 | 0.041631 | 0.015 |
