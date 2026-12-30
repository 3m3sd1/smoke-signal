# Whole-body comparison

Frames 259–313 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-258.blend

Candidate ..\..\reach-working-quiet-258.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 293–313 | 301 | 0.47799 | 0.30228 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 270–271 | 270 | 0.018234 | 0.09242 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 270 | 270 | 0.0089848 | 0.063896 | 0.035 |
| 4 | reversal | arm.L.cuff_glove_radial_offset | 272 | 272 | 0.061709 | -0.003812 | 0.035 |
| 5 | change | arm.L.elbow_angle_deg | 268–272, 299–313 | 269 | 159.34 | 131.13 | 15 |
| 6 | reversal | arm.L.elbow_angle_deg | 268 | 268 | 2.4073 | -13.665 | 15 |
| 7 | change | arm.L.elbow_z | 267–269, 272–274, 292–313 | 301 | 2.3826 | 2.0957 | 0.05 |
| 8 | step | arm.L.elbow_z | 268, 273 | 273 | -0.031213 | -0.066192 | 0.056213 |
| 9 | reversal | arm.L.elbow_z | 270, 272 | 270 | -0.055235 | 0.074115 | 0.05 |
| 10 | change | arm.L.glove_length | 270 | 270 | 0.75952 | 0.84752 | 0.075952 |
| 11 | reversal | arm.L.glove_length | 270 | 270 | -0.025128 | 0.08799 | 0.078465 |
| 12 | change | arm.L.shoulder_offset | 294–313 | 302 | 0.14448 | 2.0489e-08 | 0.055 |
| 13 | change | arm.L.sleeve_80_area | 271 | 271 | 0.2115 | 0.17614 | 0.03384 |
| 14 | step | arm.L.sleeve_80_area | 271 | 271 | 0.001941 | -0.056066 | 0.03384 |
| 15 | step | arm.L.sleeve_80_aspect | 271 | 271 | 0.0099594 | -0.24466 | 0.19555 |
| 16 | change | arm.L.sleeve_80_fallback | 271 | 271 | 0 | 1 | 0.5 |
| 17 | step | arm.L.sleeve_80_fallback | 271 | 271 | 0 | 1 | 0.5 |
| 18 | change | arm.L.wrist_angle_deg | 270–271 | 270 | 7.3572 | 32.642 | 18 |
| 19 | reversal | arm.L.wrist_angle_deg | 270 | 270 | -9.2581 | 29.144 | 18 |
| 20 | change | arm.L.wrist_z | 266–274, 291–313 | 301 | 2.6858 | 1.8881 | 0.05 |
| 21 | step | arm.L.wrist_z | 267 | 267 | -0.0054045 | -0.05424 | 0.05 |
| 22 | reversal | arm.L.wrist_z | 297–299 | 297 | 0.057215 | -0.011649 | 0.05 |
| 23 | change | arm.R.cuff_glove_radial_offset | 263–266 | 265 | 0.063492 | 0.022433 | 0.035 |
| 24 | angular speed (deg/s) | arm.R.elbow_angle_deg | 262, 296 | 262 | 219.05 | 514.32 | 450 |
| 25 | reversal | arm.R.elbow_angle_deg | 262, 289 | 262 | -7.3018 | 17.144 | 15 |
| 26 | change | arm.R.elbow_angle_deg | 263–266 | 265 | 143.93 | 172 | 15 |
| 27 | change | arm.R.elbow_z | 263–268, 288, 294–297 | 295 | 1.8124 | 1.7043 | 0.05 |
| 28 | step | arm.R.elbow_z | 287, 297–299 | 298 | 0.050628 | 0.087461 | 0.075628 |
| 29 | reversal | arm.R.elbow_z | 289, 294 | 294 | 0.069389 | -0.010881 | 0.05 |
| 30 | change | arm.R.sleeve_80_area | 295 | 295 | 0.21412 | 0.17613 | 0.034259 |
| 31 | reversal | arm.R.sleeve_80_area | 296 | 296 | -0.017205 | 0.024116 | 0.034259 |
| 32 | reversal | arm.R.sleeve_80_aspect | 296 | 296 | -0.15524 | 0.069186 | 0.21603 |
| 33 | change | arm.R.sleeve_80_fallback | 292, 295 | 292 | 1 | 0 | 0.5 |
| 34 | step | arm.R.sleeve_80_fallback | 293, 296 | 293 | 0 | 1 | 0.5 |
| 35 | change | arm.R.wrist_angle_deg | 266–267 | 267 | 36.032 | 17.356 | 18 |
| 36 | step | arm.R.wrist_z | 261, 297 | 297 | 0.036595 | 0.071381 | 0.061595 |
| 37 | change | arm.R.wrist_z | 262–269, 288, 299–300 | 263 | 2.5555 | 2.2707 | 0.05 |
| 38 | reversal | arm.R.wrist_z | 262–263, 268–269, 288–289 | 262 | 0.090596 | -0.10193 | 0.05 |
| 39 | change | boot.L.sole.ground_z | 294–296 | 296 | 0.0084957 | 0.046034 | 0.015 |
| 40 | step | boot.L.sole.ground_z | 297 | 297 | -0.0084956 | -0.0385 | 0.015996 |
| 41 | change | boot.L.sole.top_z | 294–296 | 296 | 0.086939 | 0.12448 | 0.015 |
| 42 | step | boot.L.sole.top_z | 297 | 297 | -0.0084956 | -0.0385 | 0.015996 |
| 43 | change | boot.L.sole.world_x | 294–296 | 295 | 0.76829 | 0.73589 | 0.015 |
| 44 | step | boot.L.sole.world_x | 296–297 | 297 | 0.0037125 | 0.023212 | 0.015 |
| 45 | unverified | hips.hem.depth | 272–275, 280–285 | 272 | 1.4004 | unknown | unknown |
| 46 | change | hips.hem.drop.right_front | 267–272 | 269 | 0.46596 | 0.38701 | 0.04 |
| 47 | unverified | hips.hem.min_radius | 272–275, 280–285 | 272 | 0.57204 | unknown | unknown |
| 48 | change | hips.hem.off_center | 267–269 | 268 | 0.03708 | 0.10135 | 0.05 |
| 49 | unverified | hips.hem.off_center | 272–275, 280–285 | 272 | 0.13245 | unknown | unknown |
| 50 | unverified | hips.hem.width | 272–275, 280–285 | 272 | 1.9798 | unknown | unknown |
| 51 | change | leg.L.calf.min_radius | 269–271 | 270 | 0.24617 | 0.19395 | 0.034464 |
| 52 | change | leg.R.calf.min_radius | 295–297 | 297 | 0.23568 | 0.1672 | 0.032995 |
| 53 | step | leg.R.calf.min_radius | 298 | 298 | 0.030813 | 0.06886 | 0.049467 |
| 54 | change | leg.R.calf.off_center | 297 | 297 | 0.10846 | 0.17549 | 0.05 |
| 55 | step | leg.R.calf.off_center | 298 | 298 | -0.024684 | -0.067322 | 0.05 |
| 56 | change | leg.R.cuff_overlap | 295–296 | 296 | 0.25941 | 0.31765 | 0.04 |
| 57 | step | leg.R.cuff_overlap | 297 | 297 | 2.1627e-07 | -0.058244 | 0.04 |
| 58 | change | rig.Elbow.L.turn_deg | 270, 272, 291–292 | 291 | 27.954 | 0.20978 | 15 |
| 59 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 270–271 | 270 | 341.23 | 1043.2 | 450 |
| 60 | step | rig.Elbow.L.turn_deg | 270 | 270 | 4.6625 | 25.403 | 15 |
| 61 | reversal | rig.Elbow.L.turn_deg | 271–272 | 272 | 20.243 | -2.8399 | 15 |
| 62 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 261–262, 289 | 262 | 382.9 | 705.16 | 450 |
| 63 | step | rig.Elbow.R.turn_deg | 261, 263 | 263 | -7.3685 | -19.57 | 15 |
| 64 | reversal | rig.Elbow.R.turn_deg | 289 | 289 | -10.23 | 13.091 | 15 |
| 65 | change | rig.Hand.L.turn_deg | 271, 291–292, 294 | 291 | 31.134 | 0.23052 | 15 |
| 66 | angular speed (deg/s) | rig.Hand.L.turn_deg | 271 | 271 | 32.05 | 492.12 | 450 |
| 67 | reversal | rig.Hand.L.turn_deg | 273 | 273 | 12.195 | -5.2325 | 15 |
| 68 | angular speed (deg/s) | rig.Hand.R.turn_deg | 261–262, 289, 296 | 262 | 109.42 | 682.9 | 450 |
| 69 | step | rig.Hand.R.turn_deg | 261, 263 | 263 | -2.5501 | -18.398 | 15 |
| 70 | change | rig.Hand.R.turn_deg | 262 | 262 | 3.6473 | 22.763 | 15 |
| 71 | reversal | rig.Hand.R.turn_deg | 289 | 289 | -7.4253 | 11.048 | 15 |
| 72 | change | rig.Hem.R.socket | 267–272 | 269 | 0.096139 | 0.21759 | 0.05 |
| 73 | step | rig.Hem.R.socket | 268 | 268 | 0.021838 | 0.050249 | 0.05 |
| 74 | change | rig.Pelvis.socket | 269–270, 294–298 | 296 | 0.21755 | 0.34353 | 0.05 |
| 75 | step | rig.Pelvis.socket | 298–299 | 298 | -0.06389 | -0.10633 | 0.08889 |
| 76 | change | rig.Satchel.socket | 269–272, 294–297 | 295 | 0.37717 | 0.51417 | 0.05 |
| 77 | step | rig.Satchel.socket | 297 | 297 | -0.051799 | -0.13429 | 0.076799 |
| 78 | reversal | rig.Satchel.socket | 298 | 298 | 0.029562 | -0.051405 | 0.05 |
| 79 | angular speed (deg/s) | rig.Shin.L.turn_deg | 282 | 282 | 695.63 | 695.63 | 450 |
| 80 | reversal | rig.Shin.L.turn_deg | 298 | 298 | -8.1935 | 7.2983 | 15 |
| 81 | angular speed (deg/s) | rig.Shin.R.turn_deg | 281–282, 297–298 | 281 | 527.97 | 527.97 | 450 |
| 82 | change | rig.Shoulder.L.socket | 294–313 | 302 | 0.14448 | 2.0489e-08 | 0.05 |
| 83 | change | rig.Shoulder.L.turn_deg | 270 | 270 | 8.3585 | 25.445 | 15 |
| 84 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 270–271, 281–283 | 270 | 250.76 | 763.36 | 450 |
| 85 | step | rig.Shoulder.L.turn_deg | 270 | 270 | 4.4641 | 16.73 | 15 |
| 86 | reversal | rig.Shoulder.L.turn_deg | 272 | 272 | 14.429 | -2.4114 | 15 |
| 87 | shared risk | upper.collar.intersects.tunic | 259–282 | 259 | 1 | 1 | 0.5 |
| 88 | change | upper.collar.intersects.tunic | 283, 294–313 | 283 | 0 | 1 | 0.5 |
| 89 | new risk | upper.collar.intersects.tunic | 283 | 283 | 0 | 1 | 0.5 |
| 90 | step | upper.collar.intersects.tunic | 284 | 284 | 0 | -1 | 0.5 |
| 91 | change | upper.eye.L.center_x | 278–279, 293–294 | 279 | 0.53862 | 0.4814 | 0.04 |
| 92 | step | upper.eye.L.center_x | 278 | 278 | -0.031648 | -0.056715 | 0.051648 |
| 93 | change | upper.eye.L.center_y | 261–267, 293–302 | 265 | 0.82498 | 0.75032 | 0.04 |
| 94 | change | upper.eye.L.span_y | 266–270, 288–292 | 290 | 0.093675 | 0.50707 | 0.02 |
| 95 | reversal | upper.eye.L.span_y | 268 | 268 | -0.14553 | 0.0033605 | 0.028669 |
| 96 | change | upper.eye.R.center_x | 267–269, 278, 293, 309–313 | 268 | -0.61503 | -0.55478 | 0.04 |
| 97 | change | upper.eye.R.center_y | 261–267, 293–302 | 265 | 0.82498 | 0.74974 | 0.04 |
| 98 | change | upper.eye.R.span_y | 266–270, 288–292 | 268 | 0.093377 | 0.5109 | 0.02 |
| 99 | change | upper.grip.intersects.hood | 292–296 | 292 | 1 | 0 | 0.5 |
| 100 | change | upper.guard.intersects.hood | 292–295 | 292 | 1 | 0 | 0.5 |
| 101 | change | upper.satchel.intersects.tunic | 295 | 295 | 0 | 1 | 0.5 |
| 102 | step | upper.satchel.intersects.tunic | 296 | 296 | 0 | -1 | 0.5 |
| 103 | change | upper.scarf.high.intersects.hood | 262–268, 299–313 | 262 | 1 | 0 | 0.5 |
| 104 | change | upper.strap.front.center_x | 263–265, 272–273, 277, 283, 293–295 | 264 | 0.1828 | 0.28257 | 0.04 |
| 105 | step | upper.strap.front.center_x | 263, 272, 278, 284 | 278 | 0.04746 | 0.10199 | 0.06746 |
| 106 | reversal | upper.strap.front.center_x | 293, 296 | 296 | -0.0059993 | 0.073535 | 0.04 |
| 107 | change | upper.strap.front.center_y | 263–265, 272–273, 277 | 264 | 0.52972 | 0.61468 | 0.04 |
| 108 | step | upper.strap.front.center_y | 263, 272, 278 | 278 | 0.04494 | 0.082617 | 0.06494 |
| 109 | change | upper.strap.front.intersects.strap.rear | 263, 267–268, 272–273 | 263 | 1 | 0 | 0.5 |
| 110 | step | upper.strap.front.intersects.strap.rear | 263, 272 | 263 | 0 | -1 | 0.5 |
| 111 | change | upper.strap.front.max_edge | 262–263, 270–271, 273–274, 277, 283 | 262 | 0.033047 | 0.10813 | 0.015 |
| 112 | step | upper.strap.front.max_edge | 262, 278 | 262 | 2.0932e-05 | 0.0751 | 0.015 |
| 113 | reversal | upper.strap.front.max_edge | 264, 270, 273 | 264 | 0.075007 | -0.009672 | 0.027019 |
| 114 | change | upper.strap.rear.center_x | 295–296 | 295 | -0.26897 | -0.4631 | 0.04 |
| 115 | reversal | upper.strap.rear.center_x | 295 | 295 | 0.20531 | -0.010562 | 0.04 |
| 116 | step | upper.strap.rear.center_x | 296–297 | 296 | 0.075099 | 0.18757 | 0.095099 |
| 117 | change | upper.strap.rear.center_y | 295 | 295 | 0.53221 | 0.47592 | 0.04 |
| 118 | reversal | upper.strap.rear.center_y | 295 | 295 | 0.060745 | -0.0092064 | 0.04 |
| 119 | step | upper.strap.rear.center_y | 296 | 296 | 0.01271 | 0.055694 | 0.04 |
| 120 | change | upper.strap.rear.center_z | 294–296 | 295 | -0.14153 | -0.042692 | 0.04 |
| 121 | reversal | upper.strap.rear.center_z | 295, 297 | 295 | -0.1051 | 0.034042 | 0.04 |
| 122 | step | upper.strap.rear.center_z | 296 | 296 | -0.050893 | -0.082932 | 0.070893 |
| 123 | change | upper.strap.rear.max_edge | 271, 295 | 295 | 0.073194 | 0.11987 | 0.018298 |
| 124 | reversal | upper.strap.rear.max_edge | 295 | 295 | -0.046985 | 0.0068205 | 0.030045 |
| 125 | step | upper.strap.rear.max_edge | 296 | 296 | -0.017953 | -0.051129 | 0.025453 |
| 126 | change | upper.tip.intersects.hood | 292–295 | 292 | 1 | 0 | 0.5 |
