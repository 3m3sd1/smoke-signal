# Whole-body comparison

Frames 135–189 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-134.blend

Candidate ..\..\reach-attention-working-134.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 135–139 | 136 | 0.3025 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 139 | 139 | 2.7959e-05 | -0.056261 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 135–140 | 139 | 155.87 | 117.64 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 140–141 | 141 | 0.72797 | 535.32 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 140–141 | 141 | -0.024266 | 17.844 | 15 |
| 6 | change | arm.L.elbow_z | 135–139 | 136 | 2.1351 | 2.4175 | 0.05 |
| 7 | step | arm.L.elbow_z | 138–139 | 139 | -0.00098515 | -0.10791 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 135–139 | 135 | 4.8056e-07 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 135–136 | 135 | 0.21831 | 0.25432 | 0.034929 |
| 10 | change | arm.L.wrist_z | 135–141 | 136 | 1.9301 | 2.7176 | 0.05 |
| 11 | step | arm.L.wrist_z | 138–142 | 140 | 0.0002104 | -0.25561 | 0.05 |
| 12 | unverified | hips.hem.depth | 148–149 | 148 | unknown | unknown | unknown |
| 13 | unverified | hips.hem.min_radius | 148–149 | 148 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.off_center | 148–149 | 148 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.width | 148–149 | 148 | unknown | unknown | unknown |
| 16 | change | rig.Elbow.L.turn_deg | 137–141 | 140 | 3.0032 | 46.109 | 15 |
| 17 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 137–141, 159–160, 170–171 | 140 | 90.096 | 1383.3 | 450 |
| 18 | new risk | rig.Elbow.L.turn_deg | 140 | 140 | 3.0032 | 46.109 | 35 |
| 19 | step | rig.Elbow.L.turn_deg | 142 | 142 | 0.2037 | -17.929 | 15 |
| 20 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 155 | 155 | 488.94 | 488.94 | 450 |
| 21 | change | rig.Hand.L.turn_deg | 137–141 | 139 | 2.2547 | 45.962 | 15 |
| 22 | angular speed (deg/s) | rig.Hand.L.turn_deg | 137–142, 170 | 140 | 90.029 | 1399.4 | 450 |
| 23 | new risk | rig.Hand.L.turn_deg | 139–140 | 140 | 3.001 | 46.647 | 35 |
| 24 | step | rig.Hand.L.turn_deg | 139, 142 | 139 | 0.92404 | 20.922 | 15 |
| 25 | angular speed (deg/s) | rig.Shin.L.turn_deg | 160 | 160 | 612.85 | 612.85 | 450 |
| 26 | change | rig.Shoulder.L.socket | 135–139 | 135 | 4.8056e-07 | 0.14448 | 0.05 |
| 27 | change | rig.Shoulder.L.turn_deg | 139 | 139 | 2.2431 | 18.656 | 15 |
| 28 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 139, 159–161 | 160 | 698.62 | 698.62 | 450 |
| 29 | change | upper.collar.intersects.tunic | 135–138 | 135 | 0 | 1 | 0.5 |
| 30 | new risk | upper.collar.intersects.tunic | 135–138 | 135 | 0 | 1 | 0.5 |
| 31 | step | upper.collar.intersects.tunic | 139 | 139 | 0 | -1 | 0.5 |
| 32 | shared risk | upper.collar.intersects.tunic | 158–189 | 158 | 1 | 1 | 0.5 |
| 33 | change | upper.eye.L.center_x | 138–140 | 139 | 0.5372 | 0.60473 | 0.04 |
| 34 | change | upper.eye.L.center_y | 138 | 138 | 0.76381 | 0.80946 | 0.04 |
| 35 | change | upper.eye.L.span_y | 139–143 | 141 | 0.50707 | 0.093475 | 0.060848 |
| 36 | step | upper.eye.L.span_y | 139–144 | 140 | 2.3443e-08 | -0.13958 | 0.060848 |
| 37 | change | upper.eye.L.span_z | 139 | 139 | 0.20603 | 0.23624 | 0.024724 |
| 38 | change | upper.eye.R.center_x | 135, 138–140 | 139 | -0.68945 | -0.62191 | 0.04 |
| 39 | change | upper.eye.R.center_y | 138 | 138 | 0.7638 | 0.80946 | 0.04 |
| 40 | change | upper.eye.R.span_y | 139–143 | 141 | 0.50707 | 0.093566 | 0.060848 |
| 41 | step | upper.eye.R.span_y | 139–144 | 140 | 2.3286e-08 | -0.13958 | 0.060848 |
| 42 | change | upper.scarf.high.intersects.hood | 135–139 | 135 | 0 | 1 | 0.5 |
| 43 | new risk | upper.scarf.high.intersects.hood | 135–139 | 135 | 0 | 1 | 0.5 |
| 44 | step | upper.scarf.high.intersects.hood | 140 | 140 | 0 | -1 | 0.5 |
| 45 | change | upper.strap.front.intersects.strap.rear | 167 | 167 | 1 | 0 | 0.5 |
| 46 | step | upper.strap.front.intersects.strap.rear | 167 | 167 | 0 | -1 | 0.5 |
| 47 | change | upper.strap.front.max_edge | 136, 157–158 | 158 | 0.064208 | 0.090575 | 0.016052 |
| 48 | step | upper.strap.front.max_edge | 136 | 136 | 0.018555 | 0.038331 | 0.026055 |
| 49 | reversal | upper.strap.front.max_edge | 159 | 159 | 0.018854 | -0.015416 | 0.020766 |
