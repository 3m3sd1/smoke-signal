# Whole-body comparison

Frames 269–311 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-268-quiet.blend

Candidate ..\..\route\quiet-attention-268.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 290–311 | 298 | 0.30228 | 0.47835 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 296–311 | 298 | 157.23 | 138.47 | 15 |
| 3 | change | arm.L.elbow_z | 289–311 | 311 | 2.056 | 2.3215 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 291–311 | 311 | 6.0069e-08 | 0.14448 | 0.055 |
| 5 | change | arm.L.sleeve_50_area | 296–311 | 306 | 0.21866 | 0.25434 | 0.034985 |
| 6 | change | arm.L.wrist_z | 277–285, 288–311 | 311 | 1.8271 | 2.5995 | 0.05 |
| 7 | step | arm.L.wrist_z | 288–294 | 291 | -0.0043126 | 0.093117 | 0.05 |
| 8 | change | boot.L.sole.world_x | 276–291 | 287 | 0.79502 | 0.72883 | 0.015 |
| 9 | change | boot.L.sole.world_y | 280–289 | 287 | -0.13703 | -0.11424 | 0.015 |
| 10 | change | boot.R.sole.world_x | 276–291 | 287 | -0.8748 | -0.94099 | 0.015 |
| 11 | change | boot.R.sole.world_y | 280–289 | 287 | -0.13957 | -0.11678 | 0.015 |
| 12 | change | rig.Shoulder.L.socket | 291–311 | 311 | 6.0069e-08 | 0.14448 | 0.05 |
| 13 | change | upper.collar.intersects.tunic | 291–311 | 291 | 0 | 1 | 0.5 |
| 14 | new risk | upper.collar.intersects.tunic | 291–311 | 291 | 0 | 1 | 0.5 |
| 15 | step | upper.collar.intersects.tunic | 291 | 291 | 0 | 1 | 0.5 |
| 16 | change | upper.eye.L.center_y | 290 | 290 | 0.79692 | 0.75625 | 0.04 |
| 17 | change | upper.eye.L.span_y | 272–278, 288–293 | 291 | 0.50215 | 0.093377 | 0.060258 |
| 18 | step | upper.eye.L.span_y | 272–274, 277–280, 288–289, 292–295 | 289 | 0.00041409 | -0.19728 | 0.060131 |
| 19 | change | upper.eye.L.span_z | 289 | 289 | 0.23578 | 0.26555 | 0.028293 |
| 20 | change | upper.eye.R.center_x | 276–282, 292–294, 307–311 | 277 | -0.54877 | -0.61333 | 0.04 |
| 21 | change | upper.eye.R.center_y | 290 | 290 | 0.7963 | 0.75626 | 0.04 |
| 22 | change | upper.eye.R.span_y | 272–278, 288–293 | 276 | 0.51322 | 0.093447 | 0.061587 |
| 23 | step | upper.eye.R.span_y | 272–274, 277–280, 288–289, 292–295 | 289 | -8.4684e-05 | -0.19728 | 0.061417 |
| 24 | change | upper.scarf.high.center_z | 273–278, 281–284, 287–293, 296–299, 303–305 | 290 | 0.089285 | 0.23909 | 0.04 |
| 25 | step | upper.scarf.high.center_z | 273–274, 278–281, 286–288, 293–295 | 279 | -0.0013721 | -0.052585 | 0.04 |
| 26 | change | upper.scarf.high.intersects.hood | 293–311 | 293 | 0 | 1 | 0.5 |
| 27 | new risk | upper.scarf.high.intersects.hood | 293–311 | 293 | 0 | 1 | 0.5 |
| 28 | step | upper.scarf.high.intersects.hood | 293 | 293 | 0 | 1 | 0.5 |
| 29 | change | upper.scarf.high.span_x | 274–278, 289–293 | 291 | 0.18563 | 0.23866 | 0.022275 |
| 30 | step | upper.scarf.high.span_x | 274–275, 289 | 274 | 0.00012112 | 0.028278 | 0.022232 |
| 31 | change | upper.scarf.high.span_z | 273–279, 281–286, 288–294, 296–301, 304–306 | 283 | 0.59395 | 0.8282 | 0.071274 |
| 32 | step | upper.scarf.high.span_z | 273, 280–282, 286–288, 295–297, 301–302 | 281 | 0.0030618 | 0.14639 | 0.070652 |
| 33 | change | upper.scarf.low.center_z | 275–280, 284–287, 290–295, 299–301 | 293 | 0.080757 | 0.18902 | 0.04 |
| 34 | step | upper.scarf.low.span_x | 285 | 285 | -1.948e-05 | 0.024543 | 0.02 |
| 35 | change | upper.scarf.low.span_x | 286–287 | 286 | 0.159 | 0.19132 | 0.02 |
| 36 | change | upper.scarf.low.span_z | 276–279, 285–288, 291–294, 300–301 | 286 | 0.43599 | 0.55968 | 0.052319 |
| 37 | step | upper.scarf.low.span_z | 285 | 285 | -4.7692e-05 | 0.057072 | 0.052315 |
