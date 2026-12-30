# Whole-body comparison

Frames 279–333 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-278.blend

Candidate ..\..\reach-working-attention-278.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 313–333 | 321 | 0.30219 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 290–291 | 290 | 0.085643 | 0.018015 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 292 | 292 | -0.0022535 | 0.06022 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 288–292, 318–333 | 289 | 129.1 | 156.08 | 15 |
| 5 | angular speed (deg/s) | arm.L.elbow_angle_deg | 290 | 290 | 260.25 | 450.64 | 450 |
| 6 | change | arm.L.elbow_z | 287–289, 291, 293–294, 312–333 | 321 | 2.0403 | 2.3206 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 290–292 | 290 | 0.079304 | -0.057152 | 0.05 |
| 8 | step | arm.L.elbow_z | 295 | 295 | -0.023304 | -0.05964 | 0.05 |
| 9 | change | arm.L.glove_length | 290 | 290 | 0.84204 | 0.75641 | 0.084204 |
| 10 | reversal | arm.L.glove_length | 290 | 290 | 0.085131 | -0.025076 | 0.084204 |
| 11 | change | arm.L.shoulder_offset | 314–333 | 326 | 7.4506e-09 | 0.14448 | 0.055 |
| 12 | change | arm.L.sleeve_50_area | 324–333 | 329 | 0.2189 | 0.25432 | 0.035024 |
| 13 | change | arm.L.sleeve_80_area | 291 | 291 | 0.17612 | 0.21038 | 0.028179 |
| 14 | step | arm.L.sleeve_80_area | 292 | 292 | -3.9372e-05 | -0.034177 | 0.028179 |
| 15 | change | arm.L.sleeve_80_fallback | 291 | 291 | 1 | 0 | 0.5 |
| 16 | step | arm.L.sleeve_80_fallback | 292 | 292 | 0 | 1 | 0.5 |
| 17 | change | arm.L.wrist_angle_deg | 290–291 | 291 | 31.749 | 6.7143 | 18 |
| 18 | reversal | arm.L.wrist_angle_deg | 290 | 290 | 25.126 | -7.9774 | 18 |
| 19 | step | arm.L.wrist_angle_deg | 292 | 292 | 0.76453 | 27.813 | 18 |
| 20 | change | arm.L.wrist_z | 286–294, 311–333 | 321 | 1.8178 | 2.6148 | 0.05 |
| 21 | step | arm.L.wrist_z | 291–292, 295, 311–315 | 312 | 0.00014937 | 0.10911 | 0.05 |
| 22 | reversal | arm.L.wrist_z | 316–319 | 316 | -0.014864 | 0.074538 | 0.05 |
| 23 | change | arm.R.elbow_angle_deg | 282–286 | 284 | 172 | 140.97 | 15 |
| 24 | angular speed (deg/s) | arm.R.elbow_angle_deg | 282, 315 | 282 | 0.0019698 | 550.56 | 450 |
| 25 | step | arm.R.elbow_angle_deg | 282, 315 | 282 | -6.566e-05 | -18.352 | 15 |
| 26 | change | arm.R.elbow_z | 286–289, 314–317 | 315 | 1.7112 | 1.8265 | 0.05 |
| 27 | reversal | arm.R.elbow_z | 314 | 314 | -0.0092866 | 0.074643 | 0.05 |
| 28 | step | arm.R.elbow_z | 315 | 315 | 0.07558 | 0.12329 | 0.10058 |
| 29 | change | arm.R.sleeve_80_area | 315 | 315 | 0.17614 | 0.20806 | 0.028183 |
| 30 | step | arm.R.sleeve_80_area | 315 | 315 | 5.3956e-05 | 0.031947 | 0.028183 |
| 31 | reversal | arm.R.sleeve_80_area | 316 | 316 | 0.022322 | -0.012047 | 0.031755 |
| 32 | change | arm.R.sleeve_80_fallback | 312, 315 | 312 | 0 | 1 | 0.5 |
| 33 | step | arm.R.sleeve_80_fallback | 312, 315 | 312 | 0 | 1 | 0.5 |
| 34 | change | arm.R.wrist_z | 282–289, 320 | 287 | 2.3927 | 2.6294 | 0.05 |
| 35 | reversal | arm.R.wrist_z | 282 | 282 | -0.096716 | 0.05137 | 0.05 |
| 36 | step | arm.R.wrist_z | 289–290, 306, 315 | 289 | 0.00475 | -0.099376 | 0.05 |
| 37 | change | boot.L.sole.ground_z | 314–316 | 315 | 0.084876 | 0.042383 | 0.015 |
| 38 | step | boot.L.sole.ground_z | 314–315 | 314 | -0.0064076 | -0.026484 | 0.015 |
| 39 | change | boot.L.sole.top_z | 314–316 | 315 | 0.16332 | 0.12083 | 0.015 |
| 40 | step | boot.L.sole.top_z | 314–315 | 314 | -0.0064075 | -0.026484 | 0.015 |
| 41 | change | boot.L.sole.world_x | 314–316 | 315 | 0.73617 | 0.77123 | 0.015 |
| 42 | step | boot.L.sole.world_x | 314 | 314 | 0.0080037 | 0.028304 | 0.015504 |
| 43 | unverified | hips.hem.depth | 300–305 | 300 | unknown | unknown | unknown |
| 44 | change | hips.hem.drop.right_front | 287–292 | 289 | 0.3822 | 0.46412 | 0.04 |
| 45 | unverified | hips.hem.min_radius | 300–305 | 300 | unknown | unknown | unknown |
| 46 | change | hips.hem.off_center | 288–289 | 288 | 0.096376 | 0.042303 | 0.05 |
| 47 | unverified | hips.hem.off_center | 300–305 | 300 | unknown | unknown | unknown |
| 48 | unverified | hips.hem.width | 300–305 | 300 | unknown | unknown | unknown |
| 49 | change | leg.L.calf.min_radius | 288–291 | 290 | 0.18692 | 0.23293 | 0.026169 |
| 50 | change | leg.R.calf.min_radius | 315–318 | 317 | 0.16159 | 0.23141 | 0.022622 |
| 51 | step | leg.R.calf.min_radius | 315–317 | 316 | 0.029655 | 0.057598 | 0.039655 |
| 52 | change | leg.R.calf.off_center | 317 | 317 | 0.18103 | 0.1128 | 0.05 |
| 53 | change | leg.R.calf.width | 313 | 313 | 0.43868 | 0.63074 | 0.043868 |
| 54 | change | leg.R.cuff_overlap | 315–316 | 316 | 0.32303 | 0.25941 | 0.04 |
| 55 | step | leg.R.cuff_overlap | 315 | 315 | -0.017219 | -0.055767 | 0.04 |
| 56 | reversal | leg.R.thigh.depth | 317 | 317 | -0.051571 | 0.036574 | 0.075418 |
| 57 | change | rig.Elbow.L.turn_deg | 290, 292, 311–312 | 311 | 0.35914 | 28.055 | 15 |
| 58 | reversal | rig.Elbow.L.turn_deg | 291 | 291 | -16.193 | 2.8006 | 15 |
| 59 | new risk | rig.Elbow.L.turn_deg | 292 | 292 | 17.913 | 36 | 35 |
| 60 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 292–293, 302, 311–312, 314–316 | 292 | 537.38 | 1080 | 450 |
| 61 | step | rig.Elbow.L.turn_deg | 292–293, 311 | 292 | 0.12345 | 23.045 | 15 |
| 62 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 308, 314–315 | 308 | 280.94 | 529.85 | 450 |
| 63 | reversal | rig.Elbow.R.turn_deg | 309 | 309 | 8.6464 | -11.576 | 15 |
| 64 | change | rig.Hand.L.turn_deg | 291, 311–312, 314 | 311 | 0.34811 | 31.065 | 15 |
| 65 | angular speed (deg/s) | rig.Hand.L.turn_deg | 293, 311–312, 314–318 | 311 | 10.443 | 931.94 | 450 |
| 66 | reversal | rig.Hand.L.turn_deg | 293 | 293 | -5.6707 | 12.404 | 15 |
| 67 | step | rig.Hand.L.turn_deg | 311 | 311 | -0.18273 | 22.312 | 15 |
| 68 | angular speed (deg/s) | rig.Hand.R.turn_deg | 308, 315 | 315 | 381.04 | 503.76 | 450 |
| 69 | reversal | rig.Hand.R.turn_deg | 309 | 309 | 7.7165 | -9.9489 | 15 |
| 70 | change | rig.Hem.R.socket | 287–292 | 289 | 0.22344 | 0.10139 | 0.05 |
| 71 | change | rig.Pelvis.socket | 314–318 | 316 | 0.35149 | 0.22425 | 0.05 |
| 72 | step | rig.Pelvis.socket | 314–315 | 314 | -0.020858 | -0.076973 | 0.05 |
| 73 | change | rig.Satchel.socket | 289–293, 314–316 | 315 | 0.49804 | 0.3601 | 0.05 |
| 74 | step | rig.Satchel.socket | 314–315 | 314 | -0.020579 | -0.085816 | 0.05 |
| 75 | reversal | rig.Satchel.socket | 318 | 318 | -0.035962 | 0.040083 | 0.05 |
| 76 | angular speed (deg/s) | rig.Shin.L.turn_deg | 302 | 302 | 716.95 | 716.95 | 450 |
| 77 | reversal | rig.Shin.L.turn_deg | 318 | 318 | 6.323 | -8.8798 | 15 |
| 78 | angular speed (deg/s) | rig.Shin.R.turn_deg | 301–302, 315–317 | 302 | 534.2 | 534.2 | 450 |
| 79 | change | rig.Shoulder.L.socket | 314–333 | 326 | 7.4506e-09 | 0.14448 | 0.05 |
| 80 | change | rig.Shoulder.L.turn_deg | 290 | 290 | 24.52 | 8.7613 | 15 |
| 81 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 292, 300–303 | 292 | 520.11 | 757.47 | 450 |
| 82 | step | rig.Shoulder.L.turn_deg | 292 | 292 | 1.1482 | 15.121 | 15 |
| 83 | shared risk | upper.collar.intersects.tunic | 279–302 | 279 | 1 | 1 | 0.5 |
| 84 | change | upper.collar.intersects.tunic | 303, 314–333 | 303 | 1 | 0 | 0.5 |
| 85 | step | upper.collar.intersects.tunic | 303, 314 | 303 | 0 | -1 | 0.5 |
| 86 | new risk | upper.collar.intersects.tunic | 314–333 | 314 | 0 | 1 | 0.5 |
| 87 | change | upper.cuff.R.intersects.hood | 299 | 299 | 1 | 0 | 0.5 |
| 88 | shared risk | upper.cuff.R.intersects.hood | 300 | 300 | 1 | 1 | 0.5 |
| 89 | step | upper.cuff.R.intersects.hood | 300 | 300 | 0 | 1 | 0.5 |
| 90 | change | upper.eye.L.center_x | 298–299, 312–313 | 299 | 0.49188 | 0.5536 | 0.04 |
| 91 | step | upper.eye.L.center_x | 300 | 300 | -0.012996 | -0.051105 | 0.04 |
| 92 | change | upper.eye.L.center_y | 281–287, 313–322 | 285 | 0.75083 | 0.82498 | 0.04 |
| 93 | change | upper.eye.L.span_y | 286–290, 308–312, 316 | 310 | 0.50707 | 0.093693 | 0.060848 |
| 94 | step | upper.eye.L.span_y | 286–291, 308–313 | 312 | -2.4451e-07 | 0.1608 | 0.060848 |
| 95 | change | upper.eye.R.center_x | 281–282, 285–289, 312, 315–319, 325–333 | 287 | -0.53752 | -0.61332 | 0.04 |
| 96 | change | upper.eye.R.center_y | 281–287, 313–322 | 285 | 0.75024 | 0.82498 | 0.04 |
| 97 | change | upper.eye.R.span_y | 286–290, 308–312 | 288 | 0.51243 | 0.093377 | 0.061492 |
| 98 | step | upper.eye.R.span_y | 286–291, 308–313 | 312 | -2.4405e-07 | 0.1608 | 0.060848 |
| 99 | change | upper.grip.intersects.hood | 312–316 | 312 | 0 | 1 | 0.5 |
| 100 | new risk | upper.grip.intersects.hood | 312–316 | 312 | 0 | 1 | 0.5 |
| 101 | step | upper.grip.intersects.hood | 312, 317 | 312 | 0 | 1 | 0.5 |
| 102 | change | upper.guard.intersects.hood | 312–315 | 312 | 0 | 1 | 0.5 |
| 103 | new risk | upper.guard.intersects.hood | 312–315 | 312 | 0 | 1 | 0.5 |
| 104 | step | upper.guard.intersects.hood | 312, 316 | 312 | 0 | 1 | 0.5 |
| 105 | change | upper.satchel.intersects.tunic | 315 | 315 | 1 | 0 | 0.5 |
| 106 | step | upper.satchel.intersects.tunic | 315 | 315 | 0 | -1 | 0.5 |
| 107 | change | upper.scarf.high.intersects.hood | 283–288, 318–333 | 283 | 0 | 1 | 0.5 |
| 108 | new risk | upper.scarf.high.intersects.hood | 283–288, 318–333 | 283 | 0 | 1 | 0.5 |
| 109 | step | upper.scarf.high.intersects.hood | 283, 289, 318 | 283 | 0 | 1 | 0.5 |
| 110 | change | upper.strap.front.center_x | 285–286, 292–293, 303, 313–315 | 285 | 0.24459 | 0.14918 | 0.04 |
| 111 | step | upper.strap.front.center_x | 287, 293–294, 298, 303 | 294 | -0.0046318 | -0.066938 | 0.04 |
| 112 | reversal | upper.strap.front.center_x | 313, 316 | 316 | 0.06648 | -0.0072797 | 0.04 |
| 113 | change | upper.strap.front.center_y | 285–286, 292–293, 303 | 286 | 0.61898 | 0.53248 | 0.04 |
| 114 | step | upper.strap.front.center_y | 287, 294, 298, 303 | 298 | 0.053344 | 0.092197 | 0.073344 |
| 115 | change | upper.strap.front.intersects.strap.rear | 285–286, 289–291, 295, 298–300 | 285 | 0 | 1 | 0.5 |
| 116 | step | upper.strap.front.intersects.strap.rear | 287, 292, 298, 301 | 287 | 0 | -1 | 0.5 |
| 117 | change | upper.strap.front.max_edge | 285, 293, 303, 313 | 285 | 0.1091 | 0.03344 | 0.027275 |
| 118 | step | upper.strap.front.max_edge | 286, 294, 301 | 286 | 0.0059925 | 0.073428 | 0.028773 |
| 119 | reversal | upper.strap.front.max_edge | 293 | 293 | -0.048429 | 0.0057447 | 0.030268 |
| 120 | change | upper.strap.front.span_y | 316 | 316 | 0.99285 | 1.1199 | 0.11914 |
| 121 | change | upper.strap.rear.center_x | 315–316, 320 | 315 | -0.45059 | -0.28631 | 0.04 |
| 122 | step | upper.strap.rear.center_x | 315 | 315 | -0.0039672 | 0.18274 | 0.04 |
| 123 | change | upper.strap.rear.center_y | 315 | 315 | 0.47414 | 0.51929 | 0.04 |
| 124 | reversal | upper.strap.rear.center_y | 315 | 315 | -0.011004 | 0.050563 | 0.04 |
| 125 | change | upper.strap.rear.center_z | 314–316 | 315 | -0.02018 | -0.12041 | 0.04 |
| 126 | step | upper.strap.rear.center_z | 314 | 314 | 0.012232 | 0.04922 | 0.04 |
| 127 | reversal | upper.strap.rear.center_z | 315, 317 | 315 | 0.042651 | -0.10256 | 0.04 |
| 128 | change | upper.strap.rear.max_edge | 315 | 315 | 0.10726 | 0.063032 | 0.026815 |
| 129 | step | upper.strap.rear.max_edge | 315 | 315 | 0.0020879 | -0.029405 | 0.026815 |
| 130 | change | upper.tip.intersects.hood | 312–315 | 312 | 0 | 1 | 0.5 |
| 131 | new risk | upper.tip.intersects.hood | 312–315 | 312 | 0 | 1 | 0.5 |
| 132 | step | upper.tip.intersects.hood | 312, 316 | 312 | 0 | 1 | 0.5 |
