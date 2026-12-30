# Whole-body comparison

Frames 271–305 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-270-quiet.blend

Candidate ..\..\route\attention-quiet-270.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 271–278 | 275 | 0.3023 | 0.478 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 278 | 278 | 1.8715e-05 | -0.079253 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 271–276, 283–286 | 274 | 155.67 | 137.57 | 15 |
| 4 | change | arm.L.elbow_z | 271–278, 280–286 | 275 | 2.1514 | 2.4648 | 0.05 |
| 5 | step | arm.L.elbow_z | 277–279 | 278 | -0.00071383 | -0.14014 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 271–277 | 273 | 5.9634e-08 | 0.14456 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 278 | 278 | -3.0175e-07 | -0.062394 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 271–276 | 271 | 0.21829 | 0.25432 | 0.034926 |
| 9 | change | arm.L.wrist_z | 271–278, 280–282 | 275 | 1.9545 | 2.7781 | 0.05 |
| 10 | step | arm.L.wrist_z | 277–280 | 278 | -0.00062513 | -0.3574 | 0.05 |
| 11 | change | arm.R.elbow_z | 281–286 | 284 | 2.0534 | 1.9984 | 0.05 |
| 12 | change | arm.R.wrist_z | 281–286 | 282 | 1.797 | 1.742 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 273–275, 278–290 | 283 | 3.5029e-07 | -0.055 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 278–290 | 284 | 1.7148e-07 | -0.055 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 278–279 | 278 | 7.1525e-07 | -0.018676 | 0.015 |
| 16 | change | boot.L.sole.top_z | 273–275, 278–290 | 283 | 0.078443 | 0.023443 | 0.015 |
| 17 | step | boot.L.sole.top_z | 278–279 | 278 | 6.9188e-07 | -0.018676 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 273–275, 278–290 | 282 | 2.3531e-08 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 278–290 | 282 | 2.3531e-08 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 278–279 | 278 | 4.7684e-07 | -0.018676 | 0.015 |
| 21 | change | boot.R.sole.top_z | 273–275, 278–290 | 282 | 0.078443 | 0.023443 | 0.015 |
| 22 | step | boot.R.sole.top_z | 278–279 | 278 | 4.3943e-07 | -0.018676 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 273, 277–280 | 278 | 0.13661 | 46.105 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 273, 277–280 | 278 | 4.0983 | 1383.2 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 277–278, 280 | 278 | -0.013426 | 21.885 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 278–279 | 278 | 0.13661 | 46.105 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 273, 277–280 | 278 | 0.26206 | 51.067 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 273, 277–280 | 278 | 7.8619 | 1532 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 277–279 | 278 | 0.26206 | 51.067 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 277, 280 | 277 | 0.0049075 | 32.038 | 15 |
| 31 | change | rig.Shoulder.L.socket | 271–278 | 273 | 5.9634e-08 | 0.14456 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 278 | 278 | -3.0175e-07 | -0.062394 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 278 | 278 | 0.087068 | 18.247 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 278 | 278 | 2.612 | 547.4 | 450 |
| 35 | change | upper.collar.intersects.tunic | 271–277 | 271 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 271–277 | 271 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 278 | 278 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.L.span_y | 277–281 | 279 | 0.4938 | 0.093358 | 0.059256 |
| 39 | step | upper.eye.L.span_y | 277–282 | 277 | 0.00073413 | -0.13953 | 0.059042 |
| 40 | change | upper.eye.R.center_x | 271–279 | 271 | -0.54308 | -0.61332 | 0.04 |
| 41 | change | upper.eye.R.span_y | 277–281 | 279 | 0.51294 | 0.093459 | 0.061553 |
| 42 | step | upper.eye.R.span_y | 277–282 | 281 | -0.00015015 | 0.14077 | 0.061537 |
| 43 | change | upper.scarf.high.center_z | 274–278, 281–283, 286–290, 293–295, 298–300 | 288 | 0.086323 | 0.23612 | 0.04 |
| 44 | step | upper.scarf.high.center_z | 274–275, 278–281, 285–287, 291–293, 297 | 280 | -0.0015431 | -0.062732 | 0.04 |
| 45 | change | upper.scarf.high.intersects.hood | 271–277 | 271 | 0 | 1 | 0.5 |
| 46 | new risk | upper.scarf.high.intersects.hood | 271–277 | 271 | 0 | 1 | 0.5 |
| 47 | step | upper.scarf.high.intersects.hood | 278 | 278 | 0 | -1 | 0.5 |
| 48 | change | upper.scarf.high.span_x | 275–278, 287–290 | 288 | 0.18553 | 0.23643 | 0.022263 |
| 49 | step | upper.scarf.high.span_x | 275–276, 279, 287, 291 | 287 | 4.3405e-05 | 0.029645 | 0.022256 |
| 50 | change | upper.scarf.high.span_z | 275–279, 281–284, 286–297, 299–301 | 283 | 0.59395 | 0.8267 | 0.071274 |
| 51 | step | upper.scarf.high.span_z | 280–282, 285–286, 292–294, 297–298 | 293 | -0.0027902 | 0.16655 | 0.06972 |
| 52 | change | upper.scarf.low.center_z | 276–280, 283–285, 288–292, 295–297 | 278 | 0.079653 | 0.18679 | 0.04 |
| 53 | step | upper.scarf.low.center_z | 276, 281–282, 287–288, 293–294 | 281 | -0.00096473 | -0.044954 | 0.04 |
| 54 | step | upper.scarf.low.span_x | 284 | 284 | -5.6538e-05 | 0.028417 | 0.02 |
| 55 | change | upper.scarf.low.span_x | 285–286 | 285 | 0.15898 | 0.19103 | 0.02 |
| 56 | change | upper.scarf.low.span_z | 277–279, 284–286, 289–291, 296–297 | 285 | 0.43591 | 0.55528 | 0.052309 |
| 57 | step | upper.scarf.low.span_z | 284, 287, 296 | 284 | -0.00017187 | 0.074526 | 0.052335 |
