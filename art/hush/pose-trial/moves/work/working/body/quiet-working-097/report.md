# Whole-body comparison

Frames 98–152 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-097.blend

Candidate ..\..\reach-quiet-working-097.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 98–102 | 99 | 0.47696 | 0.30208 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 98–103 | 102 | 117.35 | 157.72 | 15 |
| 3 | change | arm.L.elbow_z | 98–103 | 99 | 2.4922 | 2.1955 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 98–102 | 98 | 0.14448 | 2.4578e-07 | 0.055 |
| 5 | change | arm.L.wrist_z | 98–104 | 99 | 2.8084 | 2.0098 | 0.05 |
| 6 | angular speed (deg/s) | arm.R.elbow_angle_deg | 118 | 118 | 451.13 | 451.13 | 450 |
| 7 | unverified | hips.hem.depth | 107–124 | 107 | unknown | unknown | unknown |
| 8 | unverified | hips.hem.min_radius | 107–124 | 107 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.off_center | 107–124 | 107 | unknown | unknown | unknown |
| 10 | unverified | hips.hem.width | 107–124 | 107 | unknown | unknown | unknown |
| 11 | change | rig.Elbow.L.turn_deg | 100–104 | 103 | 46.039 | 2.8116 | 15 |
| 12 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 122, 133–135 | 134 | 662.06 | 662.06 | 450 |
| 13 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 118 | 118 | 535.76 | 535.76 | 450 |
| 14 | change | rig.Hand.L.turn_deg | 100–104 | 102 | 46.137 | 2.1937 | 15 |
| 15 | angular speed (deg/s) | rig.Shin.L.turn_deg | 122 | 122 | 470.89 | 470.89 | 450 |
| 16 | change | rig.Shoulder.L.socket | 98–102 | 98 | 0.14448 | 2.4578e-07 | 0.05 |
| 17 | change | rig.Shoulder.L.turn_deg | 102 | 102 | 18.576 | 2.0291 | 15 |
| 18 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 122–124 | 123 | 705.38 | 705.38 | 450 |
| 19 | change | upper.collar.intersects.tunic | 98–101, 121 | 98 | 1 | 0 | 0.5 |
| 20 | shared risk | upper.collar.intersects.tunic | 122–152 | 122 | 1 | 1 | 0.5 |
| 21 | step | upper.collar.intersects.tunic | 122 | 122 | 0 | 1 | 0.5 |
| 22 | change | upper.eye.L.center_x | 98, 101–103 | 102 | 0.60473 | 0.5386 | 0.04 |
| 23 | step | upper.eye.L.center_x | 100–101 | 100 | -2.2333e-08 | -0.044237 | 0.04 |
| 24 | change | upper.eye.L.center_y | 101 | 101 | 0.80915 | 0.76613 | 0.04 |
| 25 | change | upper.eye.L.span_y | 102–106 | 104 | 0.093496 | 0.50707 | 0.02 |
| 26 | change | upper.eye.L.span_z | 102 | 102 | 0.23624 | 0.20659 | 0.028349 |
| 27 | change | upper.eye.R.center_x | 98–99, 101–103 | 98 | -0.61332 | -0.53055 | 0.04 |
| 28 | step | upper.eye.R.center_x | 100–101 | 100 | -3.6623e-08 | -0.063307 | 0.04 |
| 29 | change | upper.eye.R.center_y | 101 | 101 | 0.80915 | 0.76612 | 0.04 |
| 30 | change | upper.eye.R.span_y | 102–106 | 104 | 0.09364 | 0.50707 | 0.02 |
| 31 | change | upper.strap.front.intersects.strap.rear | 125 | 125 | 0 | 1 | 0.5 |
| 32 | change | upper.strap.front.max_edge | 100–103 | 100 | 0.074102 | 0.032823 | 0.018525 |
| 33 | reversal | upper.strap.front.max_edge | 104, 121, 123 | 123 | -0.024572 | 0.0065226 | 0.02477 |
