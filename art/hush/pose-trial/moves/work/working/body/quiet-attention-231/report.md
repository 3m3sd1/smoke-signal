# Whole-body comparison

Frames 232–274 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-231-quiet.blend

Candidate ..\..\route\quiet-attention-231.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 253–274 | 261 | 0.30214 | 0.47829 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 259–274 | 261 | 157.61 | 138.7 | 15 |
| 3 | change | arm.L.elbow_z | 252–274 | 274 | 2.1518 | 2.4349 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 254–274 | 262 | 5.9694e-08 | 0.14448 | 0.055 |
| 5 | change | arm.L.sleeve_50_area | 259–274 | 274 | 0.21822 | 0.25432 | 0.034915 |
| 6 | change | arm.L.wrist_z | 240–248, 251–274 | 274 | 1.9545 | 2.7339 | 0.05 |
| 7 | step | arm.L.wrist_z | 250–258 | 254 | 0.00094438 | 0.098824 | 0.05 |
| 8 | change | boot.L.sole.world_x | 239–254 | 250 | 0.79502 | 0.72883 | 0.015 |
| 9 | change | boot.L.sole.world_y | 243–252 | 250 | -0.13703 | -0.11424 | 0.015 |
| 10 | change | boot.R.sole.world_x | 239–254 | 250 | -0.8748 | -0.94099 | 0.015 |
| 11 | change | boot.R.sole.world_y | 243–252 | 250 | -0.13957 | -0.11678 | 0.015 |
| 12 | change | rig.Shoulder.L.socket | 254–274 | 262 | 5.9694e-08 | 0.14448 | 0.05 |
| 13 | change | upper.collar.intersects.tunic | 254–274 | 254 | 0 | 1 | 0.5 |
| 14 | new risk | upper.collar.intersects.tunic | 254–274 | 254 | 0 | 1 | 0.5 |
| 15 | step | upper.collar.intersects.tunic | 254 | 254 | 0 | 1 | 0.5 |
| 16 | change | upper.eye.L.center_y | 244–246, 253 | 245 | 0.77061 | 0.82498 | 0.04 |
| 17 | change | upper.eye.L.span_y | 235–241, 243–249, 251–256, 258–263 | 245 | 0.092308 | 0.54852 | 0.02 |
| 18 | step | upper.eye.L.span_y | 235–237, 240–242, 251–253, 255–258 | 252 | -0.0015052 | -0.19728 | 0.059454 |
| 19 | reversal | upper.eye.L.span_y | 243, 247–249 | 243 | -0.10744 | 0.090335 | 0.060478 |
| 20 | change | upper.eye.L.span_z | 252–253 | 252 | 0.2337 | 0.26555 | 0.028044 |
| 21 | change | upper.eye.R.center_x | 239–244, 254–274 | 262 | -0.53849 | -0.61332 | 0.04 |
| 22 | change | upper.eye.R.center_y | 244–246 | 245 | 0.77049 | 0.82498 | 0.04 |
| 23 | change | upper.eye.R.span_y | 235–241, 243–249, 251–256 | 245 | 0.093855 | 0.54852 | 0.02 |
| 24 | step | upper.eye.R.span_y | 235–237, 240–242, 251–252, 255–258 | 252 | 0.0001995 | -0.19728 | 0.06155 |
| 25 | reversal | upper.eye.R.span_y | 243, 247–249 | 243 | -0.10857 | 0.090335 | 0.061327 |
| 26 | change | upper.scarf.high.center_z | 236–241, 244–247, 250–256, 259–262, 266–268 | 253 | 0.10167 | 0.25147 | 0.04 |
| 27 | step | upper.scarf.high.center_z | 236–237, 241–243, 249–251, 256–259 | 257 | -0.0015247 | -0.052853 | 0.04 |
| 28 | change | upper.scarf.high.intersects.hood | 256–274 | 256 | 0 | 1 | 0.5 |
| 29 | new risk | upper.scarf.high.intersects.hood | 256–274 | 256 | 0 | 1 | 0.5 |
| 30 | step | upper.scarf.high.intersects.hood | 256 | 256 | 0 | 1 | 0.5 |
| 31 | change | upper.scarf.high.span_x | 237–240, 252–255 | 254 | 0.18515 | 0.23468 | 0.022217 |
| 32 | step | upper.scarf.high.span_x | 237 | 237 | -0.00012691 | 0.027043 | 0.02221 |
| 33 | change | upper.scarf.high.span_z | 236–242, 244–249, 255–257, 259–264, 267–269 | 246 | 0.57077 | 0.8019 | 0.068493 |
| 34 | step | upper.scarf.high.span_z | 236, 243–245, 249–250, 258–260, 264–265 | 259 | 0.0027365 | 0.14569 | 0.069338 |
| 35 | change | upper.scarf.low.center_z | 238–243, 247–250, 253–258, 262–264 | 256 | 0.082431 | 0.1907 | 0.04 |
| 36 | step | upper.scarf.low.span_x | 248 | 248 | 1.8292e-05 | 0.024097 | 0.02 |
| 37 | change | upper.scarf.low.span_x | 249–250 | 249 | 0.1611 | 0.18908 | 0.02 |
| 38 | change | upper.scarf.low.span_z | 239–242, 248–250, 254–257, 263–264 | 249 | 0.44032 | 0.53981 | 0.052839 |
| 39 | step | upper.scarf.low.span_z | 248 | 248 | 0.00037398 | 0.055264 | 0.052805 |
