# Whole-body comparison

Frames 284–338 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-283.blend

Candidate ..\..\reach-quiet-working-283.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 284–288 | 285 | 0.47696 | 0.30244 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 284–289 | 288 | 117.65 | 156.09 | 15 |
| 3 | change | arm.L.elbow_z | 284–288 | 285 | 2.4167 | 2.134 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 284–288 | 284 | 0.14448 | 2.3853e-07 | 0.055 |
| 5 | change | arm.L.wrist_z | 284–290 | 285 | 2.7163 | 1.9328 | 0.05 |
| 6 | unverified | hips.hem.depth | 296–307 | 296 | unknown | unknown | unknown |
| 7 | unverified | hips.hem.min_radius | 296–307 | 296 | unknown | unknown | unknown |
| 8 | unverified | hips.hem.off_center | 296–307 | 296 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.width | 296–307 | 296 | unknown | unknown | unknown |
| 10 | change | rig.Elbow.L.turn_deg | 286–290 | 289 | 46.053 | 2.9788 | 15 |
| 11 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 308–309, 319–320 | 320 | 763.58 | 763.58 | 450 |
| 12 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 304 | 304 | 467.4 | 467.4 | 450 |
| 13 | change | rig.Hand.L.turn_deg | 286–290 | 288 | 46.096 | 2.2295 | 15 |
| 14 | angular speed (deg/s) | rig.Shin.L.turn_deg | 309 | 309 | 592.12 | 592.12 | 450 |
| 15 | change | rig.Shoulder.L.socket | 284–288 | 284 | 0.14448 | 2.3853e-07 | 0.05 |
| 16 | change | rig.Shoulder.L.turn_deg | 288 | 288 | 18.394 | 2.0812 | 15 |
| 17 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 308–310 | 309 | 686.92 | 686.92 | 450 |
| 18 | change | upper.collar.intersects.tunic | 284–287 | 284 | 1 | 0 | 0.5 |
| 19 | shared risk | upper.collar.intersects.tunic | 307–338 | 307 | 1 | 1 | 0.5 |
| 20 | change | upper.eye.L.center_x | 287–289 | 288 | 0.60473 | 0.5372 | 0.04 |
| 21 | change | upper.eye.L.center_y | 287 | 287 | 0.80946 | 0.76381 | 0.04 |
| 22 | change | upper.eye.L.span_y | 288–292 | 290 | 0.093475 | 0.50707 | 0.02 |
| 23 | change | upper.eye.L.span_z | 288 | 288 | 0.23624 | 0.20603 | 0.028349 |
| 24 | change | upper.eye.R.center_x | 284, 287–289 | 288 | -0.62191 | -0.68945 | 0.04 |
| 25 | step | upper.eye.R.center_x | 286 | 286 | 2.0508e-08 | -0.056807 | 0.04 |
| 26 | change | upper.eye.R.center_y | 287 | 287 | 0.80946 | 0.7638 | 0.04 |
| 27 | change | upper.eye.R.span_y | 288–292 | 290 | 0.093566 | 0.50707 | 0.02 |
| 28 | change | upper.eye.R.span_z | 287–288 | 287 | 0.236 | 0.266 | 0.02832 |
| 29 | change | upper.scarf.high.intersects.hood | 284–288 | 284 | 1 | 0 | 0.5 |
| 30 | change | upper.strap.front.center_x | 286 | 286 | 0.20989 | 0.16864 | 0.04 |
| 31 | change | upper.strap.front.intersects.strap.rear | 319, 322 | 319 | 0 | 1 | 0.5 |
| 32 | step | upper.strap.front.intersects.strap.rear | 319, 322 | 319 | 0 | 1 | 0.5 |
| 33 | change | upper.strap.front.max_edge | 285, 290–293, 306–307, 322 | 322 | 0.033621 | 0.11959 | 0.015 |
| 34 | reversal | upper.strap.front.max_edge | 308, 323 | 323 | 0.074442 | -0.01161 | 0.027016 |
| 35 | step | upper.strap.front.max_edge | 322 | 322 | -0.0014325 | 0.084568 | 0.015 |
