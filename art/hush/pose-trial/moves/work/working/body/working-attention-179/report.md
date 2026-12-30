# Whole-body comparison

Frames 180–234 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-179.blend

Candidate ..\..\reach-working-attention-179.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 214–234 | 222 | 0.3023 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 191–192, 221–223 | 192 | 0.076338 | 0.031175 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 193 | 193 | 0.010488 | 0.063716 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 189–193, 220–234 | 190 | 126.4 | 150.93 | 15 |
| 5 | change | arm.L.elbow_z | 188–190, 192, 194–195, 213–234 | 222 | 2.1699 | 2.4729 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 191–194 | 192 | 0.066219 | -0.032018 | 0.05 |
| 7 | step | arm.L.elbow_z | 196, 216–217 | 196 | -0.023075 | -0.058337 | 0.05 |
| 8 | step | arm.L.glove_length | 193 | 193 | 0.014143 | 0.085395 | 0.084526 |
| 9 | change | arm.L.shoulder_offset | 215–234 | 226 | 6.0069e-08 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 219–234 | 228 | 0.21848 | 0.25427 | 0.034958 |
| 11 | change | arm.L.sleeve_80_area | 192 | 192 | 0.17611 | 0.20817 | 0.028178 |
| 12 | step | arm.L.sleeve_80_area | 193 | 193 | -3.737e-05 | -0.031964 | 0.028178 |
| 13 | change | arm.L.sleeve_80_fallback | 192 | 192 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 193 | 193 | 0 | 1 | 0.5 |
| 15 | change | arm.L.wrist_angle_deg | 192 | 192 | 27.158 | 4.9699 | 18 |
| 16 | step | arm.L.wrist_angle_deg | 193 | 193 | 4.7289 | 28.481 | 18 |
| 17 | change | arm.L.wrist_z | 187–192, 194–195, 213–234 | 222 | 1.9858 | 2.7925 | 0.05 |
| 18 | step | arm.L.wrist_z | 192–193, 196, 213–219 | 216 | 0.0099924 | 0.12863 | 0.05 |
| 19 | change | arm.R.elbow_angle_deg | 183–187 | 185 | 172 | 138.92 | 15 |
| 20 | reversal | arm.R.elbow_angle_deg | 183 | 183 | 18.476 | -5.5614 | 15 |
| 21 | change | arm.R.elbow_z | 188–189, 215–218 | 216 | 1.6934 | 1.7885 | 0.05 |
| 22 | step | arm.R.elbow_z | 207, 216 | 216 | 0.060352 | 0.10117 | 0.085352 |
| 23 | reversal | arm.R.elbow_z | 215 | 215 | -0.01307 | 0.060993 | 0.05 |
| 24 | change | arm.R.sleeve_80_fallback | 213 | 213 | 0 | 1 | 0.5 |
| 25 | step | arm.R.sleeve_80_fallback | 213 | 213 | 0 | 1 | 0.5 |
| 26 | change | arm.R.wrist_z | 183–190, 207, 214, 220–221 | 188 | 2.5159 | 2.6524 | 0.05 |
| 27 | reversal | arm.R.wrist_z | 183 | 183 | -0.0073671 | 0.043605 | 0.05 |
| 28 | step | arm.R.wrist_z | 190–191, 207 | 207 | -0.067224 | -0.12391 | 0.092224 |
| 29 | change | boot.L.sole.ground_z | 215–218 | 216 | 0.082618 | 0.053294 | 0.015 |
| 30 | step | boot.L.sole.ground_z | 215–216 | 215 | -0.0051826 | -0.019631 | 0.015 |
| 31 | change | boot.L.sole.top_z | 215–218 | 216 | 0.16106 | 0.13174 | 0.015 |
| 32 | step | boot.L.sole.top_z | 215–216 | 215 | -0.0051826 | -0.019631 | 0.015 |
| 33 | change | boot.L.sole.world_x | 215–217 | 216 | 0.73434 | 0.76239 | 0.015 |
| 34 | step | boot.L.sole.world_x | 215 | 215 | 0.0066268 | 0.022801 | 0.015 |
| 35 | unverified | hips.hem.depth | 202–208 | 202 | unknown | unknown | unknown |
| 36 | change | hips.hem.drop.right_front | 188–193 | 191 | 0.3521 | 0.42893 | 0.04 |
| 37 | unverified | hips.hem.min_radius | 202–208 | 202 | unknown | unknown | unknown |
| 38 | unverified | hips.hem.off_center | 202–208 | 202 | unknown | unknown | unknown |
| 39 | unverified | hips.hem.width | 202–208 | 202 | unknown | unknown | unknown |
| 40 | change | leg.L.calf.min_radius | 189–192 | 190 | 0.19245 | 0.24075 | 0.026942 |
| 41 | change | leg.R.calf.min_radius | 216–218 | 218 | 0.16284 | 0.23223 | 0.022797 |
| 42 | step | leg.R.calf.min_radius | 216–218 | 217 | 0.030177 | 0.054617 | 0.040177 |
| 43 | change | leg.R.calf.off_center | 218 | 218 | 0.18034 | 0.12286 | 0.05 |
| 44 | change | leg.R.cuff_overlap | 216–217 | 217 | 0.31761 | 0.25941 | 0.04 |
| 45 | step | leg.R.cuff_overlap | 216 | 216 | -0.020358 | -0.053458 | 0.040358 |
| 46 | change | rig.Elbow.L.turn_deg | 191, 212–213, 215 | 212 | 0.23876 | 27.89 | 15 |
| 47 | new risk | rig.Elbow.L.turn_deg | 193 | 193 | 26.445 | 36.955 | 35 |
| 48 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 193–194, 203, 212–213, 215–218 | 193 | 793.35 | 1108.6 | 450 |
| 49 | step | rig.Elbow.L.turn_deg | 193, 212 | 193 | 3.7956 | 27.425 | 15 |
| 50 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 215 | 215 | 334.88 | 462.16 | 450 |
| 51 | angular speed (deg/s) | rig.Hand.L.turn_deg | 194, 212–213, 215–219 | 212 | 7.2492 | 926.35 | 450 |
| 52 | reversal | rig.Hand.L.turn_deg | 194 | 194 | -6.0495 | 14.964 | 15 |
| 53 | change | rig.Hand.L.turn_deg | 212–213, 215 | 212 | 0.24164 | 30.878 | 15 |
| 54 | step | rig.Hand.L.turn_deg | 212 | 212 | -0.16404 | 22.114 | 15 |
| 55 | angular speed (deg/s) | rig.Hand.R.turn_deg | 216 | 216 | 357.54 | 489.29 | 450 |
| 56 | change | rig.Hem.R.socket | 188–193 | 190 | 0.2169 | 0.10569 | 0.05 |
| 57 | change | rig.Pelvis.socket | 215–219 | 217 | 0.31624 | 0.2008 | 0.05 |
| 58 | step | rig.Pelvis.socket | 215–216 | 215 | -0.019402 | -0.069153 | 0.05 |
| 59 | change | rig.Satchel.socket | 190–194, 215–218 | 216 | 0.51987 | 0.38992 | 0.05 |
| 60 | step | rig.Satchel.socket | 215–216 | 215 | -0.020346 | -0.081122 | 0.05 |
| 61 | reversal | rig.Satchel.socket | 219 | 219 | -0.05289 | 0.022219 | 0.05 |
| 62 | angular speed (deg/s) | rig.Shin.L.turn_deg | 203 | 203 | 660.9 | 660.9 | 450 |
| 63 | angular speed (deg/s) | rig.Shin.R.turn_deg | 202–203, 217–218 | 202 | 540.35 | 540.35 | 450 |
| 64 | change | rig.Shoulder.L.socket | 215–234 | 226 | 6.0069e-08 | 0.14448 | 0.05 |
| 65 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 193–194, 201–203 | 193 | 737.62 | 729.04 | 450 |
| 66 | shared risk | upper.collar.intersects.tunic | 180–203 | 180 | 1 | 1 | 0.5 |
| 67 | change | upper.collar.intersects.tunic | 204, 215–234 | 204 | 1 | 0 | 0.5 |
| 68 | step | upper.collar.intersects.tunic | 204, 215 | 204 | 0 | -1 | 0.5 |
| 69 | new risk | upper.collar.intersects.tunic | 215–234 | 215 | 0 | 1 | 0.5 |
| 70 | change | upper.cuff.R.intersects.hood | 200 | 200 | 1 | 0 | 0.5 |
| 71 | change | upper.eye.L.center_x | 183–186, 199–200, 214–221 | 199 | 0.51762 | 0.59181 | 0.04 |
| 72 | step | upper.eye.L.center_x | 201 | 201 | -0.010588 | -0.048531 | 0.04 |
| 73 | change | upper.eye.L.center_y | 182–188, 214–223 | 186 | 0.74723 | 0.82498 | 0.04 |
| 74 | change | upper.eye.L.span_y | 187–191, 209–213 | 189 | 0.50707 | 0.093377 | 0.060848 |
| 75 | step | upper.eye.L.span_y | 187–192, 209–214 | 213 | 1.8555e-07 | 0.1608 | 0.060848 |
| 76 | change | upper.eye.R.center_x | 183–186, 199, 214–215, 219–220 | 184 | -0.67391 | -0.61332 | 0.04 |
| 77 | step | upper.eye.R.center_x | 200 | 200 | -0.013503 | -0.049712 | 0.04 |
| 78 | change | upper.eye.R.center_y | 182–188, 214–223 | 186 | 0.74722 | 0.82498 | 0.04 |
| 79 | change | upper.eye.R.span_y | 187–191, 209–213 | 189 | 0.50778 | 0.093377 | 0.060934 |
| 80 | step | upper.eye.R.span_y | 187–192, 209–214 | 213 | 1.8603e-07 | 0.1608 | 0.060848 |
| 81 | change | upper.grip.intersects.hood | 213–217 | 213 | 0 | 1 | 0.5 |
| 82 | new risk | upper.grip.intersects.hood | 213–217 | 213 | 0 | 1 | 0.5 |
| 83 | step | upper.grip.intersects.hood | 213, 218 | 213 | 0 | 1 | 0.5 |
| 84 | change | upper.guard.intersects.hood | 213–217 | 213 | 0 | 1 | 0.5 |
| 85 | new risk | upper.guard.intersects.hood | 213–217 | 213 | 0 | 1 | 0.5 |
| 86 | step | upper.guard.intersects.hood | 213, 218 | 213 | 0 | 1 | 0.5 |
| 87 | change | upper.satchel.intersects.tunic | 216 | 216 | 1 | 0 | 0.5 |
| 88 | step | upper.satchel.intersects.tunic | 216 | 216 | 0 | -1 | 0.5 |
| 89 | change | upper.scarf.high.intersects.hood | 183–189, 231–234 | 183 | 0 | 1 | 0.5 |
| 90 | new risk | upper.scarf.high.intersects.hood | 183–189, 231–234 | 183 | 0 | 1 | 0.5 |
| 91 | step | upper.scarf.high.intersects.hood | 183, 190, 231 | 183 | 0 | 1 | 0.5 |
| 92 | change | upper.strap.front.center_x | 184, 186–188, 195, 200, 204, 209, 213, 215–216 | 215 | 0.010367 | 0.1074 | 0.04 |
| 93 | reversal | upper.strap.front.center_x | 193–194 | 193 | -0.034261 | 0.01185 | 0.04 |
| 94 | step | upper.strap.front.center_x | 196, 200, 203–204, 215 | 215 | 0.0056897 | 0.089058 | 0.04 |
| 95 | change | upper.strap.front.center_y | 187–190, 200, 204 | 200 | 0.61131 | 0.65843 | 0.04 |
| 96 | reversal | upper.strap.front.center_y | 194 | 194 | 0.029094 | -0.013649 | 0.04 |
| 97 | step | upper.strap.front.center_y | 200 | 200 | 0.028706 | 0.065521 | 0.048706 |
| 98 | change | upper.strap.front.intersects.strap.rear | 191–192, 196, 202 | 191 | 0 | 1 | 0.5 |
| 99 | step | upper.strap.front.intersects.strap.rear | 193, 197, 203 | 193 | 0 | -1 | 0.5 |
| 100 | change | upper.strap.front.max_edge | 183–184, 194, 199 | 199 | 0.060485 | 0.14032 | 0.015121 |
| 101 | step | upper.strap.front.max_edge | 185, 195 | 195 | -0.0071201 | -0.072675 | 0.019972 |
| 102 | reversal | upper.strap.front.max_edge | 194, 199–200, 204 | 199 | -0.0099053 | 0.070462 | 0.017598 |
| 103 | change | upper.strap.rear.center_x | 214, 216, 224 | 216 | -0.40367 | -0.29376 | 0.04 |
| 104 | reversal | upper.strap.rear.center_x | 215 | 215 | -0.037131 | 0.026582 | 0.04 |
| 105 | step | upper.strap.rear.center_x | 216 | 216 | 0.036897 | 0.14002 | 0.056897 |
| 106 | step | upper.strap.rear.center_y | 216 | 216 | 0.0061037 | 0.043757 | 0.04 |
| 107 | change | upper.strap.rear.center_z | 216 | 216 | -0.041003 | -0.12935 | 0.04 |
| 108 | step | upper.strap.rear.center_z | 216 | 216 | -0.026512 | -0.09031 | 0.046512 |
| 109 | change | upper.strap.rear.max_edge | 224–225 | 224 | 0.089811 | 0.034139 | 0.022453 |
| 110 | step | upper.strap.rear.max_edge | 224 | 224 | -0.0031326 | -0.043007 | 0.023236 |
| 111 | change | upper.tip.intersects.hood | 213–217 | 213 | 0 | 1 | 0.5 |
| 112 | new risk | upper.tip.intersects.hood | 213–217 | 213 | 0 | 1 | 0.5 |
| 113 | step | upper.tip.intersects.hood | 213, 218 | 213 | 0 | 1 | 0.5 |
