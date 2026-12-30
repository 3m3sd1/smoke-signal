# Whole-body comparison

Frames 200–254 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-199.blend

Candidate ..\..\reach-working-quiet-199.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 212, 234–254 | 242 | 0.47799 | 0.30213 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 211–212 | 211 | 0.015045 | 0.0691 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 211 | 211 | 0.0081527 | 0.044452 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 209–213, 239–254 | 210 | 153.9 | 128.72 | 15 |
| 5 | change | arm.L.elbow_z | 207–210, 212, 214–215, 233–254 | 242 | 2.4532 | 2.154 | 0.05 |
| 6 | step | arm.L.elbow_z | 209, 214 | 214 | -0.022202 | -0.06531 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 211–213 | 211 | -0.057273 | 0.063211 | 0.05 |
| 8 | reversal | arm.L.glove_length | 211 | 211 | -0.022771 | 0.076407 | 0.078423 |
| 9 | change | arm.L.shoulder_offset | 235–254 | 243 | 0.14448 | 7.0289e-08 | 0.055 |
| 10 | change | arm.L.sleeve_80_area | 212 | 212 | 0.21028 | 0.17613 | 0.033645 |
| 11 | step | arm.L.sleeve_80_area | 212 | 212 | 0.0012006 | -0.050939 | 0.033645 |
| 12 | step | arm.L.sleeve_80_aspect | 212 | 212 | 0.01028 | -0.19765 | 0.19584 |
| 13 | change | arm.L.sleeve_80_fallback | 212 | 212 | 0 | 1 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 212 | 212 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 211 | 211 | -7.3123 | 18.276 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 212 | 212 | 3.6154 | 30.881 | 18 |
| 17 | change | arm.L.wrist_z | 207–215, 232–254 | 242 | 2.7711 | 1.9586 | 0.05 |
| 18 | step | arm.L.wrist_z | 208 | 208 | -0.0059848 | -0.054535 | 0.05 |
| 19 | reversal | arm.L.wrist_z | 240 | 240 | 0.042108 | -0.0083512 | 0.05 |
| 20 | change | arm.R.cuff_glove_radial_offset | 204 | 204 | 0.044013 | 0.0073276 | 0.035 |
| 21 | change | arm.R.elbow_angle_deg | 203–206 | 204 | 138.19 | 172 | 15 |
| 22 | reversal | arm.R.elbow_angle_deg | 203 | 203 | -11.864 | 8.1618 | 15 |
| 23 | change | arm.R.elbow_z | 206–210, 236–238 | 209 | 2.302 | 2.2101 | 0.05 |
| 24 | step | arm.R.elbow_z | 228, 239 | 239 | 0.044849 | 0.075646 | 0.069849 |
| 25 | reversal | arm.R.elbow_z | 235 | 235 | 0.053553 | -0.016481 | 0.05 |
| 26 | change | arm.R.sleeve_80_fallback | 233 | 233 | 1 | 0 | 0.5 |
| 27 | step | arm.R.sleeve_80_fallback | 234 | 234 | 0 | 1 | 0.5 |
| 28 | change | arm.R.wrist_z | 203–211, 227, 234, 240–241 | 208 | 2.5176 | 2.2693 | 0.05 |
| 29 | reversal | arm.R.wrist_z | 203 | 203 | 0.041943 | -0.087241 | 0.05 |
| 30 | step | arm.R.wrist_z | 228, 238 | 228 | -0.065749 | -0.099746 | 0.090749 |
| 31 | change | boot.L.sole.ground_z | 235–238 | 237 | 0.024078 | 0.052555 | 0.015 |
| 32 | step | boot.L.sole.ground_z | 239 | 239 | -0.002686 | -0.021411 | 0.015 |
| 33 | change | boot.L.sole.top_z | 235–238 | 237 | 0.10252 | 0.131 | 0.015 |
| 34 | step | boot.L.sole.top_z | 239 | 239 | -0.002686 | -0.021411 | 0.015 |
| 35 | change | boot.L.sole.world_x | 235–237 | 236 | 0.76174 | 0.73493 | 0.015 |
| 36 | step | boot.L.sole.world_x | 238 | 238 | 0.011318 | 0.020959 | 0.018818 |
| 37 | unverified | hips.hem.depth | 221–236 | 221 | unknown | unknown | unknown |
| 38 | change | hips.hem.drop.back | 211 | 211 | 0.50189 | 0.46144 | 0.04 |
| 39 | change | hips.hem.drop.right_front | 208–213 | 210 | 0.44539 | 0.37331 | 0.04 |
| 40 | unverified | hips.hem.min_radius | 221–236 | 221 | unknown | unknown | unknown |
| 41 | unverified | hips.hem.off_center | 221–236 | 221 | unknown | unknown | unknown |
| 42 | unverified | hips.hem.width | 221–236 | 221 | unknown | unknown | unknown |
| 43 | change | leg.L.calf.min_radius | 210–212 | 211 | 0.23761 | 0.18539 | 0.033265 |
| 44 | change | leg.R.calf.min_radius | 236–239 | 238 | 0.21746 | 0.15053 | 0.030445 |
| 45 | step | leg.R.calf.min_radius | 239 | 239 | 0.036301 | 0.066337 | 0.054065 |
| 46 | change | leg.R.calf.off_center | 238 | 238 | 0.1338 | 0.18722 | 0.05 |
| 47 | change | leg.R.cuff_overlap | 236–237 | 237 | 0.25941 | 0.32501 | 0.04 |
| 48 | step | leg.R.cuff_overlap | 238 | 238 | 1.0867e-07 | -0.065603 | 0.04 |
| 49 | change | rig.Elbow.L.turn_deg | 211, 213, 232–233 | 232 | 27.989 | 0.19503 | 15 |
| 50 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 211–213, 223 | 211 | 250.39 | 890.64 | 450 |
| 51 | step | rig.Elbow.L.turn_deg | 211 | 211 | 3.2964 | 22.97 | 15 |
| 52 | reversal | rig.Elbow.L.turn_deg | 213 | 213 | 24.884 | -2.5073 | 15 |
| 53 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 230 | 230 | 135.35 | 471.82 | 450 |
| 54 | reversal | rig.Elbow.R.turn_deg | 230 | 230 | -10.881 | 6.7454 | 15 |
| 55 | angular speed (deg/s) | rig.Hand.L.turn_deg | 212 | 212 | 60.432 | 459.63 | 450 |
| 56 | reversal | rig.Hand.L.turn_deg | 214 | 214 | 12.606 | -5.674 | 15 |
| 57 | change | rig.Hand.L.turn_deg | 232–233, 235 | 232 | 30.665 | 0.25651 | 15 |
| 58 | angular speed (deg/s) | rig.Hand.R.turn_deg | 230, 237 | 237 | 412.22 | 454.23 | 450 |
| 59 | reversal | rig.Hand.R.turn_deg | 230 | 230 | -10.034 | 6.3058 | 15 |
| 60 | change | rig.Hem.R.socket | 208–213 | 210 | 0.13093 | 0.23329 | 0.05 |
| 61 | change | rig.Pelvis.socket | 210–211, 235–239 | 237 | 0.20082 | 0.31284 | 0.05 |
| 62 | step | rig.Pelvis.socket | 239–240 | 239 | -0.054312 | -0.09472 | 0.079312 |
| 63 | change | rig.Satchel.socket | 210–213, 235–237 | 236 | 0.36169 | 0.48709 | 0.05 |
| 64 | step | rig.Satchel.socket | 238 | 238 | -0.0408 | -0.11941 | 0.0658 |
| 65 | reversal | rig.Satchel.socket | 239 | 239 | 0.029186 | -0.040775 | 0.05 |
| 66 | angular speed (deg/s) | rig.Shin.L.turn_deg | 223 | 223 | 564.72 | 564.72 | 450 |
| 67 | angular speed (deg/s) | rig.Shin.R.turn_deg | 222–223 | 222 | 537.12 | 537.12 | 450 |
| 68 | change | rig.Shoulder.L.socket | 235–254 | 243 | 0.14448 | 7.0289e-08 | 0.05 |
| 69 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 211–213, 222–224 | 223 | 718.47 | 665.09 | 450 |
| 70 | shared risk | upper.collar.intersects.tunic | 200–224 | 200 | 1 | 1 | 0.5 |
| 71 | change | upper.collar.intersects.tunic | 235–254 | 235 | 1 | 0 | 0.5 |
| 72 | change | upper.cuff.R.intersects.hood | 220 | 220 | 0 | 1 | 0.5 |
| 73 | new risk | upper.cuff.R.intersects.hood | 220 | 220 | 0 | 1 | 0.5 |
| 74 | step | upper.cuff.R.intersects.hood | 220 | 220 | 0 | 1 | 0.5 |
| 75 | shared risk | upper.cuff.R.intersects.hood | 221 | 221 | 1 | 1 | 0.5 |
| 76 | change | upper.eye.L.center_x | 204–206, 220, 233, 238 | 220 | 0.57203 | 0.51584 | 0.04 |
| 77 | step | upper.eye.L.center_x | 220 | 220 | -0.030025 | -0.056186 | 0.050025 |
| 78 | change | upper.eye.L.center_y | 202–208, 234–242 | 206 | 0.82498 | 0.74734 | 0.04 |
| 79 | change | upper.eye.L.span_y | 207–211, 229–233, 237 | 231 | 0.0936 | 0.50707 | 0.02 |
| 80 | change | upper.eye.R.center_x | 202–210, 233, 236–254 | 237 | -0.61332 | -0.51235 | 0.04 |
| 81 | step | upper.eye.R.center_x | 235–236 | 235 | -0.00074051 | 0.054079 | 0.04 |
| 82 | change | upper.eye.R.center_y | 202–208, 234–242 | 206 | 0.82498 | 0.74695 | 0.04 |
| 83 | change | upper.eye.R.span_y | 207–211, 229–233 | 209 | 0.093377 | 0.51218 | 0.02 |
| 84 | change | upper.grip.intersects.hood | 233–237 | 233 | 1 | 0 | 0.5 |
| 85 | change | upper.guard.intersects.hood | 233–237 | 233 | 1 | 0 | 0.5 |
| 86 | change | upper.satchel.intersects.tunic | 237 | 237 | 0 | 1 | 0.5 |
| 87 | step | upper.satchel.intersects.tunic | 238 | 238 | 0 | -1 | 0.5 |
| 88 | change | upper.scarf.high.intersects.hood | 242–254 | 242 | 1 | 0 | 0.5 |
| 89 | change | upper.strap.front.center_x | 209–211, 220, 224, 234–236 | 236 | 0.1578 | 0.067805 | 0.04 |
| 90 | step | upper.strap.front.center_x | 209, 221, 225–226, 237 | 237 | -0.00024678 | 0.091068 | 0.04 |
| 91 | reversal | upper.strap.front.center_x | 212, 234 | 234 | 0.039713 | -0.020024 | 0.04 |
| 92 | change | upper.strap.front.center_y | 209–211, 220, 224 | 210 | 0.51388 | 0.56594 | 0.04 |
| 93 | step | upper.strap.front.center_y | 221, 225 | 221 | 0.021437 | 0.068721 | 0.041437 |
| 94 | change | upper.strap.front.intersects.strap.rear | 210–212, 216–217 | 210 | 1 | 0 | 0.5 |
| 95 | step | upper.strap.front.intersects.strap.rear | 210, 216 | 210 | 0 | -1 | 0.5 |
| 96 | reversal | upper.strap.front.intersects.strap.rear | 212 | 212 | -1 | 1 | 0.5 |
| 97 | change | upper.strap.front.max_edge | 209–213, 219, 223, 236 | 210 | 0.034143 | 0.10176 | 0.015 |
| 98 | step | upper.strap.front.max_edge | 209, 237 | 209 | 0.0012862 | 0.06539 | 0.015 |
| 99 | reversal | upper.strap.front.max_edge | 212–213, 220, 224 | 212 | 0.058029 | -0.045212 | 0.022923 |
| 100 | change | upper.strap.front.span_z | 237 | 237 | 0.77424 | 0.68075 | 0.092909 |
| 101 | reversal | upper.strap.rear.center_x | 235 | 235 | 0.015053 | -0.040854 | 0.04 |
| 102 | change | upper.strap.rear.center_x | 236–237, 240 | 236 | -0.32625 | -0.44975 | 0.04 |
| 103 | step | upper.strap.rear.center_x | 237–238 | 238 | 0.004146 | 0.075689 | 0.04 |
| 104 | change | upper.strap.rear.center_z | 236–237 | 236 | -0.12114 | -0.015657 | 0.04 |
| 105 | step | upper.strap.rear.center_z | 237 | 237 | -0.049919 | -0.08752 | 0.069919 |
| 106 | reversal | upper.strap.rear.center_z | 238 | 238 | 0.0091969 | -0.065312 | 0.04 |
| 107 | change | upper.strap.rear.max_edge | 234, 236, 244–246 | 245 | 0.048808 | 0.085753 | 0.015 |
| 108 | reversal | upper.strap.rear.max_edge | 234, 236, 244 | 234 | -0.031194 | 0.0092471 | 0.036031 |
| 109 | step | upper.strap.rear.max_edge | 235, 246 | 235 | -0.0053658 | -0.044642 | 0.028233 |
| 110 | change | upper.tip.intersects.hood | 233–237 | 233 | 1 | 0 | 0.5 |
