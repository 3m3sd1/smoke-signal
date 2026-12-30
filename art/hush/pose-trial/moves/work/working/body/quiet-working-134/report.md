# Whole-body comparison

Frames 135–189 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-134.blend

Candidate ..\..\reach-quiet-working-134.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 135–139 | 136 | 0.47696 | 0.3025 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 135–140 | 139 | 117.64 | 155.87 | 15 |
| 3 | change | arm.L.elbow_z | 135–139 | 136 | 2.4175 | 2.1351 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 135–139 | 135 | 0.14448 | 4.8056e-07 | 0.055 |
| 5 | change | arm.L.wrist_z | 135–141 | 136 | 2.7176 | 1.9301 | 0.05 |
| 6 | unverified | hips.hem.depth | 148–149 | 148 | unknown | unknown | unknown |
| 7 | unverified | hips.hem.min_radius | 148–149 | 148 | unknown | unknown | unknown |
| 8 | unverified | hips.hem.off_center | 148–149 | 148 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.width | 148–149 | 148 | unknown | unknown | unknown |
| 10 | change | rig.Elbow.L.turn_deg | 137–141 | 140 | 46.109 | 3.0032 | 15 |
| 11 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 159–160, 170–171 | 171 | 833.37 | 833.37 | 450 |
| 12 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 155 | 155 | 488.94 | 488.94 | 450 |
| 13 | change | rig.Hand.L.turn_deg | 137–141 | 139 | 45.962 | 2.2547 | 15 |
| 14 | angular speed (deg/s) | rig.Hand.L.turn_deg | 170 | 170 | 500.61 | 500.61 | 450 |
| 15 | angular speed (deg/s) | rig.Shin.L.turn_deg | 160 | 160 | 612.85 | 612.85 | 450 |
| 16 | change | rig.Shoulder.L.socket | 135–139 | 135 | 0.14448 | 4.8056e-07 | 0.05 |
| 17 | change | rig.Shoulder.L.turn_deg | 139 | 139 | 18.656 | 2.2431 | 15 |
| 18 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 159–161 | 160 | 698.62 | 698.62 | 450 |
| 19 | change | upper.collar.intersects.tunic | 135–138 | 135 | 1 | 0 | 0.5 |
| 20 | shared risk | upper.collar.intersects.tunic | 158–189 | 158 | 1 | 1 | 0.5 |
| 21 | change | upper.eye.L.center_x | 138–140 | 139 | 0.60473 | 0.5372 | 0.04 |
| 22 | change | upper.eye.L.center_y | 138 | 138 | 0.80946 | 0.76381 | 0.04 |
| 23 | change | upper.eye.L.span_y | 139–143 | 141 | 0.093475 | 0.50707 | 0.02 |
| 24 | change | upper.eye.L.span_z | 139 | 139 | 0.23624 | 0.20603 | 0.028349 |
| 25 | change | upper.eye.R.center_x | 135, 138–140 | 139 | -0.62191 | -0.68945 | 0.04 |
| 26 | step | upper.eye.R.center_x | 137 | 137 | -5.8291e-08 | -0.058132 | 0.04 |
| 27 | change | upper.eye.R.center_y | 138 | 138 | 0.80946 | 0.7638 | 0.04 |
| 28 | change | upper.eye.R.span_y | 139–143 | 141 | 0.093566 | 0.50707 | 0.02 |
| 29 | change | upper.eye.R.span_z | 138–139 | 138 | 0.236 | 0.266 | 0.02832 |
| 30 | change | upper.scarf.high.intersects.hood | 135–139 | 135 | 1 | 0 | 0.5 |
| 31 | step | upper.strap.front.center_x | 158 | 158 | 0.13508 | 0.15928 | 0.15508 |
| 32 | change | upper.strap.front.intersects.strap.rear | 167 | 167 | 0 | 1 | 0.5 |
| 33 | step | upper.strap.front.intersects.strap.rear | 168 | 168 | 0 | -1 | 0.5 |
| 34 | change | upper.strap.front.max_edge | 136, 158 | 158 | 0.090575 | 0.064208 | 0.022644 |
| 35 | reversal | upper.strap.front.max_edge | 159 | 159 | -0.015416 | 0.018854 | 0.022644 |
