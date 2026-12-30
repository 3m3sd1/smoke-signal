# Whole-body comparison

Frames 259–313 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-258.blend

Candidate ..\..\reach-working-attention-258.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 293–313 | 301 | 0.30228 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 270–271 | 270 | 0.09242 | 0.018234 | 0.035 |
| 3 | reversal | arm.L.cuff_glove_radial_offset | 272 | 272 | -0.003812 | 0.061709 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 268–272, 299–313 | 269 | 131.13 | 159.34 | 15 |
| 5 | reversal | arm.L.elbow_angle_deg | 268 | 268 | -13.665 | 2.4073 | 15 |
| 6 | angular speed (deg/s) | arm.L.elbow_angle_deg | 270 | 270 | 249.48 | 470.26 | 450 |
| 7 | change | arm.L.elbow_z | 267–269, 272–274, 292–313 | 301 | 2.0957 | 2.3826 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 270, 272 | 270 | 0.074115 | -0.055235 | 0.05 |
| 9 | step | arm.L.elbow_z | 275 | 275 | -0.023147 | -0.05862 | 0.05 |
| 10 | change | arm.L.glove_length | 270 | 270 | 0.84752 | 0.75952 | 0.084752 |
| 11 | reversal | arm.L.glove_length | 270 | 270 | 0.08799 | -0.025128 | 0.084752 |
| 12 | change | arm.L.shoulder_offset | 294–313 | 302 | 2.0489e-08 | 0.14448 | 0.055 |
| 13 | change | arm.L.sleeve_50_area | 300–313 | 308 | 0.21869 | 0.25431 | 0.03499 |
| 14 | change | arm.L.sleeve_80_area | 271 | 271 | 0.17614 | 0.2115 | 0.028182 |
| 15 | step | arm.L.sleeve_80_area | 272 | 272 | -4.2807e-05 | -0.035276 | 0.028182 |
| 16 | change | arm.L.sleeve_80_fallback | 271 | 271 | 1 | 0 | 0.5 |
| 17 | step | arm.L.sleeve_80_fallback | 272 | 272 | 0 | 1 | 0.5 |
| 18 | change | arm.L.wrist_angle_deg | 270–271 | 270 | 32.642 | 7.3572 | 18 |
| 19 | reversal | arm.L.wrist_angle_deg | 270 | 270 | 29.144 | -9.2581 | 18 |
| 20 | step | arm.L.wrist_angle_deg | 272, 282 | 272 | 0.028708 | 27.98 | 18 |
| 21 | change | arm.L.wrist_z | 266–274, 291–313 | 301 | 1.8881 | 2.6858 | 0.05 |
| 22 | step | arm.L.wrist_z | 271–272, 275, 291–296 | 295 | 0.0030754 | 0.11237 | 0.05 |
| 23 | reversal | arm.L.wrist_z | 297–299 | 297 | -0.011649 | 0.057215 | 0.05 |
| 24 | change | arm.R.cuff_glove_radial_offset | 263–266 | 265 | 0.022433 | 0.063492 | 0.035 |
| 25 | reversal | arm.R.elbow_angle_deg | 262, 289 | 262 | 17.144 | -7.3018 | 15 |
| 26 | change | arm.R.elbow_angle_deg | 263–266 | 265 | 172 | 143.93 | 15 |
| 27 | angular speed (deg/s) | arm.R.elbow_angle_deg | 295 | 295 | 176.08 | 481.61 | 450 |
| 28 | step | arm.R.elbow_angle_deg | 295 | 295 | 5.8693 | 16.054 | 15 |
| 29 | change | arm.R.elbow_z | 263–268, 288, 294–297 | 295 | 1.7043 | 1.8124 | 0.05 |
| 30 | reversal | arm.R.elbow_z | 289, 294 | 294 | -0.010881 | 0.069389 | 0.05 |
| 31 | step | arm.R.elbow_z | 295 | 295 | 0.070251 | 0.11607 | 0.095251 |
| 32 | change | arm.R.sleeve_80_area | 295 | 295 | 0.17613 | 0.21412 | 0.028181 |
| 33 | step | arm.R.sleeve_80_area | 295 | 295 | 4.5888e-05 | 0.038023 | 0.028181 |
| 34 | reversal | arm.R.sleeve_80_area | 296 | 296 | 0.024116 | -0.017205 | 0.03204 |
| 35 | change | arm.R.sleeve_80_aspect | 295 | 295 | 1.0047 | 1.2002 | 0.18084 |
| 36 | step | arm.R.sleeve_80_aspect | 295 | 295 | -0.00039191 | 0.19514 | 0.18091 |
| 37 | reversal | arm.R.sleeve_80_aspect | 296 | 296 | 0.069186 | -0.15524 | 0.19329 |
| 38 | change | arm.R.sleeve_80_fallback | 292, 295 | 292 | 0 | 1 | 0.5 |
| 39 | step | arm.R.sleeve_80_fallback | 292, 295 | 292 | 0 | 1 | 0.5 |
| 40 | change | arm.R.wrist_angle_deg | 266–267 | 267 | 17.356 | 36.032 | 18 |
| 41 | change | arm.R.wrist_z | 262–269, 288, 299–300 | 263 | 2.2707 | 2.5555 | 0.05 |
| 42 | reversal | arm.R.wrist_z | 262–263, 268–269, 288–289 | 262 | -0.10193 | 0.090596 | 0.05 |
| 43 | step | arm.R.wrist_z | 295 | 295 | 0.017501 | 0.051762 | 0.05 |
| 44 | change | boot.L.sole.ground_z | 294–296 | 296 | 0.046034 | 0.0084957 | 0.015 |
| 45 | step | boot.L.sole.ground_z | 294–295 | 294 | -0.0058748 | -0.023638 | 0.015 |
| 46 | change | boot.L.sole.top_z | 294–296 | 296 | 0.12448 | 0.086939 | 0.015 |
| 47 | step | boot.L.sole.top_z | 294–295 | 294 | -0.0058748 | -0.023638 | 0.015 |
| 48 | change | boot.L.sole.world_x | 294–296 | 295 | 0.73589 | 0.76829 | 0.015 |
| 49 | step | boot.L.sole.world_x | 294 | 294 | 0.0075454 | 0.026369 | 0.015045 |
| 50 | unverified | hips.hem.depth | 272–275, 280–285 | 272 | unknown | 1.4004 | unknown |
| 51 | change | hips.hem.drop.right_front | 267–272 | 269 | 0.38701 | 0.46596 | 0.04 |
| 52 | unverified | hips.hem.min_radius | 272–275, 280–285 | 272 | unknown | 0.57204 | unknown |
| 53 | change | hips.hem.off_center | 267–269 | 268 | 0.10135 | 0.03708 | 0.05 |
| 54 | unverified | hips.hem.off_center | 272–275, 280–285 | 272 | unknown | 0.13245 | unknown |
| 55 | unverified | hips.hem.width | 272–275, 280–285 | 272 | unknown | 1.9798 | unknown |
| 56 | change | leg.L.calf.min_radius | 269–272 | 270 | 0.19395 | 0.24617 | 0.027153 |
| 57 | step | leg.L.calf.min_radius | 272 | 272 | -0.01076 | -0.027859 | 0.025046 |
| 58 | change | leg.R.calf.min_radius | 295–297 | 297 | 0.1672 | 0.23568 | 0.023408 |
| 59 | step | leg.R.calf.min_radius | 295–296 | 296 | 0.030314 | 0.058596 | 0.040314 |
| 60 | change | leg.R.calf.off_center | 297 | 297 | 0.17549 | 0.10846 | 0.05 |
| 61 | change | leg.R.cuff_overlap | 295–296 | 296 | 0.31765 | 0.25941 | 0.04 |
| 62 | step | leg.R.cuff_overlap | 295 | 295 | -0.018439 | -0.055571 | 0.04 |
| 63 | change | rig.Elbow.L.turn_deg | 270, 272, 291–292 | 291 | 0.20978 | 27.954 | 15 |
| 64 | reversal | rig.Elbow.L.turn_deg | 271–272 | 272 | -2.8399 | 20.243 | 15 |
| 65 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 272–273, 282, 291–292, 294–296 | 272 | 428.61 | 1040.2 | 450 |
| 66 | step | rig.Elbow.L.turn_deg | 273, 291 | 291 | -0.22754 | 19.474 | 15 |
| 67 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 288, 294 | 288 | 239.18 | 624.38 | 450 |
| 68 | reversal | rig.Elbow.R.turn_deg | 289 | 289 | 13.091 | -10.23 | 15 |
| 69 | change | rig.Hand.L.turn_deg | 271, 291–292, 294 | 291 | 0.23052 | 31.134 | 15 |
| 70 | angular speed (deg/s) | rig.Hand.L.turn_deg | 273, 291–292, 294–298 | 291 | 6.9156 | 934.02 | 450 |
| 71 | reversal | rig.Hand.L.turn_deg | 273 | 273 | -5.2325 | 12.195 | 15 |
| 72 | step | rig.Hand.L.turn_deg | 291 | 291 | -0.15712 | 22.209 | 15 |
| 73 | change | rig.Hand.R.turn_deg | 262 | 262 | 22.763 | 3.6473 | 15 |
| 74 | angular speed (deg/s) | rig.Hand.R.turn_deg | 270, 288, 295 | 288 | 265.53 | 585.98 | 450 |
| 75 | reversal | rig.Hand.R.turn_deg | 289 | 289 | 11.048 | -7.4253 | 15 |
| 76 | change | rig.Hem.R.socket | 267–272 | 269 | 0.21759 | 0.096139 | 0.05 |
| 77 | change | rig.Pelvis.socket | 269–270, 294–298 | 296 | 0.34353 | 0.21755 | 0.05 |
| 78 | step | rig.Pelvis.socket | 294–295 | 294 | -0.017681 | -0.072303 | 0.05 |
| 79 | change | rig.Satchel.socket | 269–272, 294–297 | 295 | 0.51417 | 0.37717 | 0.05 |
| 80 | step | rig.Satchel.socket | 294–295 | 294 | -0.022173 | -0.086331 | 0.05 |
| 81 | reversal | rig.Satchel.socket | 298 | 298 | -0.051405 | 0.029562 | 0.05 |
| 82 | angular speed (deg/s) | rig.Shin.L.turn_deg | 282 | 282 | 695.63 | 695.63 | 450 |
| 83 | reversal | rig.Shin.L.turn_deg | 298 | 298 | 7.2983 | -8.1935 | 15 |
| 84 | angular speed (deg/s) | rig.Shin.R.turn_deg | 281–282, 296–297 | 281 | 527.97 | 527.97 | 450 |
| 85 | change | rig.Shoulder.L.socket | 294–313 | 302 | 2.0489e-08 | 0.14448 | 0.05 |
| 86 | change | rig.Shoulder.L.turn_deg | 270 | 270 | 25.445 | 8.3585 | 15 |
| 87 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 272, 280–283 | 282 | 676.46 | 743.55 | 450 |
| 88 | reversal | rig.Shoulder.L.turn_deg | 272 | 272 | -2.4114 | 14.429 | 15 |
| 89 | shared risk | upper.collar.intersects.tunic | 259–282 | 259 | 1 | 1 | 0.5 |
| 90 | change | upper.collar.intersects.tunic | 283, 294–313 | 283 | 1 | 0 | 0.5 |
| 91 | step | upper.collar.intersects.tunic | 283, 294 | 283 | 0 | -1 | 0.5 |
| 92 | new risk | upper.collar.intersects.tunic | 294–313 | 294 | 0 | 1 | 0.5 |
| 93 | change | upper.eye.L.center_x | 278–279, 293–294 | 279 | 0.4814 | 0.53862 | 0.04 |
| 94 | step | upper.eye.L.center_x | 280 | 280 | -0.011241 | -0.04683 | 0.04 |
| 95 | change | upper.eye.L.center_y | 261–267, 293–302 | 265 | 0.75032 | 0.82498 | 0.04 |
| 96 | change | upper.eye.L.span_y | 266–270, 288–292 | 290 | 0.50707 | 0.093675 | 0.060848 |
| 97 | step | upper.eye.L.span_y | 266–271, 288–293 | 292 | 1.9067e-07 | 0.1608 | 0.060848 |
| 98 | change | upper.eye.R.center_x | 267–269, 278, 293, 309–313 | 268 | -0.55478 | -0.61503 | 0.04 |
| 99 | step | upper.eye.R.center_x | 279 | 279 | -0.021989 | -0.043066 | 0.041989 |
| 100 | change | upper.eye.R.center_y | 261–267, 293–302 | 265 | 0.74974 | 0.82498 | 0.04 |
| 101 | change | upper.eye.R.span_y | 266–270, 288–292 | 268 | 0.5109 | 0.093377 | 0.061308 |
| 102 | step | upper.eye.R.span_y | 266–271, 288–293 | 292 | 1.9144e-07 | 0.1608 | 0.060848 |
| 103 | change | upper.grip.intersects.hood | 292–296 | 292 | 0 | 1 | 0.5 |
| 104 | new risk | upper.grip.intersects.hood | 292–296 | 292 | 0 | 1 | 0.5 |
| 105 | step | upper.grip.intersects.hood | 292, 297 | 292 | 0 | 1 | 0.5 |
| 106 | change | upper.guard.intersects.hood | 292–295 | 292 | 0 | 1 | 0.5 |
| 107 | new risk | upper.guard.intersects.hood | 292–295 | 292 | 0 | 1 | 0.5 |
| 108 | step | upper.guard.intersects.hood | 292, 296 | 292 | 0 | 1 | 0.5 |
| 109 | change | upper.satchel.intersects.tunic | 295 | 295 | 1 | 0 | 0.5 |
| 110 | step | upper.satchel.intersects.tunic | 295 | 295 | 0 | -1 | 0.5 |
| 111 | change | upper.scarf.high.intersects.hood | 262–268, 299–313 | 262 | 0 | 1 | 0.5 |
| 112 | new risk | upper.scarf.high.intersects.hood | 262–268, 299–313 | 262 | 0 | 1 | 0.5 |
| 113 | step | upper.scarf.high.intersects.hood | 262, 269, 299 | 262 | 0 | 1 | 0.5 |
| 114 | change | upper.strap.front.center_x | 263–265, 272–273, 277, 283, 293–295 | 264 | 0.28257 | 0.1828 | 0.04 |
| 115 | step | upper.strap.front.center_x | 266, 274, 277, 282, 294 | 266 | -0.0028331 | 0.073312 | 0.04 |
| 116 | reversal | upper.strap.front.center_x | 293, 296 | 296 | 0.073535 | -0.0059993 | 0.04 |
| 117 | change | upper.strap.front.center_y | 263–265, 272–273, 277 | 264 | 0.61468 | 0.52972 | 0.04 |
| 118 | step | upper.strap.front.center_y | 266, 274, 277 | 274 | -0.0043662 | -0.059899 | 0.04 |
| 119 | change | upper.strap.front.intersects.strap.rear | 263, 267–268, 272–273 | 263 | 0 | 1 | 0.5 |
| 120 | step | upper.strap.front.intersects.strap.rear | 264, 267, 269, 274 | 264 | 0 | -1 | 0.5 |
| 121 | change | upper.strap.front.max_edge | 262–263, 269, 271, 273–274, 277, 283 | 277 | 0.054996 | 0.12235 | 0.015 |
| 122 | reversal | upper.strap.front.max_edge | 264, 270, 273 | 264 | -0.009672 | 0.075007 | 0.026484 |
| 123 | step | upper.strap.front.max_edge | 275, 277, 282, 286 | 277 | -9.6312e-07 | 0.06735 | 0.015 |
| 124 | change | upper.strap.rear.center_x | 295–296 | 295 | -0.4631 | -0.26897 | 0.04 |
| 125 | reversal | upper.strap.rear.center_x | 295 | 295 | -0.010562 | 0.20531 | 0.04 |
| 126 | change | upper.strap.rear.center_y | 295 | 295 | 0.47592 | 0.53221 | 0.04 |
| 127 | reversal | upper.strap.rear.center_y | 295 | 295 | -0.0092064 | 0.060745 | 0.04 |
| 128 | change | upper.strap.rear.center_z | 294–296 | 295 | -0.042692 | -0.14153 | 0.04 |
| 129 | reversal | upper.strap.rear.center_z | 295, 297 | 295 | 0.034042 | -0.1051 | 0.04 |
| 130 | change | upper.strap.rear.max_edge | 271, 295 | 295 | 0.11987 | 0.073194 | 0.029968 |
| 131 | reversal | upper.strap.rear.max_edge | 295 | 295 | 0.0068205 | -0.046985 | 0.029968 |
| 132 | change | upper.tip.intersects.hood | 292–295 | 292 | 0 | 1 | 0.5 |
| 133 | new risk | upper.tip.intersects.hood | 292–295 | 292 | 0 | 1 | 0.5 |
| 134 | step | upper.tip.intersects.hood | 292, 296 | 292 | 0 | 1 | 0.5 |
