# Whole-body comparison

Frames 247–301 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-246.blend

Candidate ..\..\reach-attention-working-246.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 247–251 | 248 | 0.30214 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 251 | 251 | -5.4832e-06 | -0.056159 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 247–252 | 251 | 158.43 | 117.47 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 252–253 | 253 | 0.77984 | 568.38 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 252–253 | 253 | 0.025995 | 18.946 | 15 |
| 6 | change | arm.L.elbow_z | 247–252 | 248 | 2.1491 | 2.4349 | 0.05 |
| 7 | step | arm.L.elbow_z | 250–251 | 251 | -0.0018909 | -0.10815 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 247–251 | 247 | 6.3658e-08 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 247–248 | 247 | 0.21881 | 0.25432 | 0.03501 |
| 10 | change | arm.L.wrist_z | 247–253 | 248 | 1.9414 | 2.739 | 0.05 |
| 11 | step | arm.L.wrist_z | 250–254 | 252 | -0.0016184 | -0.25953 | 0.05 |
| 12 | unverified | hips.hem.depth | 256–273 | 256 | unknown | unknown | unknown |
| 13 | unverified | hips.hem.min_radius | 256–273 | 256 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.off_center | 256–273 | 256 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.width | 256–273 | 256 | unknown | unknown | unknown |
| 16 | change | rig.Elbow.L.turn_deg | 249–253 | 252 | 2.4253 | 45.35 | 15 |
| 17 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 249–253, 271, 282–284 | 252 | 72.758 | 1360.5 | 450 |
| 18 | new risk | rig.Elbow.L.turn_deg | 252 | 252 | 2.4253 | 45.35 | 35 |
| 19 | step | rig.Elbow.L.turn_deg | 254 | 254 | 0.14063 | -18.017 | 15 |
| 20 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 267 | 267 | 474.02 | 474.02 | 450 |
| 21 | change | rig.Hand.L.turn_deg | 249–253 | 251 | 1.9025 | 45.367 | 15 |
| 22 | angular speed (deg/s) | rig.Hand.L.turn_deg | 249–254 | 252 | 74.246 | 1377.1 | 450 |
| 23 | new risk | rig.Hand.L.turn_deg | 251–252 | 252 | 2.4749 | 45.905 | 35 |
| 24 | step | rig.Hand.L.turn_deg | 251, 254 | 251 | 0.70902 | 19.83 | 15 |
| 25 | angular speed (deg/s) | rig.Shin.L.turn_deg | 272 | 272 | 457.15 | 457.15 | 450 |
| 26 | change | rig.Shoulder.L.socket | 247–251 | 247 | 6.3658e-08 | 0.14448 | 0.05 |
| 27 | change | rig.Shoulder.L.turn_deg | 251 | 251 | 1.8646 | 18.14 | 15 |
| 28 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 251, 271–273 | 272 | 695.9 | 695.9 | 450 |
| 29 | change | upper.collar.intersects.tunic | 247–250 | 247 | 0 | 1 | 0.5 |
| 30 | new risk | upper.collar.intersects.tunic | 247–250 | 247 | 0 | 1 | 0.5 |
| 31 | step | upper.collar.intersects.tunic | 251 | 251 | 0 | -1 | 0.5 |
| 32 | shared risk | upper.collar.intersects.tunic | 271–301 | 271 | 1 | 1 | 0.5 |
| 33 | change | upper.eye.L.center_x | 250–252 | 251 | 0.53726 | 0.60473 | 0.04 |
| 34 | change | upper.eye.L.center_y | 250–251 | 251 | 0.75527 | 0.80384 | 0.04 |
| 35 | change | upper.eye.L.span_z | 251 | 251 | 0.20605 | 0.23243 | 0.024726 |
| 36 | change | upper.eye.R.center_x | 247, 250–252 | 251 | -0.68939 | -0.62191 | 0.04 |
| 37 | change | upper.eye.R.center_y | 250–251 | 251 | 0.75526 | 0.80383 | 0.04 |
| 38 | change | upper.eye.R.span_z | 251 | 251 | 0.27349 | 0.23988 | 0.032819 |
| 39 | change | upper.scarf.high.intersects.hood | 247–251 | 247 | 0 | 1 | 0.5 |
| 40 | new risk | upper.scarf.high.intersects.hood | 247–251 | 247 | 0 | 1 | 0.5 |
| 41 | step | upper.scarf.high.intersects.hood | 252 | 252 | 0 | -1 | 0.5 |
| 42 | step | upper.strap.front.max_edge | 248 | 248 | 0.014618 | 0.028546 | 0.022118 |
| 43 | reversal | upper.strap.front.max_edge | 270, 272 | 270 | -0.009118 | 0.010934 | 0.018279 |
