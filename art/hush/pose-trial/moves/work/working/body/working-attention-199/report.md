# Whole-body comparison

Frames 200–254 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-199.blend

Candidate ..\..\reach-working-attention-199.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 234–254 | 242 | 0.30213 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 211–212 | 211 | 0.0691 | 0.015045 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 213 | 213 | 0.0015056 | 0.065189 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 209–213, 239–254 | 210 | 128.72 | 153.9 | 15 |
| 5 | change | arm.L.elbow_z | 207–210, 212, 214–215, 233–254 | 242 | 2.154 | 2.4532 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 211–213 | 211 | 0.063211 | -0.057273 | 0.05 |
| 7 | step | arm.L.elbow_z | 216, 236 | 216 | -0.022692 | -0.056933 | 0.05 |
| 8 | reversal | arm.L.glove_length | 211 | 211 | 0.076407 | -0.022771 | 0.082812 |
| 9 | change | arm.L.shoulder_offset | 235–254 | 243 | 7.0289e-08 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 245–254 | 251 | 0.21879 | 0.25432 | 0.035007 |
| 11 | change | arm.L.sleeve_80_area | 212 | 212 | 0.17613 | 0.21028 | 0.028181 |
| 12 | step | arm.L.sleeve_80_area | 213 | 213 | -4.0199e-05 | -0.034065 | 0.028181 |
| 13 | change | arm.L.sleeve_80_fallback | 212 | 212 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 213 | 213 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 211 | 211 | 18.276 | -7.3123 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 212 | 212 | 30.881 | 3.6154 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 213 | 213 | 1.5679 | 31.023 | 18 |
| 18 | change | arm.L.wrist_z | 207–215, 232–254 | 242 | 1.9586 | 2.7711 | 0.05 |
| 19 | step | arm.L.wrist_z | 212–213, 216, 232–238 | 236 | 0.010777 | 0.1257 | 0.05 |
| 20 | reversal | arm.L.wrist_z | 240 | 240 | -0.0083512 | 0.042108 | 0.05 |
| 21 | change | arm.R.cuff_glove_radial_offset | 204 | 204 | 0.0073276 | 0.044013 | 0.035 |
| 22 | change | arm.R.elbow_angle_deg | 203–206 | 204 | 172 | 138.19 | 15 |
| 23 | reversal | arm.R.elbow_angle_deg | 203 | 203 | 8.1618 | -11.864 | 15 |
| 24 | change | arm.R.elbow_z | 206–210, 236–238 | 209 | 2.2101 | 2.302 | 0.05 |
| 25 | reversal | arm.R.elbow_z | 235 | 235 | -0.016481 | 0.053553 | 0.05 |
| 26 | step | arm.R.elbow_z | 236 | 236 | 0.051974 | 0.094263 | 0.076974 |
| 27 | change | arm.R.sleeve_80_fallback | 233 | 233 | 0 | 1 | 0.5 |
| 28 | step | arm.R.sleeve_80_fallback | 233 | 233 | 0 | 1 | 0.5 |
| 29 | change | arm.R.wrist_z | 203–211, 227, 234, 240–241 | 208 | 2.2693 | 2.5176 | 0.05 |
| 30 | reversal | arm.R.wrist_z | 203 | 203 | -0.087241 | 0.041943 | 0.05 |
| 31 | step | arm.R.wrist_z | 210–212, 227 | 211 | -0.030112 | -0.11621 | 0.055112 |
| 32 | change | boot.L.sole.ground_z | 235–238 | 237 | 0.052555 | 0.024078 | 0.015 |
| 33 | step | boot.L.sole.ground_z | 235–236 | 235 | -0.0046764 | -0.017989 | 0.015 |
| 34 | change | boot.L.sole.top_z | 235–238 | 237 | 0.131 | 0.10252 | 0.015 |
| 35 | step | boot.L.sole.top_z | 235–236 | 235 | -0.0046764 | -0.017988 | 0.015 |
| 36 | change | boot.L.sole.world_x | 235–237 | 236 | 0.73493 | 0.76174 | 0.015 |
| 37 | step | boot.L.sole.world_x | 235 | 235 | 0.0060129 | 0.021002 | 0.015 |
| 38 | unverified | hips.hem.depth | 221–236 | 221 | unknown | unknown | unknown |
| 39 | change | hips.hem.drop.back | 211 | 211 | 0.46144 | 0.50189 | 0.04 |
| 40 | change | hips.hem.drop.right_front | 208–213 | 210 | 0.37331 | 0.44539 | 0.04 |
| 41 | unverified | hips.hem.min_radius | 221–236 | 221 | unknown | unknown | unknown |
| 42 | unverified | hips.hem.off_center | 221–236 | 221 | unknown | unknown | unknown |
| 43 | unverified | hips.hem.width | 221–236 | 221 | unknown | unknown | unknown |
| 44 | change | leg.L.calf.min_radius | 209–213 | 211 | 0.18539 | 0.23761 | 0.025954 |
| 45 | step | leg.L.calf.min_radius | 213 | 213 | -0.010405 | -0.026254 | 0.024057 |
| 46 | change | leg.R.calf.min_radius | 236–239 | 238 | 0.15053 | 0.21746 | 0.021074 |
| 47 | step | leg.R.calf.min_radius | 236–238 | 238 | 0.044377 | 0.066372 | 0.054914 |
| 48 | change | leg.R.calf.off_center | 238 | 238 | 0.18722 | 0.1338 | 0.05 |
| 49 | change | leg.R.cuff_overlap | 236–237 | 237 | 0.32501 | 0.25941 | 0.04 |
| 50 | step | leg.R.cuff_overlap | 236 | 236 | -0.015883 | -0.046485 | 0.04 |
| 51 | change | rig.Elbow.L.turn_deg | 211, 213, 232–233 | 232 | 0.19503 | 27.989 | 15 |
| 52 | new risk | rig.Elbow.L.turn_deg | 213 | 213 | 18.363 | 36.476 | 35 |
| 53 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 213–214, 223, 232–233, 235–237 | 213 | 550.89 | 1094.3 | 450 |
| 54 | reversal | rig.Elbow.L.turn_deg | 213 | 213 | -2.5073 | 24.884 | 15 |
| 55 | step | rig.Elbow.L.turn_deg | 214, 232 | 232 | -0.25781 | 19.524 | 15 |
| 56 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 229, 235 | 235 | 334.08 | 464.14 | 450 |
| 57 | reversal | rig.Elbow.R.turn_deg | 230 | 230 | 6.7454 | -10.881 | 15 |
| 58 | angular speed (deg/s) | rig.Hand.L.turn_deg | 214, 232–233, 235–239 | 232 | 7.6952 | 919.95 | 450 |
| 59 | reversal | rig.Hand.L.turn_deg | 214 | 214 | -5.674 | 12.606 | 15 |
| 60 | change | rig.Hand.L.turn_deg | 232–233, 235 | 232 | 0.25651 | 30.665 | 15 |
| 61 | step | rig.Hand.L.turn_deg | 232 | 232 | -0.19439 | 21.923 | 15 |
| 62 | reversal | rig.Hand.R.turn_deg | 230 | 230 | 6.3058 | -10.034 | 15 |
| 63 | angular speed (deg/s) | rig.Hand.R.turn_deg | 236 | 236 | 339.99 | 502.82 | 450 |
| 64 | change | rig.Hem.R.socket | 208–213 | 210 | 0.23329 | 0.13093 | 0.05 |
| 65 | change | rig.Pelvis.socket | 210–211, 235–239 | 237 | 0.31284 | 0.20082 | 0.05 |
| 66 | step | rig.Pelvis.socket | 235–236 | 235 | -0.017455 | -0.065374 | 0.05 |
| 67 | change | rig.Satchel.socket | 210–213, 235–237 | 236 | 0.48709 | 0.36169 | 0.05 |
| 68 | step | rig.Satchel.socket | 235–236 | 235 | -0.021293 | -0.080254 | 0.05 |
| 69 | reversal | rig.Satchel.socket | 239 | 239 | -0.040775 | 0.029186 | 0.05 |
| 70 | angular speed (deg/s) | rig.Shin.L.turn_deg | 223 | 223 | 564.72 | 564.72 | 450 |
| 71 | angular speed (deg/s) | rig.Shin.R.turn_deg | 222–223 | 222 | 537.12 | 537.12 | 450 |
| 72 | change | rig.Shoulder.L.socket | 235–254 | 243 | 7.0289e-08 | 0.14448 | 0.05 |
| 73 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 213, 221–223 | 213 | 514.04 | 742.74 | 450 |
| 74 | shared risk | upper.collar.intersects.tunic | 200–224 | 200 | 1 | 1 | 0.5 |
| 75 | change | upper.collar.intersects.tunic | 235–254 | 235 | 0 | 1 | 0.5 |
| 76 | new risk | upper.collar.intersects.tunic | 235–254 | 235 | 0 | 1 | 0.5 |
| 77 | step | upper.collar.intersects.tunic | 235 | 235 | 0 | 1 | 0.5 |
| 78 | change | upper.cuff.R.intersects.hood | 220 | 220 | 1 | 0 | 0.5 |
| 79 | shared risk | upper.cuff.R.intersects.hood | 221 | 221 | 1 | 1 | 0.5 |
| 80 | step | upper.cuff.R.intersects.hood | 221 | 221 | 0 | 1 | 0.5 |
| 81 | change | upper.eye.L.center_x | 204–206, 220, 233, 238 | 220 | 0.51584 | 0.57203 | 0.04 |
| 82 | step | upper.eye.L.center_x | 221 | 221 | -0.014536 | -0.048269 | 0.04 |
| 83 | change | upper.eye.L.center_y | 202–208, 234–242 | 206 | 0.74734 | 0.82498 | 0.04 |
| 84 | change | upper.eye.L.span_y | 207–211, 229–233, 236–238 | 231 | 0.50707 | 0.0936 | 0.060848 |
| 85 | step | upper.eye.L.span_y | 207–212, 229–234, 244 | 233 | -2.2419e-07 | 0.1608 | 0.060848 |
| 86 | change | upper.eye.R.center_x | 202–210, 233, 236–254 | 237 | -0.51235 | -0.61332 | 0.04 |
| 87 | change | upper.eye.R.center_y | 202–208, 234–242 | 206 | 0.74695 | 0.82498 | 0.04 |
| 88 | change | upper.eye.R.span_y | 207–211, 229–233 | 209 | 0.51218 | 0.093377 | 0.061462 |
| 89 | step | upper.eye.R.span_y | 207–212, 229–234, 244 | 233 | -2.2397e-07 | 0.1608 | 0.060848 |
| 90 | change | upper.grip.intersects.hood | 233–237 | 233 | 0 | 1 | 0.5 |
| 91 | new risk | upper.grip.intersects.hood | 233–237 | 233 | 0 | 1 | 0.5 |
| 92 | step | upper.grip.intersects.hood | 233, 238 | 233 | 0 | 1 | 0.5 |
| 93 | change | upper.guard.intersects.hood | 233–237 | 233 | 0 | 1 | 0.5 |
| 94 | new risk | upper.guard.intersects.hood | 233–237 | 233 | 0 | 1 | 0.5 |
| 95 | step | upper.guard.intersects.hood | 233, 238 | 233 | 0 | 1 | 0.5 |
| 96 | change | upper.satchel.intersects.tunic | 237 | 237 | 1 | 0 | 0.5 |
| 97 | step | upper.satchel.intersects.tunic | 237 | 237 | 0 | -1 | 0.5 |
| 98 | change | upper.scarf.high.intersects.hood | 242–254 | 242 | 0 | 1 | 0.5 |
| 99 | new risk | upper.scarf.high.intersects.hood | 242–254 | 242 | 0 | 1 | 0.5 |
| 100 | step | upper.scarf.high.intersects.hood | 242 | 242 | 0 | 1 | 0.5 |
| 101 | change | upper.strap.front.center_x | 209–211, 220, 224, 234–236 | 236 | 0.067805 | 0.1578 | 0.04 |
| 102 | reversal | upper.strap.front.center_x | 212, 234 | 234 | -0.020024 | 0.039713 | 0.04 |
| 103 | step | upper.strap.front.center_x | 220, 223–224 | 220 | 0.050174 | 0.091442 | 0.070174 |
| 104 | change | upper.strap.front.center_y | 209–211, 220, 224 | 210 | 0.56594 | 0.51388 | 0.04 |
| 105 | step | upper.strap.front.center_y | 220 | 220 | 0.046523 | 0.083501 | 0.066523 |
| 106 | change | upper.strap.front.intersects.strap.rear | 210–212, 216–217 | 210 | 0 | 1 | 0.5 |
| 107 | reversal | upper.strap.front.intersects.strap.rear | 212 | 212 | 1 | -1 | 0.5 |
| 108 | step | upper.strap.front.intersects.strap.rear | 213, 218 | 213 | 0 | 1 | 0.5 |
| 109 | change | upper.strap.front.max_edge | 209–213, 219, 236 | 219 | 0.060884 | 0.142 | 0.015221 |
| 110 | reversal | upper.strap.front.max_edge | 212–213, 219–220, 224 | 212 | -0.045212 | 0.058029 | 0.024961 |
| 111 | change | upper.strap.front.span_y | 237 | 237 | 0.94414 | 1.0587 | 0.1133 |
| 112 | change | upper.strap.front.span_z | 237 | 237 | 0.68075 | 0.77424 | 0.08169 |
| 113 | step | upper.strap.front.span_z | 237 | 237 | 0.047305 | 0.094194 | 0.08815 |
| 114 | step | upper.strap.rear.center_x | 234, 236, 244 | 236 | 0.011039 | 0.11789 | 0.04 |
| 115 | reversal | upper.strap.rear.center_x | 235 | 235 | -0.040854 | 0.015053 | 0.04 |
| 116 | change | upper.strap.rear.center_x | 236–237, 240 | 236 | -0.44975 | -0.32625 | 0.04 |
| 117 | change | upper.strap.rear.center_z | 236–237 | 236 | -0.015657 | -0.12114 | 0.04 |
| 118 | step | upper.strap.rear.center_z | 236 | 236 | 0.0025037 | -0.096953 | 0.04 |
| 119 | reversal | upper.strap.rear.center_z | 238 | 238 | -0.065312 | 0.0091969 | 0.04 |
| 120 | reversal | upper.strap.rear.max_edge | 234, 236 | 234 | 0.0092471 | -0.031194 | 0.036442 |
| 121 | change | upper.strap.rear.max_edge | 244–246 | 245 | 0.085753 | 0.048808 | 0.021438 |
| 122 | change | upper.tip.intersects.hood | 233–237 | 233 | 0 | 1 | 0.5 |
| 123 | new risk | upper.tip.intersects.hood | 233–237 | 233 | 0 | 1 | 0.5 |
| 124 | step | upper.tip.intersects.hood | 233, 238 | 233 | 0 | 1 | 0.5 |
