# Whole-body comparison

Frames 157–199 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-156-quiet.blend

Candidate ..\..\route\quiet-attention-156.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 178–199 | 186 | 0.3024 | 0.47843 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 185–189 | 186 | 0.0085088 | 0.045474 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 184–199 | 186 | 157.59 | 138.69 | 15 |
| 4 | change | arm.L.elbow_z | 177–199 | 199 | 2.1271 | 2.406 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 179–199 | 199 | 6.0069e-08 | 0.14448 | 0.055 |
| 6 | change | arm.L.sleeve_50_area | 184–199 | 199 | 0.21836 | 0.25432 | 0.034937 |
| 7 | change | arm.L.wrist_z | 166–173, 176–199 | 199 | 1.9203 | 2.7002 | 0.05 |
| 8 | step | arm.L.wrist_z | 175–184 | 180 | 0.0080194 | 0.10407 | 0.05 |
| 9 | change | boot.L.sole.world_x | 164–179 | 175 | 0.79502 | 0.72883 | 0.015 |
| 10 | change | boot.L.sole.world_y | 168–177 | 175 | -0.13703 | -0.11424 | 0.015 |
| 11 | change | boot.R.sole.world_x | 164–179, 183–184 | 175 | -0.8748 | -0.94099 | 0.015 |
| 12 | step | boot.R.sole.world_x | 180 | 180 | -2.253e-07 | 0.015249 | 0.015 |
| 13 | change | boot.R.sole.world_y | 168–177 | 175 | -0.13957 | -0.11678 | 0.015 |
| 14 | change | rig.Shoulder.L.socket | 179–199 | 199 | 6.0069e-08 | 0.14448 | 0.05 |
| 15 | change | upper.collar.intersects.tunic | 179–199 | 179 | 0 | 1 | 0.5 |
| 16 | new risk | upper.collar.intersects.tunic | 179–199 | 179 | 0 | 1 | 0.5 |
| 17 | step | upper.collar.intersects.tunic | 179 | 179 | 0 | 1 | 0.5 |
| 18 | change | upper.eye.L.center_x | 187–199 | 188 | 0.56478 | 0.61332 | 0.04 |
| 19 | change | upper.eye.L.center_y | 178, 187–189 | 188 | 0.77985 | 0.82349 | 0.04 |
| 20 | change | upper.eye.L.span_y | 160–166, 176–181 | 162 | 0.50707 | 0.093344 | 0.060848 |
| 21 | step | upper.eye.L.span_y | 160–162, 165–168, 176–177, 180–183 | 177 | -5.8923e-09 | -0.19738 | 0.060848 |
| 22 | change | upper.eye.R.center_y | 178, 187–189 | 188 | 0.77961 | 0.82349 | 0.04 |
| 23 | change | upper.eye.R.span_y | 160–166, 176–181 | 162 | 0.50953 | 0.093515 | 0.061143 |
| 24 | step | upper.eye.R.span_y | 160–162, 165–168, 176–177, 180–183 | 177 | 1.6683e-05 | -0.19728 | 0.060927 |
| 25 | change | upper.scarf.high.center_z | 161–166, 169–172, 175–181, 184–187, 191–193 | 178 | 0.1031 | 0.2529 | 0.04 |
| 26 | step | upper.scarf.high.center_z | 161–162, 166–168, 174–176, 181–184 | 182 | -0.0018116 | -0.053143 | 0.04 |
| 27 | change | upper.scarf.high.intersects.hood | 166–167, 180–194 | 166 | 0 | 1 | 0.5 |
| 28 | new risk | upper.scarf.high.intersects.hood | 166–167, 180–194 | 166 | 0 | 1 | 0.5 |
| 29 | step | upper.scarf.high.intersects.hood | 166, 168, 180, 195 | 166 | 0 | 1 | 0.5 |
| 30 | change | upper.scarf.high.span_x | 162–165, 177–181 | 179 | 0.1865 | 0.24244 | 0.02238 |
| 31 | step | upper.scarf.high.span_x | 162–163, 177, 182 | 162 | -3.2077e-07 | 0.027583 | 0.022246 |
| 32 | change | upper.scarf.high.span_z | 161–174, 180–182, 184–189, 192–194 | 171 | 0.55318 | 0.78179 | 0.066381 |
| 33 | step | upper.scarf.high.span_z | 161, 168–170, 174–175, 183–185, 189–190 | 184 | 0.0023608 | 0.14537 | 0.069705 |
| 34 | change | upper.scarf.low.center_z | 163–168, 172–175, 178–183, 187–189 | 181 | 0.082173 | 0.19044 | 0.04 |
| 35 | step | upper.scarf.low.span_x | 173 | 173 | -0.00016212 | 0.024913 | 0.02 |
| 36 | change | upper.scarf.low.span_x | 174–175 | 175 | 0.16081 | 0.19032 | 0.02 |
| 37 | change | upper.scarf.low.span_z | 164–167, 173–175, 179–182, 188–189 | 174 | 0.44255 | 0.53182 | 0.053106 |
| 38 | step | upper.scarf.low.span_z | 173 | 173 | 0.00014835 | 0.056053 | 0.053112 |
