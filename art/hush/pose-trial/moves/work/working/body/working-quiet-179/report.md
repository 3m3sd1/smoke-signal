# Whole-body comparison

Frames 180–234 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-179.blend

Candidate ..\..\reach-working-quiet-179.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 214–234 | 222 | 0.47799 | 0.3023 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 191–192, 221–223 | 192 | 0.031175 | 0.076338 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 189–193, 220–234 | 190 | 150.93 | 126.4 | 15 |
| 4 | change | arm.L.elbow_z | 188–190, 192, 194–195, 213–234 | 222 | 2.4729 | 2.1699 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 191–194 | 192 | -0.032018 | 0.066219 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 215–234 | 226 | 0.14448 | 6.0069e-08 | 0.055 |
| 7 | step | arm.L.sleeve_80_area | 192 | 192 | 0.00027026 | -0.043026 | 0.033307 |
| 8 | change | arm.L.sleeve_80_fallback | 192 | 192 | 0 | 1 | 0.5 |
| 9 | step | arm.L.sleeve_80_fallback | 192 | 192 | 0 | 1 | 0.5 |
| 10 | change | arm.L.wrist_angle_deg | 192 | 192 | 4.9699 | 27.158 | 18 |
| 11 | change | arm.L.wrist_z | 187–192, 194–195, 213–234 | 222 | 2.7925 | 1.9858 | 0.05 |
| 12 | step | arm.L.wrist_z | 194 | 194 | -0.025389 | -0.056583 | 0.050389 |
| 13 | change | arm.R.elbow_angle_deg | 183–187 | 185 | 138.92 | 172 | 15 |
| 14 | angular speed (deg/s) | arm.R.elbow_angle_deg | 183, 217 | 183 | 166.84 | 554.27 | 450 |
| 15 | reversal | arm.R.elbow_angle_deg | 183 | 183 | -5.5614 | 18.476 | 15 |
| 16 | change | arm.R.elbow_z | 188–189, 215–218 | 216 | 1.7885 | 1.6934 | 0.05 |
| 17 | reversal | arm.R.elbow_z | 215 | 215 | 0.060993 | -0.01307 | 0.05 |
| 18 | step | arm.R.elbow_z | 218–219 | 219 | 0.039099 | 0.071025 | 0.064099 |
| 19 | change | arm.R.sleeve_80_fallback | 213 | 213 | 1 | 0 | 0.5 |
| 20 | step | arm.R.sleeve_80_fallback | 214 | 214 | 0 | 1 | 0.5 |
| 21 | change | arm.R.wrist_z | 183–190, 207, 214, 220–221 | 188 | 2.6524 | 2.5159 | 0.05 |
| 22 | reversal | arm.R.wrist_z | 183 | 183 | 0.043605 | -0.0073671 | 0.05 |
| 23 | step | arm.R.wrist_z | 208–209, 218 | 218 | 0.025882 | 0.060555 | 0.050882 |
| 24 | change | boot.L.sole.ground_z | 215–218 | 216 | 0.053294 | 0.082618 | 0.015 |
| 25 | step | boot.L.sole.ground_z | 218–219 | 219 | -0.0053641 | -0.019728 | 0.015 |
| 26 | change | boot.L.sole.top_z | 215–218 | 216 | 0.13174 | 0.16106 | 0.015 |
| 27 | step | boot.L.sole.top_z | 218–219 | 219 | -0.0053642 | -0.019728 | 0.015 |
| 28 | change | boot.L.sole.world_x | 215–217 | 216 | 0.76239 | 0.73434 | 0.015 |
| 29 | step | boot.L.sole.world_x | 218 | 218 | 0.010126 | 0.02059 | 0.017626 |
| 30 | unverified | hips.hem.depth | 202–208 | 202 | unknown | unknown | unknown |
| 31 | change | hips.hem.drop.right_front | 188–193 | 191 | 0.42893 | 0.3521 | 0.04 |
| 32 | unverified | hips.hem.min_radius | 202–208 | 202 | unknown | unknown | unknown |
| 33 | unverified | hips.hem.off_center | 202–208 | 202 | unknown | unknown | unknown |
| 34 | unverified | hips.hem.width | 202–208 | 202 | unknown | unknown | unknown |
| 35 | change | leg.L.calf.min_radius | 189–192 | 190 | 0.24075 | 0.19245 | 0.033705 |
| 36 | change | leg.R.calf.min_radius | 216–218 | 218 | 0.23223 | 0.16284 | 0.032512 |
| 37 | step | leg.R.calf.min_radius | 219 | 219 | 0.030631 | 0.068907 | 0.049031 |
| 38 | change | leg.R.calf.off_center | 218 | 218 | 0.12286 | 0.18034 | 0.05 |
| 39 | change | leg.R.cuff_overlap | 216–217 | 217 | 0.25941 | 0.31761 | 0.04 |
| 40 | step | leg.R.cuff_overlap | 218 | 218 | -1.1625e-07 | -0.058202 | 0.04 |
| 41 | change | rig.Elbow.L.turn_deg | 191, 212–213, 215 | 212 | 27.89 | 0.23876 | 15 |
| 42 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 191–193, 203 | 193 | 1108.6 | 793.35 | 450 |
| 43 | step | rig.Elbow.L.turn_deg | 191 | 191 | 2.5491 | 17.683 | 15 |
| 44 | reversal | rig.Hand.L.turn_deg | 194 | 194 | 14.964 | -6.0495 | 15 |
| 45 | change | rig.Hand.L.turn_deg | 212–213, 215 | 212 | 30.878 | 0.24164 | 15 |
| 46 | angular speed (deg/s) | rig.Hand.R.turn_deg | 217 | 217 | 393.83 | 450.91 | 450 |
| 47 | change | rig.Hem.R.socket | 188–193 | 190 | 0.10569 | 0.2169 | 0.05 |
| 48 | change | rig.Pelvis.socket | 215–219 | 217 | 0.2008 | 0.31624 | 0.05 |
| 49 | step | rig.Pelvis.socket | 219–220 | 219 | -0.058012 | -0.098032 | 0.083012 |
| 50 | change | rig.Satchel.socket | 190–194, 215–218 | 216 | 0.38992 | 0.51987 | 0.05 |
| 51 | step | rig.Satchel.socket | 218 | 218 | -0.052719 | -0.12673 | 0.077719 |
| 52 | reversal | rig.Satchel.socket | 219 | 219 | 0.022219 | -0.05289 | 0.05 |
| 53 | angular speed (deg/s) | rig.Shin.L.turn_deg | 203 | 203 | 660.9 | 660.9 | 450 |
| 54 | angular speed (deg/s) | rig.Shin.R.turn_deg | 202–203, 218–219 | 202 | 540.35 | 540.35 | 450 |
| 55 | change | rig.Shoulder.L.socket | 215–234 | 226 | 0.14448 | 6.0069e-08 | 0.05 |
| 56 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 191–193, 202–204 | 193 | 729.04 | 737.62 | 450 |
| 57 | shared risk | upper.collar.intersects.tunic | 180–203 | 180 | 1 | 1 | 0.5 |
| 58 | change | upper.collar.intersects.tunic | 204, 215–234 | 204 | 0 | 1 | 0.5 |
| 59 | new risk | upper.collar.intersects.tunic | 204 | 204 | 0 | 1 | 0.5 |
| 60 | step | upper.collar.intersects.tunic | 205 | 205 | 0 | -1 | 0.5 |
| 61 | change | upper.cuff.R.intersects.hood | 200 | 200 | 0 | 1 | 0.5 |
| 62 | new risk | upper.cuff.R.intersects.hood | 200 | 200 | 0 | 1 | 0.5 |
| 63 | step | upper.cuff.R.intersects.hood | 200–201 | 200 | 0 | 1 | 0.5 |
| 64 | change | upper.eye.L.center_x | 183–186, 199–200, 214–221 | 199 | 0.59181 | 0.51762 | 0.04 |
| 65 | step | upper.eye.L.center_x | 199 | 199 | -0.03377 | -0.074182 | 0.05377 |
| 66 | change | upper.eye.L.center_y | 182–188, 214–223 | 186 | 0.82498 | 0.74723 | 0.04 |
| 67 | change | upper.eye.L.span_y | 187–191, 209–213 | 189 | 0.093377 | 0.50707 | 0.02 |
| 68 | change | upper.eye.R.center_x | 183–186, 199, 214–215, 219–220 | 184 | -0.61332 | -0.67391 | 0.04 |
| 69 | change | upper.eye.R.center_y | 182–188, 214–223 | 186 | 0.82498 | 0.74722 | 0.04 |
| 70 | change | upper.eye.R.span_y | 187–191, 209–213 | 189 | 0.093377 | 0.50778 | 0.02 |
| 71 | change | upper.eye.R.span_z | 184–185, 215–216 | 215 | 0.23708 | 0.26749 | 0.02845 |
| 72 | change | upper.grip.intersects.hood | 213–217 | 213 | 1 | 0 | 0.5 |
| 73 | change | upper.guard.intersects.hood | 213–217 | 213 | 1 | 0 | 0.5 |
| 74 | change | upper.satchel.intersects.tunic | 216 | 216 | 0 | 1 | 0.5 |
| 75 | step | upper.satchel.intersects.tunic | 217 | 217 | 0 | -1 | 0.5 |
| 76 | change | upper.scarf.high.intersects.hood | 183–189, 231–234 | 183 | 1 | 0 | 0.5 |
| 77 | change | upper.strap.front.center_x | 184, 186–188, 195, 200, 204, 209, 213, 215–216 | 215 | 0.1074 | 0.010367 | 0.04 |
| 78 | reversal | upper.strap.front.center_x | 193–194 | 193 | 0.01185 | -0.034261 | 0.04 |
| 79 | step | upper.strap.front.center_x | 201, 205–206, 216–217 | 216 | 0.047488 | 0.095827 | 0.067488 |
| 80 | change | upper.strap.front.center_y | 187–190, 200, 204 | 200 | 0.65843 | 0.61131 | 0.04 |
| 81 | reversal | upper.strap.front.center_y | 194 | 194 | -0.013649 | 0.029094 | 0.04 |
| 82 | step | upper.strap.front.center_y | 201, 205 | 201 | 0.016557 | 0.065504 | 0.04 |
| 83 | change | upper.strap.front.intersects.strap.rear | 191–192, 196, 202 | 191 | 1 | 0 | 0.5 |
| 84 | step | upper.strap.front.intersects.strap.rear | 191, 196, 202 | 191 | 0 | -1 | 0.5 |
| 85 | change | upper.strap.front.max_edge | 183–184, 194, 199 | 184 | 0.033954 | 0.10911 | 0.015 |
| 86 | step | upper.strap.front.max_edge | 183, 193 | 183 | -2.9418e-05 | 0.062429 | 0.015 |
| 87 | reversal | upper.strap.front.max_edge | 194, 199–200, 204 | 200 | -0.020903 | 0.070339 | 0.03508 |
| 88 | change | upper.strap.rear.center_x | 214, 216, 224 | 216 | -0.29376 | -0.40367 | 0.04 |
| 89 | reversal | upper.strap.rear.center_x | 215 | 215 | 0.026582 | -0.037131 | 0.04 |
| 90 | step | upper.strap.rear.center_x | 217 | 217 | 0.046138 | 0.12307 | 0.066138 |
| 91 | change | upper.strap.rear.center_z | 216 | 216 | -0.12935 | -0.041003 | 0.04 |
| 92 | step | upper.strap.rear.center_z | 217 | 217 | -0.038072 | -0.097306 | 0.058072 |
| 93 | step | upper.strap.rear.max_edge | 218, 226 | 226 | -0.0004582 | -0.044362 | 0.015 |
| 94 | change | upper.strap.rear.max_edge | 224–225 | 224 | 0.034139 | 0.089811 | 0.015 |
| 95 | change | upper.tip.intersects.hood | 213–217 | 213 | 1 | 0 | 0.5 |
