# Whole-body comparison

Frames 61–115 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-060.blend

Candidate ..\..\reach-quiet-working-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 61–65 | 62 | 0.47696 | 0.30215 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 61–66 | 65 | 117.43 | 157.51 | 15 |
| 3 | change | arm.L.elbow_z | 61–66 | 62 | 2.3893 | 2.1079 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 61–65 | 62 | 0.14448 | 2.4587e-07 | 0.055 |
| 5 | change | arm.L.wrist_z | 61–67 | 62 | 2.6863 | 1.8974 | 0.05 |
| 6 | unverified | hips.hem.depth | 72–85 | 72 | unknown | unknown | unknown |
| 7 | unverified | hips.hem.min_radius | 72–85 | 72 | unknown | unknown | unknown |
| 8 | unverified | hips.hem.off_center | 72–85 | 72 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.width | 72–85 | 72 | unknown | unknown | unknown |
| 10 | change | rig.Elbow.L.turn_deg | 63–67 | 66 | 45.8 | 2.8701 | 15 |
| 11 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 85–86, 97–98 | 97 | 576.29 | 576.29 | 450 |
| 12 | change | rig.Hand.L.turn_deg | 63–67 | 65 | 45.889 | 2.1131 | 15 |
| 13 | angular speed (deg/s) | rig.Hand.L.turn_deg | 95 | 95 | 497.53 | 497.53 | 450 |
| 14 | angular speed (deg/s) | rig.Shin.L.turn_deg | 85 | 85 | 458.42 | 458.42 | 450 |
| 15 | change | rig.Shoulder.L.socket | 61–65 | 62 | 0.14448 | 2.4587e-07 | 0.05 |
| 16 | change | rig.Shoulder.L.turn_deg | 65 | 65 | 18.23 | 2.1855 | 15 |
| 17 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 85–87 | 86 | 684.13 | 684.13 | 450 |
| 18 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 84 | 84 | 452.32 | 452.32 | 450 |
| 19 | change | upper.collar.intersects.tunic | 61–64 | 61 | 1 | 0 | 0.5 |
| 20 | shared risk | upper.collar.intersects.tunic | 84–115 | 84 | 1 | 1 | 0.5 |
| 21 | change | upper.eye.L.center_x | 64–66 | 65 | 0.60473 | 0.53719 | 0.04 |
| 22 | change | upper.eye.L.center_y | 64 | 64 | 0.80905 | 0.76382 | 0.04 |
| 23 | change | upper.eye.L.span_y | 65–69 | 67 | 0.09348 | 0.50707 | 0.02 |
| 24 | change | upper.eye.L.span_z | 65 | 65 | 0.23624 | 0.20603 | 0.028349 |
| 25 | step | upper.eye.R.center_x | 63 | 63 | 6.669e-08 | -0.042853 | 0.04 |
| 26 | change | upper.eye.R.center_x | 64–66 | 65 | -0.62191 | -0.68946 | 0.04 |
| 27 | change | upper.eye.R.center_y | 64 | 64 | 0.80905 | 0.76381 | 0.04 |
| 28 | change | upper.eye.R.span_y | 65–69 | 67 | 0.093601 | 0.50707 | 0.02 |
| 29 | change | upper.eye.R.span_z | 64–65 | 64 | 0.23599 | 0.26602 | 0.028319 |
| 30 | change | upper.scarf.high.intersects.hood | 61–65 | 61 | 1 | 0 | 0.5 |
| 31 | change | upper.strap.front.intersects.strap.rear | 89–90 | 89 | 1 | 0 | 0.5 |
| 32 | change | upper.strap.front.max_edge | 62–65, 67 | 63 | 0.064509 | 0.033439 | 0.016127 |
| 33 | reversal | upper.strap.front.max_edge | 84 | 84 | -0.016921 | 0.013447 | 0.01811 |
