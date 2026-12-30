# Whole-body comparison

Frames 239–293 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-238.blend

Candidate ..\..\reach-working-attention-238.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 273–293 | 281 | 0.30241 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 250–251 | 250 | 0.078721 | 0.015529 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 252 | 252 | -0.0026561 | 0.067011 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 248–252, 279–293 | 249 | 130.07 | 156.64 | 15 |
| 5 | change | arm.L.elbow_z | 247–249, 251, 253–254, 272–293 | 281 | 2.1468 | 2.4446 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 250–252 | 250 | 0.080734 | -0.051419 | 0.05 |
| 7 | step | arm.L.elbow_z | 255, 275 | 255 | -0.023101 | -0.0576 | 0.05 |
| 8 | reversal | arm.L.glove_length | 250 | 250 | 0.085555 | -0.023615 | 0.083736 |
| 9 | change | arm.L.shoulder_offset | 274–293 | 284 | 2.3868e-07 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 278–293 | 288 | 0.21836 | 0.25431 | 0.034938 |
| 11 | change | arm.L.sleeve_80_area | 251 | 251 | 0.17614 | 0.20934 | 0.028182 |
| 12 | step | arm.L.sleeve_80_area | 252 | 252 | -4.1575e-05 | -0.033113 | 0.028182 |
| 13 | change | arm.L.sleeve_80_fallback | 251 | 251 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 252 | 252 | 0 | 1 | 0.5 |
| 15 | change | arm.L.wrist_angle_deg | 250–251 | 251 | 32.392 | 4.0903 | 18 |
| 16 | reversal | arm.L.wrist_angle_deg | 250 | 250 | 22.117 | -7.4532 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 252, 262 | 252 | 0.44512 | 31.493 | 18 |
| 18 | change | arm.L.wrist_z | 246–254, 271–293 | 281 | 1.9617 | 2.7572 | 0.05 |
| 19 | step | arm.L.wrist_z | 251–252, 255, 271–277 | 275 | 0.013786 | 0.12788 | 0.05 |
| 20 | change | arm.R.cuff_glove_radial_offset | 243–248 | 244 | 0.018133 | 0.087286 | 0.035 |
| 21 | reversal | arm.R.cuff_glove_radial_offset | 243 | 243 | -0.0093556 | 0.034736 | 0.035 |
| 22 | reversal | arm.R.elbow_angle_deg | 269 | 269 | 9.9878 | -14.487 | 15 |
| 23 | angular speed (deg/s) | arm.R.elbow_angle_deg | 275 | 275 | 105.77 | 457.62 | 450 |
| 24 | step | arm.R.elbow_angle_deg | 275 | 275 | 3.5257 | 15.254 | 15 |
| 25 | change | arm.R.elbow_z | 243–248, 268, 274–277 | 247 | 2.2084 | 2.3184 | 0.05 |
| 26 | step | arm.R.elbow_z | 243, 268, 275 | 275 | 0.059434 | 0.1047 | 0.084434 |
| 27 | reversal | arm.R.elbow_z | 269, 274 | 269 | 0.056333 | -0.043532 | 0.05 |
| 28 | change | arm.R.glove_length | 244 | 244 | 0.77191 | 0.85054 | 0.077191 |
| 29 | change | arm.R.sleeve_80_fallback | 272 | 272 | 0 | 1 | 0.5 |
| 30 | step | arm.R.sleeve_80_fallback | 272 | 272 | 0 | 1 | 0.5 |
| 31 | change | arm.R.wrist_angle_deg | 243–248 | 244 | 16.865 | 45.834 | 18 |
| 32 | reversal | arm.R.wrist_angle_deg | 243 | 243 | -3.6486 | 16.576 | 18 |
| 33 | change | arm.R.wrist_z | 241–249, 268, 273, 279–280 | 244 | 2.1673 | 2.4868 | 0.05 |
| 34 | reversal | arm.R.wrist_z | 241–242, 248–250, 268–269 | 242 | -0.039903 | 0.10049 | 0.05 |
| 35 | step | arm.R.wrist_z | 243 | 243 | 0.006429 | 0.11275 | 0.05 |
| 36 | change | boot.L.sole.ground_z | 274–277 | 275 | 0.086317 | 0.055541 | 0.015 |
| 37 | step | boot.L.sole.ground_z | 274–275 | 274 | -0.0044667 | -0.01931 | 0.015 |
| 38 | change | boot.L.sole.top_z | 274–277 | 275 | 0.16476 | 0.13398 | 0.015 |
| 39 | step | boot.L.sole.top_z | 274–275 | 274 | -0.0044667 | -0.01931 | 0.015 |
| 40 | change | boot.L.sole.world_x | 274–276 | 275 | 0.73238 | 0.76159 | 0.015 |
| 41 | step | boot.L.sole.world_x | 274 | 274 | 0.0062191 | 0.02287 | 0.015 |
| 42 | unverified | hips.hem.depth | 250–272 | 250 | unknown | 1.3621 | unknown |
| 43 | change | hips.hem.drop.right_front | 248–251 | 249 | 0.39627 | 0.45704 | 0.04 |
| 44 | unverified | hips.hem.min_radius | 250–272 | 250 | unknown | 0.61342 | unknown |
| 45 | unverified | hips.hem.off_center | 250–272 | 250 | unknown | 0.102 | unknown |
| 46 | unverified | hips.hem.width | 250–272 | 250 | unknown | 1.9877 | unknown |
| 47 | change | leg.L.calf.min_radius | 249–252 | 250 | 0.18996 | 0.24562 | 0.026595 |
| 48 | step | leg.L.calf.min_radius | 252 | 252 | -0.011924 | -0.029302 | 0.024302 |
| 49 | change | leg.R.calf.min_radius | 275–278 | 277 | 0.15371 | 0.22131 | 0.02152 |
| 50 | step | leg.R.calf.min_radius | 275–277 | 276 | 0.026856 | 0.048214 | 0.036856 |
| 51 | change | leg.R.calf.off_center | 277 | 277 | 0.18289 | 0.12159 | 0.05 |
| 52 | change | leg.R.cuff_overlap | 275–276 | 276 | 0.32459 | 0.25941 | 0.04 |
| 53 | step | leg.R.cuff_overlap | 275 | 275 | -0.016214 | -0.048523 | 0.04 |
| 54 | change | rig.Elbow.L.turn_deg | 250, 252, 271–272, 274 | 271 | 0.31711 | 27.902 | 15 |
| 55 | new risk | rig.Elbow.L.turn_deg | 252 | 252 | 16.024 | 36.881 | 35 |
| 56 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 252–253, 262, 271–272, 274–277 | 252 | 480.71 | 1106.4 | 450 |
| 57 | reversal | rig.Elbow.L.turn_deg | 252 | 252 | -4.1959 | 25.112 | 15 |
| 58 | step | rig.Elbow.L.turn_deg | 253, 271 | 271 | -0.22366 | 19.395 | 15 |
| 59 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 242, 268, 274 | 268 | 217 | 688.28 | 450 |
| 60 | change | rig.Elbow.R.turn_deg | 268 | 268 | 7.2335 | 22.943 | 15 |
| 61 | step | rig.Elbow.R.turn_deg | 268 | 268 | -0.97834 | 19.868 | 15 |
| 62 | reversal | rig.Elbow.R.turn_deg | 269 | 269 | 15.626 | -9.1425 | 15 |
| 63 | angular speed (deg/s) | rig.Hand.L.turn_deg | 253, 271–272, 274–278 | 271 | 8.6497 | 917.35 | 450 |
| 64 | reversal | rig.Hand.L.turn_deg | 253 | 253 | -5.3411 | 13.391 | 15 |
| 65 | change | rig.Hand.L.turn_deg | 271–272, 274 | 271 | 0.28832 | 30.578 | 15 |
| 66 | step | rig.Hand.L.turn_deg | 271 | 271 | -0.14639 | 21.983 | 15 |
| 67 | angular speed (deg/s) | rig.Hand.R.turn_deg | 268–269, 275 | 268 | 306.72 | 619.13 | 450 |
| 68 | reversal | rig.Hand.R.turn_deg | 269 | 269 | 10.955 | -4.2948 | 15 |
| 69 | change | rig.Hem.R.socket | 247–251, 275 | 249 | 0.20475 | 0.11025 | 0.05 |
| 70 | change | rig.Pelvis.socket | 248–250, 274–278 | 276 | 0.31688 | 0.20041 | 0.05 |
| 71 | step | rig.Pelvis.socket | 274–275 | 274 | -0.016729 | -0.066855 | 0.05 |
| 72 | change | rig.Satchel.socket | 250–252, 274–277 | 276 | 0.39483 | 0.25348 | 0.05 |
| 73 | step | rig.Satchel.socket | 274–275 | 274 | -0.017228 | -0.080358 | 0.05 |
| 74 | reversal | rig.Satchel.socket | 278 | 278 | -0.069366 | 0.019451 | 0.05 |
| 75 | angular speed (deg/s) | rig.Shin.L.turn_deg | 262 | 262 | 589.54 | 589.54 | 450 |
| 76 | angular speed (deg/s) | rig.Shin.R.turn_deg | 261–262, 276–277 | 261 | 525.53 | 525.53 | 450 |
| 77 | change | rig.Shoulder.L.socket | 274–293 | 284 | 2.3868e-07 | 0.14448 | 0.05 |
| 78 | change | rig.Shoulder.L.turn_deg | 250 | 250 | 24.958 | 7.4971 | 15 |
| 79 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 252, 260–263 | 252 | 491.95 | 809.87 | 450 |
| 80 | reversal | rig.Shoulder.L.turn_deg | 252 | 252 | -3.2645 | 17.933 | 15 |
| 81 | reversal | rig.Shoulder.R.turn_deg | 268 | 268 | -7.784 | 9.2376 | 15 |
| 82 | shared risk | upper.collar.intersects.tunic | 239–262 | 239 | 1 | 1 | 0.5 |
| 83 | change | upper.collar.intersects.tunic | 263, 274–293 | 263 | 1 | 0 | 0.5 |
| 84 | step | upper.collar.intersects.tunic | 263, 274 | 263 | 0 | -1 | 0.5 |
| 85 | new risk | upper.collar.intersects.tunic | 274–293 | 274 | 0 | 1 | 0.5 |
| 86 | change | upper.eye.L.center_x | 242–245, 258–259, 273–275 | 258 | 0.50218 | 0.59042 | 0.04 |
| 87 | step | upper.eye.L.center_x | 259–260 | 259 | -0.049968 | -0.085558 | 0.069968 |
| 88 | change | upper.eye.L.center_y | 241–248, 273–282 | 242 | 0.74999 | 0.82124 | 0.04 |
| 89 | step | upper.eye.L.span_y | 244–245, 268–273 | 272 | -2.2447e-07 | 0.1608 | 0.060848 |
| 90 | change | upper.eye.L.span_y | 268–272 | 270 | 0.50707 | 0.093666 | 0.060848 |
| 91 | change | upper.eye.R.center_x | 242–245, 258, 273–274, 287–293 | 273 | -0.68077 | -0.62437 | 0.04 |
| 92 | step | upper.eye.R.center_x | 259 | 259 | -0.0013529 | -0.052465 | 0.04 |
| 93 | change | upper.eye.R.center_y | 241–248, 273–282 | 242 | 0.74985 | 0.82124 | 0.04 |
| 94 | step | upper.eye.R.span_y | 244–245, 268–273 | 272 | -2.2443e-07 | 0.1608 | 0.060848 |
| 95 | change | upper.eye.R.span_y | 268–272 | 270 | 0.50707 | 0.093576 | 0.060848 |
| 96 | change | upper.grip.intersects.hood | 272–276 | 272 | 0 | 1 | 0.5 |
| 97 | new risk | upper.grip.intersects.hood | 272–276 | 272 | 0 | 1 | 0.5 |
| 98 | step | upper.grip.intersects.hood | 272, 277 | 272 | 0 | 1 | 0.5 |
| 99 | change | upper.guard.intersects.hood | 272–275 | 272 | 0 | 1 | 0.5 |
| 100 | new risk | upper.guard.intersects.hood | 272–275 | 272 | 0 | 1 | 0.5 |
| 101 | step | upper.guard.intersects.hood | 272, 276 | 272 | 0 | 1 | 0.5 |
| 102 | change | upper.satchel.intersects.tunic | 275 | 275 | 1 | 0 | 0.5 |
| 103 | step | upper.satchel.intersects.tunic | 275 | 275 | 0 | -1 | 0.5 |
| 104 | change | upper.scarf.high.intersects.hood | 242–248, 284–293 | 242 | 0 | 1 | 0.5 |
| 105 | new risk | upper.scarf.high.intersects.hood | 242–248, 284–293 | 242 | 0 | 1 | 0.5 |
| 106 | step | upper.scarf.high.intersects.hood | 242, 249, 284 | 242 | 0 | 1 | 0.5 |
| 107 | change | upper.strap.front.center_x | 244–246, 253–254, 257, 262–263, 273–275 | 274 | -0.023533 | 0.07599 | 0.04 |
| 108 | step | upper.strap.front.center_x | 247, 254, 257, 262, 273–274 | 254 | -0.016801 | -0.067076 | 0.04 |
| 109 | change | upper.strap.front.center_y | 244–246, 252–253, 257, 262 | 253 | 0.58845 | 0.67642 | 0.04 |
| 110 | reversal | upper.strap.front.center_y | 253 | 253 | -0.043524 | 0.0043186 | 0.04 |
| 111 | step | upper.strap.front.center_y | 254, 257, 262 | 254 | -0.0079291 | -0.069497 | 0.04 |
| 112 | change | upper.strap.front.max_edge | 242, 251, 254–255, 257, 263, 272–273 | 254 | 0.060075 | 0.14727 | 0.015019 |
| 113 | step | upper.strap.front.max_edge | 243, 256–257, 272 | 256 | -3.7116e-07 | -0.078698 | 0.015 |
| 114 | reversal | upper.strap.front.max_edge | 248, 251, 253–254 | 254 | -0.053076 | 0.02554 | 0.028288 |
| 115 | change | upper.strap.front.span_y | 276 | 276 | 0.97902 | 1.108 | 0.11748 |
| 116 | change | upper.strap.rear.center_x | 273, 275–276 | 275 | -0.45857 | -0.28497 | 0.04 |
| 117 | reversal | upper.strap.rear.center_x | 273, 275, 277 | 275 | -0.017682 | 0.18051 | 0.04 |
| 118 | change | upper.strap.rear.center_y | 275 | 275 | 0.48003 | 0.53049 | 0.04 |
| 119 | reversal | upper.strap.rear.center_y | 275 | 275 | -0.011367 | 0.05283 | 0.04 |
| 120 | change | upper.strap.rear.center_z | 274–276 | 275 | -0.021697 | -0.12066 | 0.04 |
| 121 | step | upper.strap.rear.center_z | 274 | 274 | 0.0091134 | 0.040229 | 0.04 |
| 122 | reversal | upper.strap.rear.center_z | 275, 277 | 275 | 0.03956 | -0.1068 | 0.04 |
| 123 | step | upper.strap.rear.max_edge | 263 | 263 | 0.0097804 | 0.021952 | 0.018252 |
| 124 | change | upper.strap.rear.max_edge | 279–282 | 280 | 0.077891 | 0.037457 | 0.019473 |
| 125 | reversal | upper.strap.rear.max_edge | 279 | 279 | 0.0025008 | -0.021848 | 0.017183 |
| 126 | change | upper.tip.intersects.hood | 272–275 | 272 | 0 | 1 | 0.5 |
| 127 | new risk | upper.tip.intersects.hood | 272–275 | 272 | 0 | 1 | 0.5 |
| 128 | step | upper.tip.intersects.hood | 272, 276 | 272 | 0 | 1 | 0.5 |
