# Whole-body comparison

Frames 247–301 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-246.blend

Candidate ..\..\reach-quiet-working-246.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 247–251 | 248 | 0.47696 | 0.30214 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 247–252 | 251 | 117.47 | 158.43 | 15 |
| 3 | change | arm.L.elbow_z | 247–252 | 248 | 2.4349 | 2.1491 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 247–251 | 247 | 0.14448 | 6.3658e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 247–253 | 248 | 2.739 | 1.9414 | 0.05 |
| 6 | unverified | hips.hem.depth | 256–273 | 256 | unknown | unknown | unknown |
| 7 | unverified | hips.hem.min_radius | 256–273 | 256 | unknown | unknown | unknown |
| 8 | unverified | hips.hem.off_center | 256–273 | 256 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.width | 256–273 | 256 | unknown | unknown | unknown |
| 10 | change | rig.Elbow.L.turn_deg | 249–253 | 252 | 45.35 | 2.4253 | 15 |
| 11 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 271, 282–284 | 283 | 645.86 | 645.86 | 450 |
| 12 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 267 | 267 | 474.02 | 474.02 | 450 |
| 13 | change | rig.Hand.L.turn_deg | 249–253 | 251 | 45.367 | 1.9025 | 15 |
| 14 | angular speed (deg/s) | rig.Shin.L.turn_deg | 272 | 272 | 457.15 | 457.15 | 450 |
| 15 | change | rig.Shoulder.L.socket | 247–251 | 247 | 0.14448 | 6.3658e-08 | 0.05 |
| 16 | change | rig.Shoulder.L.turn_deg | 251 | 251 | 18.14 | 1.8646 | 15 |
| 17 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 271–273 | 272 | 695.9 | 695.9 | 450 |
| 18 | change | upper.collar.intersects.tunic | 247–250 | 247 | 1 | 0 | 0.5 |
| 19 | shared risk | upper.collar.intersects.tunic | 271–301 | 271 | 1 | 1 | 0.5 |
| 20 | change | upper.eye.L.center_x | 250–252 | 251 | 0.60473 | 0.53726 | 0.04 |
| 21 | change | upper.eye.L.center_y | 250–251 | 251 | 0.80384 | 0.75527 | 0.04 |
| 22 | change | upper.eye.R.center_x | 247, 250–252 | 251 | -0.62191 | -0.68939 | 0.04 |
| 23 | step | upper.eye.R.center_x | 249 | 249 | 2.2775e-06 | -0.05583 | 0.04 |
| 24 | change | upper.eye.R.center_y | 250–251 | 251 | 0.80383 | 0.75526 | 0.04 |
| 25 | change | upper.eye.R.span_z | 250–251 | 251 | 0.23988 | 0.27349 | 0.028785 |
| 26 | change | upper.scarf.high.intersects.hood | 247–251 | 247 | 1 | 0 | 0.5 |
| 27 | reversal | upper.strap.front.max_edge | 270 | 270 | 0.010934 | -0.009118 | 0.019919 |
