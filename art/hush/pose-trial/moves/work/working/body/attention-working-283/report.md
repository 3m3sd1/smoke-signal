# Whole-body comparison

Frames 284–338 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-283.blend

Candidate ..\..\reach-attention-working-283.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 284–288 | 285 | 0.30244 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 288 | 288 | -8.9928e-06 | -0.056046 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 284–289 | 288 | 156.09 | 117.65 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 289–290 | 290 | 4.3547 | 544.3 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 289–290 | 290 | 0.14516 | 18.143 | 15 |
| 6 | change | arm.L.elbow_z | 284–288 | 285 | 2.134 | 2.4167 | 0.05 |
| 7 | step | arm.L.elbow_z | 287–288 | 288 | -0.0017955 | -0.10841 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 284–288 | 284 | 2.3853e-07 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 284–286 | 284 | 0.21826 | 0.25432 | 0.034922 |
| 10 | change | arm.L.wrist_z | 284–290 | 285 | 1.9328 | 2.7163 | 0.05 |
| 11 | step | arm.L.wrist_z | 287–291 | 289 | -0.0026851 | -0.25759 | 0.05 |
| 12 | unverified | hips.hem.depth | 296–307 | 296 | unknown | unknown | unknown |
| 13 | unverified | hips.hem.min_radius | 296–307 | 296 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.off_center | 296–307 | 296 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.width | 296–307 | 296 | unknown | unknown | unknown |
| 16 | change | rig.Elbow.L.turn_deg | 286–290 | 289 | 2.9788 | 46.053 | 15 |
| 17 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 286–290, 308–309, 319–320 | 289 | 89.363 | 1381.6 | 450 |
| 18 | new risk | rig.Elbow.L.turn_deg | 289 | 289 | 2.9788 | 46.053 | 35 |
| 19 | step | rig.Elbow.L.turn_deg | 291 | 291 | 0.1984 | -17.949 | 15 |
| 20 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 304 | 304 | 467.4 | 467.4 | 450 |
| 21 | change | rig.Hand.L.turn_deg | 286–290 | 288 | 2.2295 | 46.096 | 15 |
| 22 | angular speed (deg/s) | rig.Hand.L.turn_deg | 286–291 | 289 | 90.553 | 1400 | 450 |
| 23 | new risk | rig.Hand.L.turn_deg | 288–289 | 289 | 3.0184 | 46.666 | 35 |
| 24 | step | rig.Hand.L.turn_deg | 288, 291 | 288 | 0.96927 | 20.973 | 15 |
| 25 | angular speed (deg/s) | rig.Shin.L.turn_deg | 309 | 309 | 592.12 | 592.12 | 450 |
| 26 | change | rig.Shoulder.L.socket | 284–288 | 284 | 2.3853e-07 | 0.14448 | 0.05 |
| 27 | change | rig.Shoulder.L.turn_deg | 288 | 288 | 2.0812 | 18.394 | 15 |
| 28 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 288, 308–310 | 309 | 686.92 | 686.92 | 450 |
| 29 | change | upper.collar.intersects.tunic | 284–287 | 284 | 0 | 1 | 0.5 |
| 30 | new risk | upper.collar.intersects.tunic | 284–287 | 284 | 0 | 1 | 0.5 |
| 31 | step | upper.collar.intersects.tunic | 288 | 288 | 0 | -1 | 0.5 |
| 32 | shared risk | upper.collar.intersects.tunic | 307–338 | 307 | 1 | 1 | 0.5 |
| 33 | change | upper.eye.L.center_x | 287–289 | 288 | 0.5372 | 0.60473 | 0.04 |
| 34 | change | upper.eye.L.center_y | 287 | 287 | 0.76381 | 0.80946 | 0.04 |
| 35 | change | upper.eye.L.span_y | 288–292 | 290 | 0.50707 | 0.093475 | 0.060848 |
| 36 | step | upper.eye.L.span_y | 288–293 | 289 | -8.1339e-08 | -0.13958 | 0.060848 |
| 37 | change | upper.eye.L.span_z | 288 | 288 | 0.20603 | 0.23624 | 0.024724 |
| 38 | change | upper.eye.R.center_x | 284, 287–289 | 288 | -0.68945 | -0.62191 | 0.04 |
| 39 | change | upper.eye.R.center_y | 287 | 287 | 0.7638 | 0.80946 | 0.04 |
| 40 | change | upper.eye.R.span_y | 288–292 | 290 | 0.50707 | 0.093566 | 0.060848 |
| 41 | step | upper.eye.R.span_y | 288–293 | 289 | -8.1647e-08 | -0.13958 | 0.060848 |
| 42 | change | upper.scarf.high.intersects.hood | 284–288 | 284 | 0 | 1 | 0.5 |
| 43 | new risk | upper.scarf.high.intersects.hood | 284–288 | 284 | 0 | 1 | 0.5 |
| 44 | step | upper.scarf.high.intersects.hood | 289 | 289 | 0 | -1 | 0.5 |
| 45 | change | upper.strap.front.center_x | 286 | 286 | 0.16864 | 0.20989 | 0.04 |
| 46 | step | upper.strap.front.center_x | 323 | 323 | 0.017474 | 0.052223 | 0.04 |
| 47 | change | upper.strap.front.intersects.strap.rear | 319, 322 | 319 | 1 | 0 | 0.5 |
| 48 | step | upper.strap.front.intersects.strap.rear | 320, 323 | 320 | 0 | 1 | 0.5 |
| 49 | change | upper.strap.front.max_edge | 285, 290–293, 306–307, 322 | 322 | 0.11959 | 0.033621 | 0.029899 |
| 50 | step | upper.strap.front.max_edge | 285, 311 | 285 | 0.017016 | 0.03773 | 0.024516 |
| 51 | reversal | upper.strap.front.max_edge | 308, 323 | 323 | -0.01161 | 0.074442 | 0.029899 |
