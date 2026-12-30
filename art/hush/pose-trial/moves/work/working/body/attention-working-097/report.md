# Whole-body comparison

Frames 98–152 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-097.blend

Candidate ..\..\reach-attention-working-097.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 98–102 | 99 | 0.30208 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 102 | 102 | -5.3172e-06 | -0.056142 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 98–103 | 102 | 157.72 | 117.35 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 103–104 | 104 | 1.3109 | 562.98 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 103–104 | 104 | 0.043698 | 18.766 | 15 |
| 6 | change | arm.L.elbow_z | 98–103 | 99 | 2.1955 | 2.4922 | 0.05 |
| 7 | step | arm.L.elbow_z | 101–102 | 102 | -0.0091255 | -0.11978 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 98–102 | 98 | 2.4578e-07 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 98–99 | 98 | 0.21851 | 0.25432 | 0.034961 |
| 10 | change | arm.L.wrist_z | 98–104 | 99 | 2.0098 | 2.8084 | 0.05 |
| 11 | step | arm.L.wrist_z | 101–105 | 103 | -0.013993 | -0.27199 | 0.05 |
| 12 | angular speed (deg/s) | arm.R.elbow_angle_deg | 118 | 118 | 451.13 | 451.13 | 450 |
| 13 | unverified | hips.hem.depth | 107–124 | 107 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.min_radius | 107–124 | 107 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.off_center | 107–124 | 107 | unknown | unknown | unknown |
| 16 | unverified | hips.hem.width | 107–124 | 107 | unknown | unknown | unknown |
| 17 | change | rig.Elbow.L.turn_deg | 100–104 | 103 | 2.8116 | 46.039 | 15 |
| 18 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 100–104, 122, 133–135 | 103 | 84.347 | 1381.2 | 450 |
| 19 | new risk | rig.Elbow.L.turn_deg | 103 | 103 | 2.8116 | 46.039 | 35 |
| 20 | step | rig.Elbow.L.turn_deg | 105 | 105 | 0.13746 | -18.271 | 15 |
| 21 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 118 | 118 | 535.76 | 535.76 | 450 |
| 22 | change | rig.Hand.L.turn_deg | 100–104 | 102 | 2.1937 | 46.137 | 15 |
| 23 | angular speed (deg/s) | rig.Hand.L.turn_deg | 100–105 | 103 | 85.357 | 1400.1 | 450 |
| 24 | new risk | rig.Hand.L.turn_deg | 102–103 | 103 | 2.8452 | 46.67 | 35 |
| 25 | step | rig.Hand.L.turn_deg | 102, 105 | 102 | 0.83408 | 20.818 | 15 |
| 26 | angular speed (deg/s) | rig.Shin.L.turn_deg | 122 | 122 | 470.89 | 470.89 | 450 |
| 27 | change | rig.Shoulder.L.socket | 98–102 | 98 | 2.4578e-07 | 0.14448 | 0.05 |
| 28 | change | rig.Shoulder.L.turn_deg | 102 | 102 | 2.0291 | 18.576 | 15 |
| 29 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 102, 122–124 | 123 | 705.38 | 705.38 | 450 |
| 30 | change | upper.collar.intersects.tunic | 98–101, 121 | 98 | 0 | 1 | 0.5 |
| 31 | new risk | upper.collar.intersects.tunic | 98–101, 121 | 98 | 0 | 1 | 0.5 |
| 32 | step | upper.collar.intersects.tunic | 102, 121 | 102 | 0 | -1 | 0.5 |
| 33 | shared risk | upper.collar.intersects.tunic | 122–152 | 122 | 1 | 1 | 0.5 |
| 34 | change | upper.eye.L.center_x | 98, 101–103 | 102 | 0.5386 | 0.60473 | 0.04 |
| 35 | change | upper.eye.L.center_y | 101 | 101 | 0.76613 | 0.80915 | 0.04 |
| 36 | change | upper.eye.L.span_y | 102–106 | 104 | 0.50707 | 0.093496 | 0.060848 |
| 37 | step | upper.eye.L.span_y | 102–107 | 103 | -3.2635e-07 | -0.1393 | 0.060848 |
| 38 | change | upper.eye.L.span_z | 102–103 | 102 | 0.20659 | 0.23624 | 0.024791 |
| 39 | change | upper.eye.R.center_x | 98–99, 101–103 | 98 | -0.53055 | -0.61332 | 0.04 |
| 40 | change | upper.eye.R.center_y | 101 | 101 | 0.76612 | 0.80915 | 0.04 |
| 41 | change | upper.eye.R.span_y | 102–106 | 104 | 0.50707 | 0.09364 | 0.060848 |
| 42 | step | upper.eye.R.span_y | 102–107 | 103 | -3.257e-07 | -0.1393 | 0.060848 |
| 43 | change | upper.strap.front.intersects.strap.rear | 125 | 125 | 1 | 0 | 0.5 |
| 44 | step | upper.strap.front.intersects.strap.rear | 125–126 | 125 | 0 | -1 | 0.5 |
| 45 | change | upper.strap.front.max_edge | 100–103, 121–122 | 100 | 0.032823 | 0.074102 | 0.015 |
| 46 | step | upper.strap.front.max_edge | 100 | 100 | -2.0208e-05 | 0.041259 | 0.015 |
| 47 | reversal | upper.strap.front.max_edge | 104, 121, 123 | 123 | 0.0065226 | -0.024572 | 0.021228 |
