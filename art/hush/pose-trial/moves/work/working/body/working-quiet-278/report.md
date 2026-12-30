# Whole-body comparison

Frames 279–333 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-278.blend

Candidate ..\..\reach-working-quiet-278.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 291, 313–333 | 321 | 0.47799 | 0.30219 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 290–291 | 290 | 0.018015 | 0.085643 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 290 | 290 | 0.010405 | 0.057134 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 288–292, 318–333 | 289 | 156.08 | 129.1 | 15 |
| 5 | change | arm.L.elbow_z | 287–289, 291, 293–294, 312–333 | 321 | 2.3206 | 2.0403 | 0.05 |
| 6 | step | arm.L.elbow_z | 288, 293 | 293 | -0.016829 | -0.067666 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 290–292 | 290 | -0.057152 | 0.079304 | 0.05 |
| 8 | change | arm.L.glove_length | 290 | 290 | 0.75641 | 0.84204 | 0.075641 |
| 9 | reversal | arm.L.glove_length | 290 | 290 | -0.025076 | 0.085131 | 0.078149 |
| 10 | change | arm.L.shoulder_offset | 314–333 | 326 | 0.14448 | 7.4506e-09 | 0.055 |
| 11 | change | arm.L.sleeve_80_area | 291 | 291 | 0.21038 | 0.17612 | 0.033661 |
| 12 | step | arm.L.sleeve_80_area | 291 | 291 | 0.0015089 | -0.056995 | 0.033661 |
| 13 | step | arm.L.sleeve_80_aspect | 291 | 291 | 0.011213 | -0.24308 | 0.19553 |
| 14 | change | arm.L.sleeve_80_fallback | 291 | 291 | 0 | 1 | 0.5 |
| 15 | step | arm.L.sleeve_80_fallback | 291 | 291 | 0 | 1 | 0.5 |
| 16 | change | arm.L.wrist_angle_deg | 290–291 | 291 | 6.7143 | 31.749 | 18 |
| 17 | reversal | arm.L.wrist_angle_deg | 290 | 290 | -7.9774 | 25.126 | 18 |
| 18 | change | arm.L.wrist_z | 286–294, 311–333 | 321 | 2.6148 | 1.8178 | 0.05 |
| 19 | step | arm.L.wrist_z | 287 | 287 | -0.013351 | -0.06008 | 0.05 |
| 20 | reversal | arm.L.wrist_z | 316–319 | 316 | 0.074538 | -0.014864 | 0.05 |
| 21 | change | arm.R.elbow_angle_deg | 282–286 | 284 | 140.97 | 172 | 15 |
| 22 | angular speed (deg/s) | arm.R.elbow_angle_deg | 316 | 316 | 378.9 | 512.47 | 450 |
| 23 | change | arm.R.elbow_z | 286–289, 314–317 | 315 | 1.8265 | 1.7112 | 0.05 |
| 24 | step | arm.R.elbow_z | 307, 317–319 | 318 | 0.053333 | 0.092305 | 0.078333 |
| 25 | reversal | arm.R.elbow_z | 314 | 314 | 0.074643 | -0.0092866 | 0.05 |
| 26 | reversal | arm.R.sleeve_80_area | 316 | 316 | -0.012047 | 0.022322 | 0.033289 |
| 27 | change | arm.R.sleeve_80_fallback | 312, 315 | 312 | 1 | 0 | 0.5 |
| 28 | step | arm.R.sleeve_80_fallback | 313, 316 | 313 | 0 | 1 | 0.5 |
| 29 | change | arm.R.wrist_z | 282–289, 320 | 287 | 2.6294 | 2.3927 | 0.05 |
| 30 | reversal | arm.R.wrist_z | 282 | 282 | 0.05137 | -0.096716 | 0.05 |
| 31 | step | arm.R.wrist_z | 307, 317–318 | 317 | 0.04303 | 0.074571 | 0.06803 |
| 32 | change | boot.L.sole.ground_z | 314–316 | 315 | 0.042383 | 0.084876 | 0.015 |
| 33 | step | boot.L.sole.ground_z | 317 | 317 | 7.7486e-07 | -0.042329 | 0.015 |
| 34 | change | boot.L.sole.top_z | 314–316 | 315 | 0.12083 | 0.16332 | 0.015 |
| 35 | step | boot.L.sole.top_z | 317 | 317 | 7.0472e-07 | -0.042329 | 0.015 |
| 36 | change | boot.L.sole.world_x | 314–316 | 315 | 0.77123 | 0.73617 | 0.015 |
| 37 | step | boot.L.sole.world_x | 316–317 | 317 | 4.1837e-08 | 0.023801 | 0.015 |
| 38 | unverified | hips.hem.depth | 300–305 | 300 | unknown | unknown | unknown |
| 39 | change | hips.hem.drop.right_front | 287–292 | 289 | 0.46412 | 0.3822 | 0.04 |
| 40 | unverified | hips.hem.min_radius | 300–305 | 300 | unknown | unknown | unknown |
| 41 | change | hips.hem.off_center | 288–289 | 288 | 0.042303 | 0.096376 | 0.05 |
| 42 | unverified | hips.hem.off_center | 300–305 | 300 | unknown | unknown | unknown |
| 43 | unverified | hips.hem.width | 300–305 | 300 | unknown | unknown | unknown |
| 44 | change | leg.L.calf.min_radius | 289–291 | 290 | 0.23293 | 0.18692 | 0.03261 |
| 45 | change | leg.R.calf.min_radius | 315–317 | 317 | 0.23141 | 0.16159 | 0.032398 |
| 46 | step | leg.R.calf.min_radius | 318 | 318 | 0.032319 | 0.069572 | 0.05078 |
| 47 | change | leg.R.calf.off_center | 317 | 317 | 0.1128 | 0.18103 | 0.05 |
| 48 | step | leg.R.calf.off_center | 318 | 318 | -0.028368 | -0.067678 | 0.053368 |
| 49 | change | leg.R.calf.width | 313 | 313 | 0.63074 | 0.43868 | 0.063074 |
| 50 | step | leg.R.calf.width | 313–314 | 313 | -0.00068219 | -0.19274 | 0.063142 |
| 51 | change | leg.R.cuff_overlap | 315–316 | 316 | 0.25941 | 0.32303 | 0.04 |
| 52 | step | leg.R.cuff_overlap | 317 | 317 | -5.9341e-09 | -0.063619 | 0.04 |
| 53 | reversal | leg.R.thigh.depth | 317 | 317 | 0.036574 | -0.051571 | 0.073914 |
| 54 | change | rig.Elbow.L.turn_deg | 290, 292, 311–312 | 311 | 28.055 | 0.35914 | 15 |
| 55 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 290–292 | 290 | 304.62 | 1019.5 | 450 |
| 56 | step | rig.Elbow.L.turn_deg | 290 | 290 | 3.5148 | 25.62 | 15 |
| 57 | reversal | rig.Elbow.L.turn_deg | 291 | 291 | 2.8006 | -16.193 | 15 |
| 58 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 309 | 309 | 182.56 | 540.33 | 450 |
| 59 | reversal | rig.Elbow.R.turn_deg | 309 | 309 | -11.576 | 8.6464 | 15 |
| 60 | change | rig.Hand.L.turn_deg | 291, 311–312, 314 | 311 | 31.065 | 0.34811 | 15 |
| 61 | angular speed (deg/s) | rig.Hand.L.turn_deg | 291 | 291 | 46.699 | 504.78 | 450 |
| 62 | reversal | rig.Hand.L.turn_deg | 293 | 293 | 12.404 | -5.6707 | 15 |
| 63 | angular speed (deg/s) | rig.Hand.R.turn_deg | 309, 316 | 309 | 204.15 | 514.11 | 450 |
| 64 | reversal | rig.Hand.R.turn_deg | 309 | 309 | -9.9489 | 7.7165 | 15 |
| 65 | change | rig.Hem.R.socket | 287–292 | 289 | 0.10139 | 0.22344 | 0.05 |
| 66 | step | rig.Hem.R.socket | 288 | 288 | 0.017886 | 0.050565 | 0.05 |
| 67 | change | rig.Pelvis.socket | 314–318 | 316 | 0.22425 | 0.35149 | 0.05 |
| 68 | step | rig.Pelvis.socket | 318–319 | 318 | -0.061339 | -0.10584 | 0.086339 |
| 69 | change | rig.Satchel.socket | 289–293, 314–316 | 315 | 0.3601 | 0.49804 | 0.05 |
| 70 | step | rig.Satchel.socket | 317 | 317 | -0.035791 | -0.12841 | 0.060791 |
| 71 | reversal | rig.Satchel.socket | 318 | 318 | 0.040083 | -0.035962 | 0.05 |
| 72 | angular speed (deg/s) | rig.Shin.L.turn_deg | 302 | 302 | 716.95 | 716.95 | 450 |
| 73 | reversal | rig.Shin.L.turn_deg | 318 | 318 | -8.8798 | 6.323 | 15 |
| 74 | angular speed (deg/s) | rig.Shin.R.turn_deg | 301–302, 316–318 | 302 | 534.2 | 534.2 | 450 |
| 75 | change | rig.Shoulder.L.socket | 314–333 | 326 | 0.14448 | 7.4506e-09 | 0.05 |
| 76 | change | rig.Shoulder.L.turn_deg | 290 | 290 | 8.7613 | 24.52 | 15 |
| 77 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 290–292, 301–303 | 290 | 262.84 | 735.6 | 450 |
| 78 | step | rig.Shoulder.L.turn_deg | 290 | 290 | 4.7564 | 15.334 | 15 |
| 79 | shared risk | upper.collar.intersects.tunic | 279–302 | 279 | 1 | 1 | 0.5 |
| 80 | change | upper.collar.intersects.tunic | 303, 314–333 | 303 | 0 | 1 | 0.5 |
| 81 | new risk | upper.collar.intersects.tunic | 303 | 303 | 0 | 1 | 0.5 |
| 82 | step | upper.collar.intersects.tunic | 304 | 304 | 0 | -1 | 0.5 |
| 83 | change | upper.cuff.R.intersects.hood | 299 | 299 | 0 | 1 | 0.5 |
| 84 | new risk | upper.cuff.R.intersects.hood | 299 | 299 | 0 | 1 | 0.5 |
| 85 | step | upper.cuff.R.intersects.hood | 299 | 299 | 0 | 1 | 0.5 |
| 86 | shared risk | upper.cuff.R.intersects.hood | 300 | 300 | 1 | 1 | 0.5 |
| 87 | change | upper.eye.L.center_x | 298–299, 312–313 | 299 | 0.5536 | 0.49188 | 0.04 |
| 88 | change | upper.eye.L.center_y | 281–287, 313–322 | 285 | 0.82498 | 0.75083 | 0.04 |
| 89 | change | upper.eye.L.span_y | 286–290, 308–312 | 310 | 0.093693 | 0.50707 | 0.02 |
| 90 | change | upper.eye.R.center_x | 281–282, 285–289, 312, 315–319, 325–333 | 287 | -0.61332 | -0.53752 | 0.04 |
| 91 | step | upper.eye.R.center_x | 314–315 | 315 | 0.0001653 | 0.043627 | 0.04 |
| 92 | change | upper.eye.R.center_y | 281–287, 313–322 | 285 | 0.82498 | 0.75024 | 0.04 |
| 93 | change | upper.eye.R.span_y | 286–290, 308–312 | 288 | 0.093377 | 0.51243 | 0.02 |
| 94 | change | upper.grip.intersects.hood | 312–316 | 312 | 1 | 0 | 0.5 |
| 95 | change | upper.guard.intersects.hood | 312–315 | 312 | 1 | 0 | 0.5 |
| 96 | change | upper.satchel.intersects.tunic | 315 | 315 | 0 | 1 | 0.5 |
| 97 | step | upper.satchel.intersects.tunic | 316 | 316 | 0 | -1 | 0.5 |
| 98 | change | upper.scarf.high.intersects.hood | 283–288, 318–333 | 283 | 1 | 0 | 0.5 |
| 99 | change | upper.strap.front.center_x | 285–286, 292–293, 303, 313–315 | 285 | 0.14918 | 0.24459 | 0.04 |
| 100 | step | upper.strap.front.center_x | 285, 292, 299, 304 | 285 | -0.0013302 | 0.093259 | 0.04 |
| 101 | reversal | upper.strap.front.center_x | 313, 316 | 316 | -0.0072797 | 0.06648 | 0.04 |
| 102 | change | upper.strap.front.center_y | 285–286, 292–293, 303 | 286 | 0.53248 | 0.61898 | 0.04 |
| 103 | step | upper.strap.front.center_y | 285, 292, 299, 304 | 285 | -0.00050089 | 0.078653 | 0.04 |
| 104 | change | upper.strap.front.intersects.strap.rear | 285–286, 289–291, 295, 298–300 | 285 | 1 | 0 | 0.5 |
| 105 | step | upper.strap.front.intersects.strap.rear | 285, 289, 295–296 | 285 | 0 | -1 | 0.5 |
| 106 | change | upper.strap.front.max_edge | 285, 293, 303, 313 | 285 | 0.03344 | 0.1091 | 0.015 |
| 107 | step | upper.strap.front.max_edge | 285, 314 | 285 | 3.8536e-05 | 0.075802 | 0.015 |
| 108 | reversal | upper.strap.front.max_edge | 293 | 293 | 0.0057447 | -0.048429 | 0.032323 |
| 109 | change | upper.strap.rear.center_x | 315–316, 320 | 315 | -0.28631 | -0.45059 | 0.04 |
| 110 | step | upper.strap.rear.center_x | 316–317 | 316 | 0.068363 | 0.17276 | 0.088363 |
| 111 | change | upper.strap.rear.center_y | 315 | 315 | 0.51929 | 0.47414 | 0.04 |
| 112 | reversal | upper.strap.rear.center_y | 315 | 315 | 0.050563 | -0.011004 | 0.04 |
| 113 | step | upper.strap.rear.center_y | 316 | 316 | 0.010367 | 0.0491 | 0.04 |
| 114 | change | upper.strap.rear.center_z | 314–316 | 315 | -0.12041 | -0.02018 | 0.04 |
| 115 | reversal | upper.strap.rear.center_z | 315, 317 | 315 | -0.10256 | 0.042651 | 0.04 |
| 116 | step | upper.strap.rear.center_z | 316 | 316 | -0.06138 | -0.10496 | 0.08138 |
| 117 | change | upper.strap.rear.max_edge | 291, 315 | 315 | 0.063032 | 0.10726 | 0.015758 |
| 118 | reversal | upper.strap.rear.max_edge | 315 | 315 | -0.029405 | 0.0020879 | 0.023109 |
| 119 | step | upper.strap.rear.max_edge | 316 | 316 | -0.0081305 | -0.048198 | 0.015758 |
| 120 | change | upper.tip.intersects.hood | 312–315 | 312 | 1 | 0 | 0.5 |
