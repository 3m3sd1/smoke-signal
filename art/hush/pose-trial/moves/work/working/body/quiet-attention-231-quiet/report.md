# Whole-body comparison

Frames 232–274 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-231.blend

Candidate ..\..\route\quiet-attention-231-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 253–274 | 261 | 0.47829 | 0.30214 | 0.057395 |
| 2 | change | arm.L.elbow_angle_deg | 259–274 | 261 | 138.7 | 157.61 | 15 |
| 3 | change | arm.L.elbow_z | 252–274 | 274 | 2.4349 | 2.1518 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 254–274 | 262 | 0.14448 | 5.9694e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 240–248, 251–274 | 274 | 2.7339 | 1.9545 | 0.05 |
| 6 | change | boot.L.sole.world_x | 239–254 | 250 | 0.72883 | 0.79502 | 0.015 |
| 7 | change | boot.L.sole.world_y | 243–252 | 250 | -0.11424 | -0.13703 | 0.015 |
| 8 | change | boot.R.sole.world_x | 239–254 | 250 | -0.94099 | -0.8748 | 0.015 |
| 9 | change | boot.R.sole.world_y | 243–252 | 250 | -0.11678 | -0.13957 | 0.015 |
| 10 | change | rig.Shoulder.L.socket | 254–274 | 262 | 0.14448 | 5.9694e-08 | 0.05 |
| 11 | change | upper.collar.intersects.tunic | 254–274 | 254 | 1 | 0 | 0.5 |
| 12 | change | upper.eye.L.center_y | 244–246, 253 | 245 | 0.82498 | 0.77061 | 0.04 |
| 13 | change | upper.eye.L.span_y | 235–241, 243–249, 251–256 | 237 | 0.093267 | 0.50475 | 0.02 |
| 14 | reversal | upper.eye.L.span_y | 243, 247–249 | 243 | 0.090335 | -0.10744 | 0.065743 |
| 15 | step | upper.eye.L.span_y | 244–245, 250 | 244 | 0.00070971 | -0.19891 | 0.065829 |
| 16 | change | upper.eye.R.center_x | 239–244, 254–274 | 262 | -0.61332 | -0.53849 | 0.04 |
| 17 | change | upper.eye.R.center_y | 244–246 | 245 | 0.82498 | 0.77049 | 0.04 |
| 18 | change | upper.eye.R.span_y | 235–241, 243–249, 251–256 | 254 | 0.093377 | 0.51328 | 0.02 |
| 19 | reversal | upper.eye.R.span_y | 243, 247–249 | 243 | 0.090335 | -0.10857 | 0.065743 |
| 20 | step | upper.eye.R.span_y | 244–245, 250 | 244 | 0.00070971 | -0.20169 | 0.065829 |
| 21 | change | upper.eye.R.span_z | 247 | 247 | 0.2183 | 0.24539 | 0.026196 |
| 22 | change | upper.scarf.high.center_z | 236–241, 244–247, 250–256, 259–262, 266–268 | 253 | 0.25147 | 0.10167 | 0.04 |
| 23 | change | upper.scarf.high.intersects.hood | 256–274 | 256 | 1 | 0 | 0.5 |
| 24 | change | upper.scarf.high.span_x | 238–240, 252–255 | 254 | 0.23468 | 0.18515 | 0.028162 |
| 25 | change | upper.scarf.high.span_z | 236–243, 245–249, 251, 254–258, 260–263, 266–269 | 246 | 0.8019 | 0.57077 | 0.096228 |
| 26 | change | upper.scarf.low.center_z | 238–243, 247–250, 253–258, 262–264 | 256 | 0.1907 | 0.082431 | 0.04 |
| 27 | change | upper.scarf.low.span_x | 249–250 | 249 | 0.18908 | 0.1611 | 0.02269 |
| 28 | change | upper.scarf.low.span_z | 239–242, 248–250, 254–257, 263–264 | 249 | 0.53981 | 0.44032 | 0.064777 |
