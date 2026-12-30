# Whole-body comparison

Frames 61–115 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-060.blend

Candidate ..\..\reach-attention-working-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 61–65 | 62 | 0.30215 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 65 | 65 | 6.3208e-06 | -0.056156 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 61–66 | 65 | 157.51 | 117.43 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 66–67 | 67 | 2.8247 | 556.32 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 66–67 | 67 | -0.094156 | 18.544 | 15 |
| 6 | change | arm.L.elbow_z | 61–66 | 62 | 2.1079 | 2.3893 | 0.05 |
| 7 | step | arm.L.elbow_z | 64–65 | 65 | 0.0027061 | -0.10351 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 61–65 | 62 | 2.4587e-07 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 61–62 | 61 | 0.21867 | 0.25432 | 0.034987 |
| 10 | change | arm.L.wrist_z | 61–67 | 62 | 1.8974 | 2.6863 | 0.05 |
| 11 | step | arm.L.wrist_z | 64–68 | 66 | 0.0023229 | -0.25371 | 0.05 |
| 12 | unverified | hips.hem.depth | 72–85 | 72 | unknown | unknown | unknown |
| 13 | unverified | hips.hem.min_radius | 72–85 | 72 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.off_center | 72–85 | 72 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.width | 72–85 | 72 | unknown | unknown | unknown |
| 16 | change | rig.Elbow.L.turn_deg | 63–67 | 66 | 2.8701 | 45.8 | 15 |
| 17 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 63–67, 85–86, 97–98 | 66 | 86.103 | 1374 | 450 |
| 18 | new risk | rig.Elbow.L.turn_deg | 66 | 66 | 2.8701 | 45.8 | 35 |
| 19 | step | rig.Elbow.L.turn_deg | 68 | 68 | 0.17406 | -18.068 | 15 |
| 20 | change | rig.Hand.L.turn_deg | 63–67 | 65 | 2.1131 | 45.889 | 15 |
| 21 | angular speed (deg/s) | rig.Hand.L.turn_deg | 63–68, 95 | 66 | 86.433 | 1394 | 450 |
| 22 | new risk | rig.Hand.L.turn_deg | 65–66 | 66 | 2.8811 | 46.468 | 35 |
| 23 | step | rig.Hand.L.turn_deg | 65, 68 | 65 | 0.96745 | 20.89 | 15 |
| 24 | angular speed (deg/s) | rig.Shin.L.turn_deg | 85 | 85 | 458.42 | 458.42 | 450 |
| 25 | change | rig.Shoulder.L.socket | 61–65 | 62 | 2.4587e-07 | 0.14448 | 0.05 |
| 26 | change | rig.Shoulder.L.turn_deg | 65 | 65 | 2.1855 | 18.23 | 15 |
| 27 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 65, 85–87 | 86 | 684.13 | 684.13 | 450 |
| 28 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 84 | 84 | 452.32 | 452.32 | 450 |
| 29 | change | upper.collar.intersects.tunic | 61–64 | 61 | 0 | 1 | 0.5 |
| 30 | new risk | upper.collar.intersects.tunic | 61–64 | 61 | 0 | 1 | 0.5 |
| 31 | step | upper.collar.intersects.tunic | 65 | 65 | 0 | -1 | 0.5 |
| 32 | shared risk | upper.collar.intersects.tunic | 84–115 | 84 | 1 | 1 | 0.5 |
| 33 | change | upper.eye.L.center_x | 64–66 | 65 | 0.53719 | 0.60473 | 0.04 |
| 34 | change | upper.eye.L.center_y | 64 | 64 | 0.76382 | 0.80905 | 0.04 |
| 35 | change | upper.eye.L.span_y | 65–69 | 67 | 0.50707 | 0.09348 | 0.060848 |
| 36 | step | upper.eye.L.span_y | 65–70 | 66 | -1.3805e-07 | -0.13921 | 0.060848 |
| 37 | change | upper.eye.L.span_z | 65 | 65 | 0.20603 | 0.23624 | 0.024723 |
| 38 | change | upper.eye.R.center_x | 64–66 | 65 | -0.68946 | -0.62191 | 0.04 |
| 39 | change | upper.eye.R.center_y | 64 | 64 | 0.76381 | 0.80905 | 0.04 |
| 40 | change | upper.eye.R.span_y | 65–69 | 67 | 0.50707 | 0.093601 | 0.060848 |
| 41 | step | upper.eye.R.span_y | 65–70 | 66 | -1.389e-07 | -0.13921 | 0.060848 |
| 42 | change | upper.scarf.high.intersects.hood | 61–65 | 61 | 0 | 1 | 0.5 |
| 43 | new risk | upper.scarf.high.intersects.hood | 61–65 | 61 | 0 | 1 | 0.5 |
| 44 | step | upper.scarf.high.intersects.hood | 66 | 66 | 0 | -1 | 0.5 |
| 45 | change | upper.strap.front.intersects.strap.rear | 89–90 | 89 | 0 | 1 | 0.5 |
| 46 | step | upper.strap.front.intersects.strap.rear | 89, 91 | 89 | 0 | 1 | 0.5 |
| 47 | change | upper.strap.front.max_edge | 62–65, 67, 83 | 63 | 0.033439 | 0.064509 | 0.015 |
| 48 | step | upper.strap.front.max_edge | 62 | 62 | -1.1669e-05 | 0.022511 | 0.015 |
| 49 | reversal | upper.strap.front.max_edge | 84 | 84 | 0.013447 | -0.016921 | 0.017571 |
