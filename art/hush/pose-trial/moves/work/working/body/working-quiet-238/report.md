# Whole-body comparison

Frames 239–293 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-238.blend

Candidate ..\..\reach-working-quiet-238.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 251, 273–293 | 281 | 0.47799 | 0.30241 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 250–251 | 250 | 0.015529 | 0.078721 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 250 | 250 | 0.0082951 | 0.053865 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 248–252, 279–293 | 249 | 156.64 | 130.07 | 15 |
| 5 | change | arm.L.elbow_z | 247–249, 251, 253–254, 272–293 | 281 | 2.4446 | 2.1468 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 250–252 | 250 | -0.051419 | 0.080734 | 0.05 |
| 7 | step | arm.L.elbow_z | 253 | 253 | -0.023684 | -0.065131 | 0.05 |
| 8 | change | arm.L.glove_length | 250 | 250 | 0.7608 | 0.83736 | 0.07608 |
| 9 | reversal | arm.L.glove_length | 250 | 250 | -0.023615 | 0.085555 | 0.078442 |
| 10 | change | arm.L.shoulder_offset | 274–293 | 284 | 0.14448 | 2.3868e-07 | 0.055 |
| 11 | step | arm.L.sleeve_80_area | 251 | 251 | 0.00073389 | -0.050383 | 0.033494 |
| 12 | step | arm.L.sleeve_80_aspect | 251 | 251 | 0.0087699 | -0.19897 | 0.19487 |
| 13 | change | arm.L.sleeve_80_fallback | 251 | 251 | 0 | 1 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 251 | 251 | 0 | 1 | 0.5 |
| 15 | change | arm.L.wrist_angle_deg | 250–251 | 251 | 4.0903 | 32.392 | 18 |
| 16 | reversal | arm.L.wrist_angle_deg | 250 | 250 | -7.4532 | 22.117 | 18 |
| 17 | change | arm.L.wrist_z | 246–254, 271–293 | 281 | 2.7572 | 1.9617 | 0.05 |
| 18 | change | arm.R.cuff_glove_radial_offset | 243–248 | 244 | 0.087286 | 0.018133 | 0.035 |
| 19 | reversal | arm.R.cuff_glove_radial_offset | 243 | 243 | 0.034736 | -0.0093556 | 0.035 |
| 20 | reversal | arm.R.elbow_angle_deg | 269 | 269 | -14.487 | 9.9878 | 15 |
| 21 | angular speed (deg/s) | arm.R.elbow_angle_deg | 276 | 276 | 381.7 | 469.46 | 450 |
| 22 | change | arm.R.elbow_z | 243–248, 268, 274–277 | 247 | 2.3184 | 2.2084 | 0.05 |
| 23 | step | arm.R.elbow_z | 267, 277–279 | 278 | 0.049787 | 0.083446 | 0.074787 |
| 24 | reversal | arm.R.elbow_z | 269, 274 | 269 | -0.043532 | 0.056333 | 0.05 |
| 25 | change | arm.R.sleeve_80_fallback | 272 | 272 | 1 | 0 | 0.5 |
| 26 | step | arm.R.sleeve_80_fallback | 273 | 273 | 0 | 1 | 0.5 |
| 27 | change | arm.R.wrist_angle_deg | 243–248 | 244 | 45.834 | 16.865 | 18 |
| 28 | reversal | arm.R.wrist_angle_deg | 243 | 243 | 16.576 | -3.6486 | 18 |
| 29 | change | arm.R.wrist_z | 241–249, 268, 273, 279–280 | 244 | 2.4868 | 2.1673 | 0.05 |
| 30 | reversal | arm.R.wrist_z | 241–242, 248–250, 268–269 | 242 | 0.10049 | -0.039903 | 0.05 |
| 31 | step | arm.R.wrist_z | 267, 277 | 267 | -0.023149 | -0.06316 | 0.05 |
| 32 | change | boot.L.sole.ground_z | 274–277 | 275 | 0.055541 | 0.086317 | 0.015 |
| 33 | step | boot.L.sole.ground_z | 277–278 | 278 | -0.0021768 | -0.022791 | 0.015 |
| 34 | change | boot.L.sole.top_z | 274–277 | 275 | 0.13398 | 0.16476 | 0.015 |
| 35 | step | boot.L.sole.top_z | 277–278 | 278 | -0.0021769 | -0.022791 | 0.015 |
| 36 | change | boot.L.sole.world_x | 274–276 | 275 | 0.76159 | 0.73238 | 0.015 |
| 37 | step | boot.L.sole.world_x | 276–277 | 277 | 0.010853 | 0.02204 | 0.018353 |
| 38 | unverified | hips.hem.depth | 250–272 | 250 | 1.3621 | unknown | unknown |
| 39 | change | hips.hem.drop.right_front | 248–251 | 249 | 0.45704 | 0.39627 | 0.04 |
| 40 | unverified | hips.hem.min_radius | 250–272 | 250 | 0.61342 | unknown | unknown |
| 41 | unverified | hips.hem.off_center | 250–272 | 250 | 0.102 | unknown | unknown |
| 42 | unverified | hips.hem.width | 250–272 | 250 | 1.9877 | unknown | unknown |
| 43 | change | leg.L.calf.min_radius | 249–252 | 250 | 0.24562 | 0.18996 | 0.034387 |
| 44 | change | leg.R.calf.min_radius | 275–278 | 277 | 0.22131 | 0.15371 | 0.030983 |
| 45 | step | leg.R.calf.min_radius | 278–279 | 278 | 0.038189 | 0.068428 | 0.056354 |
| 46 | change | leg.R.calf.off_center | 277 | 277 | 0.12159 | 0.18289 | 0.05 |
| 47 | step | leg.R.calf.off_center | 278 | 278 | -0.033683 | -0.061951 | 0.058683 |
| 48 | change | leg.R.cuff_overlap | 275–276 | 276 | 0.25941 | 0.32459 | 0.04 |
| 49 | step | leg.R.cuff_overlap | 277 | 277 | 4.805e-07 | -0.065176 | 0.04 |
| 50 | change | rig.Elbow.L.turn_deg | 250, 252, 271–272, 274 | 271 | 27.902 | 0.31711 | 15 |
| 51 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 250–252 | 250 | 298.16 | 987.04 | 450 |
| 52 | step | rig.Elbow.L.turn_deg | 250 | 250 | 4.0022 | 25.573 | 15 |
| 53 | reversal | rig.Elbow.L.turn_deg | 252 | 252 | 25.112 | -4.1959 | 15 |
| 54 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 242, 269 | 269 | 414.01 | 685.8 | 450 |
| 55 | change | rig.Elbow.R.turn_deg | 268 | 268 | 22.943 | 7.2335 | 15 |
| 56 | reversal | rig.Elbow.R.turn_deg | 269 | 269 | -9.1425 | 15.626 | 15 |
| 57 | angular speed (deg/s) | rig.Hand.L.turn_deg | 251 | 251 | 52.873 | 467.79 | 450 |
| 58 | reversal | rig.Hand.L.turn_deg | 253 | 253 | 13.391 | -5.3411 | 15 |
| 59 | change | rig.Hand.L.turn_deg | 271–272, 274 | 271 | 30.578 | 0.28832 | 15 |
| 60 | angular speed (deg/s) | rig.Hand.R.turn_deg | 242, 269–270, 276 | 269 | 490.28 | 635.39 | 450 |
| 61 | reversal | rig.Hand.R.turn_deg | 269 | 269 | -4.2948 | 10.955 | 15 |
| 62 | change | rig.Hem.R.socket | 247–251, 275 | 249 | 0.11025 | 0.20475 | 0.05 |
| 63 | change | rig.Pelvis.socket | 248–250, 274–278 | 276 | 0.20041 | 0.31688 | 0.05 |
| 64 | step | rig.Pelvis.socket | 278–279 | 278 | -0.059729 | -0.099052 | 0.084729 |
| 65 | change | rig.Satchel.socket | 250–252, 274–277 | 276 | 0.25348 | 0.39483 | 0.05 |
| 66 | step | rig.Satchel.socket | 277 | 277 | -0.068278 | -0.13995 | 0.093278 |
| 67 | reversal | rig.Satchel.socket | 278 | 278 | 0.019451 | -0.069366 | 0.05 |
| 68 | angular speed (deg/s) | rig.Shin.L.turn_deg | 262 | 262 | 589.54 | 589.54 | 450 |
| 69 | angular speed (deg/s) | rig.Shin.R.turn_deg | 261–262, 277–278 | 261 | 525.53 | 525.53 | 450 |
| 70 | change | rig.Shoulder.L.socket | 274–293 | 284 | 0.14448 | 2.3868e-07 | 0.05 |
| 71 | change | rig.Shoulder.L.turn_deg | 250 | 250 | 7.4971 | 24.958 | 15 |
| 72 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 250–252, 261–263 | 250 | 224.91 | 748.75 | 450 |
| 73 | step | rig.Shoulder.L.turn_deg | 250 | 250 | 4.1775 | 16.883 | 15 |
| 74 | reversal | rig.Shoulder.L.turn_deg | 252 | 252 | 17.933 | -3.2645 | 15 |
| 75 | reversal | rig.Shoulder.R.turn_deg | 268 | 268 | 9.2376 | -7.784 | 15 |
| 76 | shared risk | upper.collar.intersects.tunic | 239–262 | 239 | 1 | 1 | 0.5 |
| 77 | change | upper.collar.intersects.tunic | 263, 274–293 | 263 | 0 | 1 | 0.5 |
| 78 | new risk | upper.collar.intersects.tunic | 263 | 263 | 0 | 1 | 0.5 |
| 79 | step | upper.collar.intersects.tunic | 264 | 264 | 0 | -1 | 0.5 |
| 80 | change | upper.eye.L.center_x | 242–245, 258–259, 273–275 | 258 | 0.59042 | 0.50218 | 0.04 |
| 81 | step | upper.eye.L.center_x | 258 | 258 | -0.03515 | -0.087993 | 0.05515 |
| 82 | change | upper.eye.L.center_y | 241–248, 273–282 | 242 | 0.82124 | 0.74999 | 0.04 |
| 83 | change | upper.eye.L.span_y | 268–272 | 270 | 0.093666 | 0.50707 | 0.02 |
| 84 | change | upper.eye.R.center_x | 242–245, 258, 273–274, 287–293 | 273 | -0.62437 | -0.68077 | 0.04 |
| 85 | change | upper.eye.R.center_y | 241–248, 273–282 | 242 | 0.82124 | 0.74985 | 0.04 |
| 86 | change | upper.eye.R.span_y | 268–272 | 270 | 0.093576 | 0.50707 | 0.02 |
| 87 | change | upper.grip.intersects.hood | 272–276 | 272 | 1 | 0 | 0.5 |
| 88 | change | upper.guard.intersects.hood | 272–275 | 272 | 1 | 0 | 0.5 |
| 89 | change | upper.neck.max_edge | 246–247 | 247 | 0.22736 | 0.29522 | 0.056841 |
| 90 | change | upper.satchel.intersects.tunic | 275 | 275 | 0 | 1 | 0.5 |
| 91 | step | upper.satchel.intersects.tunic | 276 | 276 | 0 | -1 | 0.5 |
| 92 | change | upper.scarf.high.intersects.hood | 242–248, 284–293 | 242 | 1 | 0 | 0.5 |
| 93 | change | upper.strap.front.center_x | 244–246, 253–254, 257, 262–263, 273–275 | 274 | 0.07599 | -0.023533 | 0.04 |
| 94 | step | upper.strap.front.center_x | 244–245, 253, 258, 264, 266, 276 | 276 | -0.0017315 | 0.089363 | 0.04 |
| 95 | change | upper.strap.front.center_y | 244–246, 252–253, 257, 262 | 253 | 0.67642 | 0.58845 | 0.04 |
| 96 | step | upper.strap.front.center_y | 244, 252, 258, 264 | 258 | 0.051881 | 0.094021 | 0.071881 |
| 97 | reversal | upper.strap.front.center_y | 253 | 253 | 0.0043186 | -0.043524 | 0.04 |
| 98 | change | upper.strap.front.max_edge | 242, 251–252, 254–255, 257, 262–263, 272–273 | 242 | 0.032933 | 0.09984 | 0.015 |
| 99 | step | upper.strap.front.max_edge | 242, 258, 273–274 | 242 | -1.0341e-05 | 0.066897 | 0.015 |
| 100 | reversal | upper.strap.front.max_edge | 248, 251, 253–254, 264 | 254 | 0.02554 | -0.053076 | 0.036817 |
| 101 | change | upper.strap.rear.center_x | 273, 275–276 | 275 | -0.28497 | -0.45857 | 0.04 |
| 102 | reversal | upper.strap.rear.center_x | 273, 275, 277 | 275 | 0.18051 | -0.017682 | 0.04 |
| 103 | step | upper.strap.rear.center_x | 274, 276 | 276 | 0.08391 | 0.1736 | 0.10391 |
| 104 | change | upper.strap.rear.center_y | 275 | 275 | 0.53049 | 0.48003 | 0.04 |
| 105 | reversal | upper.strap.rear.center_y | 275 | 275 | 0.05283 | -0.011367 | 0.04 |
| 106 | step | upper.strap.rear.center_y | 276 | 276 | 0.017875 | 0.051665 | 0.04 |
| 107 | change | upper.strap.rear.center_z | 274–276 | 275 | -0.12066 | -0.021697 | 0.04 |
| 108 | reversal | upper.strap.rear.center_z | 275, 277 | 275 | -0.1068 | 0.03956 | 0.04 |
| 109 | step | upper.strap.rear.center_z | 276 | 276 | -0.062416 | -0.095128 | 0.082416 |
| 110 | change | upper.strap.rear.max_edge | 274, 276, 279–282 | 280 | 0.037457 | 0.077891 | 0.015 |
| 111 | step | upper.strap.rear.max_edge | 275, 282–283 | 283 | 0.00063761 | -0.022016 | 0.015 |
| 112 | reversal | upper.strap.rear.max_edge | 279 | 279 | -0.021848 | 0.0025008 | 0.015 |
| 113 | change | upper.tip.intersects.hood | 272–275 | 272 | 1 | 0 | 0.5 |
