# Whole-body comparison

Frames 195–237 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-194-quiet.blend

Candidate ..\..\route\quiet-attention-194.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 216–237 | 224 | 0.30227 | 0.47806 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 223–228 | 224 | 0.0066413 | 0.045937 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 222–237 | 237 | 158.67 | 139.31 | 15 |
| 4 | change | arm.L.elbow_z | 215–237 | 237 | 2.1535 | 2.4381 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 217–237 | 225 | 5.9721e-08 | 0.14448 | 0.055 |
| 6 | change | arm.L.sleeve_50_area | 221–237 | 231 | 0.21861 | 0.25433 | 0.034977 |
| 7 | change | arm.L.wrist_z | 203–211, 214–237 | 237 | 1.9499 | 2.7393 | 0.05 |
| 8 | step | arm.L.wrist_z | 213–221 | 216 | 0.00060582 | 0.10111 | 0.05 |
| 9 | change | boot.L.sole.world_x | 202–217 | 213 | 0.79502 | 0.72883 | 0.015 |
| 10 | change | boot.L.sole.world_y | 206–215 | 213 | -0.13703 | -0.11424 | 0.015 |
| 11 | change | boot.R.sole.world_x | 202–217 | 213 | -0.8748 | -0.94099 | 0.015 |
| 12 | change | boot.R.sole.world_y | 206–215 | 213 | -0.13957 | -0.11678 | 0.015 |
| 13 | change | rig.Shoulder.L.socket | 217–237 | 225 | 5.9721e-08 | 0.14448 | 0.05 |
| 14 | change | upper.collar.intersects.tunic | 217–237 | 217 | 0 | 1 | 0.5 |
| 15 | new risk | upper.collar.intersects.tunic | 217–237 | 217 | 0 | 1 | 0.5 |
| 16 | step | upper.collar.intersects.tunic | 217 | 217 | 0 | 1 | 0.5 |
| 17 | change | upper.eye.L.center_x | 201–218 | 210 | 0.57169 | 0.655 | 0.04 |
| 18 | change | upper.eye.L.center_y | 206–208 | 206 | 0.78205 | 0.82495 | 0.04 |
| 19 | change | upper.eye.L.center_z | 210–215 | 210 | 1.1635 | 1.1184 | 0.04 |
| 20 | change | upper.eye.L.span_y | 198–204, 214–219 | 200 | 0.50707 | 0.093361 | 0.060848 |
| 21 | step | upper.eye.L.span_y | 198–200, 203–206, 214–215, 218–221 | 215 | -1.4816e-07 | -0.19728 | 0.060848 |
| 22 | change | upper.eye.L.span_z | 201–203, 209–217 | 215 | 0.21921 | 0.26555 | 0.026305 |
| 23 | change | upper.eye.R.center_x | 208–216 | 210 | -0.64245 | -0.57164 | 0.04 |
| 24 | change | upper.eye.R.center_y | 206–208 | 206 | 0.78183 | 0.82495 | 0.04 |
| 25 | change | upper.eye.R.center_z | 210–216 | 215 | 1.1183 | 1.1636 | 0.04 |
| 26 | change | upper.eye.R.span_y | 198–204, 214–219 | 216 | 0.50876 | 0.09338 | 0.061051 |
| 27 | step | upper.eye.R.span_y | 198–200, 203–206, 214–215, 218–221 | 215 | 7.0053e-06 | -0.19728 | 0.061052 |
| 28 | change | upper.eye.R.span_z | 209–215 | 212 | 0.25911 | 0.21813 | 0.031093 |
| 29 | change | upper.scarf.high.center_z | 199–204, 207–210, 213–219, 222–225, 229–231 | 216 | 0.09129 | 0.2411 | 0.04 |
| 30 | step | upper.scarf.high.center_z | 199–200, 204–207, 212–214, 219–221 | 205 | -0.00092181 | -0.052136 | 0.04 |
| 31 | change | upper.scarf.high.intersects.hood | 220–237 | 220 | 0 | 1 | 0.5 |
| 32 | new risk | upper.scarf.high.intersects.hood | 220–237 | 220 | 0 | 1 | 0.5 |
| 33 | step | upper.scarf.high.intersects.hood | 220 | 220 | 0 | 1 | 0.5 |
| 34 | change | upper.scarf.high.span_x | 200–203, 215–218 | 217 | 0.18529 | 0.23665 | 0.022235 |
| 35 | step | upper.scarf.high.span_x | 200–201, 215 | 200 | 4.1859e-05 | 0.027953 | 0.022243 |
| 36 | change | upper.scarf.high.span_z | 199–205, 207–212, 214–220, 222–227, 230–232 | 209 | 0.58675 | 0.81993 | 0.070409 |
| 37 | step | upper.scarf.high.span_z | 199, 206–208, 212–214, 221–223, 227–228 | 207 | 0.00070281 | 0.1437 | 0.070427 |
| 38 | change | upper.scarf.low.center_z | 201–206, 210–213, 216–221, 225–227 | 219 | 0.078763 | 0.18703 | 0.04 |
| 39 | step | upper.scarf.low.span_x | 211 | 211 | 8.1265e-05 | 0.023515 | 0.02 |
| 40 | change | upper.scarf.low.span_x | 212–213 | 212 | 0.16059 | 0.18869 | 0.02 |
| 41 | change | upper.scarf.low.span_z | 202–205, 211–214, 217–220, 226–227 | 212 | 0.43743 | 0.5527 | 0.052491 |
| 42 | step | upper.scarf.low.span_z | 211 | 211 | 0.00011745 | 0.056232 | 0.052478 |
