# Whole-body comparison

Frames 100–154 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-099.blend

Candidate ..\..\reach-working-quiet-099.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 111–112, 134–154 | 142 | 0.47799 | 0.30267 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 110–112 | 111 | 0.016743 | 0.095704 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 110 | 110 | -0.0012419 | 0.038186 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 109–113, 140–154 | 110 | 156.15 | 129.42 | 15 |
| 5 | change | arm.L.elbow_z | 108, 111, 113–115, 133–154 | 142 | 2.4155 | 2.1219 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 109, 113 | 113 | 0.036694 | -0.054386 | 0.05 |
| 7 | change | arm.L.glove_length | 111 | 111 | 0.7612 | 0.85457 | 0.07612 |
| 8 | change | arm.L.shoulder_offset | 135–154 | 147 | 0.14448 | 5.9721e-08 | 0.055 |
| 9 | step | arm.L.sleeve_80_area | 111 | 111 | -0.0021274 | -0.043604 | 0.033781 |
| 10 | change | arm.L.sleeve_80_area | 112 | 112 | 0.2126 | 0.17613 | 0.034016 |
| 11 | change | arm.L.sleeve_80_fallback | 111–112 | 111 | 0 | 1 | 0.5 |
| 12 | step | arm.L.sleeve_80_fallback | 111 | 111 | 0 | 1 | 0.5 |
| 13 | reversal | arm.L.wrist_angle_deg | 110 | 110 | -4.2988 | 15.527 | 18 |
| 14 | change | arm.L.wrist_angle_deg | 111–112 | 111 | 8.4595 | 35.427 | 18 |
| 15 | change | arm.L.wrist_z | 107–115, 132–154 | 142 | 2.7234 | 1.9252 | 0.05 |
| 16 | step | arm.L.wrist_z | 108 | 108 | -0.0099213 | -0.058028 | 0.05 |
| 17 | reversal | arm.L.wrist_z | 138–140 | 138 | 0.064366 | -0.0059091 | 0.05 |
| 18 | change | arm.R.cuff_glove_radial_offset | 105–109 | 107 | 0.083254 | 0.031257 | 0.035 |
| 19 | change | arm.R.elbow_angle_deg | 129 | 129 | 152.66 | 137.21 | 15 |
| 20 | reversal | arm.R.elbow_angle_deg | 130 | 130 | -17.185 | 13.074 | 15 |
| 21 | angular speed (deg/s) | arm.R.elbow_angle_deg | 131, 137 | 131 | 227.6 | 479.78 | 450 |
| 22 | step | arm.R.elbow_angle_deg | 131 | 131 | -7.5867 | -15.993 | 15.087 |
| 23 | change | arm.R.elbow_z | 103–109, 129, 135–138 | 104 | 2.3996 | 2.2247 | 0.05 |
| 24 | reversal | arm.R.elbow_z | 103–104, 130, 135 | 130 | -0.056882 | 0.0638 | 0.05 |
| 25 | step | arm.R.elbow_z | 138–140 | 139 | 0.049681 | 0.083919 | 0.074681 |
| 26 | reversal | arm.R.sleeve_80_aspect | 130 | 130 | -0.11828 | 0.09441 | 0.20308 |
| 27 | change | arm.R.sleeve_80_fallback | 133 | 133 | 1 | 0 | 0.5 |
| 28 | step | arm.R.sleeve_80_fallback | 134 | 134 | 0 | 1 | 0.5 |
| 29 | reversal | arm.R.sleeve_80_width | 130 | 130 | 0.052348 | -0.04291 | 0.068781 |
| 30 | change | arm.R.wrist_angle_deg | 106–109 | 108 | 44.729 | 19.729 | 18 |
| 31 | change | arm.R.wrist_z | 103–110, 129, 134, 140–141 | 105 | 2.5872 | 2.2324 | 0.05 |
| 32 | reversal | arm.R.wrist_z | 103–104, 109–111, 130 | 103 | 0.091096 | -0.12135 | 0.05 |
| 33 | step | arm.R.wrist_z | 128, 138 | 138 | 0.035769 | 0.069111 | 0.060769 |
| 34 | change | boot.L.sole.ground_z | 135–138 | 137 | 0.02089 | 0.053666 | 0.015 |
| 35 | step | boot.L.sole.ground_z | 138–139 | 139 | 4.1723e-07 | -0.020309 | 0.015 |
| 36 | change | boot.L.sole.top_z | 135–138 | 137 | 0.099333 | 0.13211 | 0.015 |
| 37 | step | boot.L.sole.top_z | 138–139 | 139 | 3.5645e-07 | -0.020309 | 0.015 |
| 38 | change | boot.L.sole.world_x | 135–137 | 136 | 0.76278 | 0.73287 | 0.015 |
| 39 | step | boot.L.sole.world_x | 137–138 | 138 | 0.009861 | 0.022673 | 0.017361 |
| 40 | unverified | hips.hem.depth | 113–132 | 113 | 1.3898 | unknown | unknown |
| 41 | change | hips.hem.drop.right_front | 109–112 | 111 | 0.42195 | 0.36504 | 0.04 |
| 42 | unverified | hips.hem.min_radius | 113–132 | 113 | 0.57842 | unknown | unknown |
| 43 | change | hips.hem.off_center | 109 | 109 | 0.059558 | 0.11132 | 0.05 |
| 44 | unverified | hips.hem.off_center | 113–132 | 113 | 0.13661 | unknown | unknown |
| 45 | unverified | hips.hem.width | 113–132 | 113 | 1.9851 | unknown | unknown |
| 46 | change | leg.L.calf.min_radius | 110–113 | 111 | 0.23694 | 0.18262 | 0.033171 |
| 47 | change | leg.R.calf.min_radius | 136–138 | 138 | 0.23002 | 0.16155 | 0.032203 |
| 48 | step | leg.R.calf.min_radius | 139 | 139 | 0.033883 | 0.068905 | 0.052357 |
| 49 | change | leg.R.calf.off_center | 138 | 138 | 0.118 | 0.17972 | 0.05 |
| 50 | step | leg.R.calf.off_center | 139 | 139 | -0.031586 | -0.062375 | 0.056586 |
| 51 | change | leg.R.cuff_overlap | 136–137 | 137 | 0.25941 | 0.31924 | 0.04 |
| 52 | step | leg.R.cuff_overlap | 138 | 138 | 3.9955e-07 | -0.059831 | 0.04 |
| 53 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 109–110 | 109 | 70.682 | 476.37 | 450 |
| 54 | change | rig.Elbow.L.turn_deg | 113, 132–133, 135 | 132 | 27.951 | 0.32273 | 15 |
| 55 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 102–103, 130 | 130 | 406.59 | 756.33 | 450 |
| 56 | step | rig.Elbow.R.turn_deg | 104 | 104 | -2.8285 | -17.613 | 15 |
| 57 | change | rig.Elbow.R.turn_deg | 129 | 129 | 25.026 | 7.8738 | 15 |
| 58 | reversal | rig.Elbow.R.turn_deg | 130 | 130 | -11.473 | 17.337 | 15 |
| 59 | change | rig.Hand.L.turn_deg | 132–133, 135 | 132 | 30.758 | 0.23783 | 15 |
| 60 | angular speed (deg/s) | rig.Hand.R.turn_deg | 102–103, 130–131, 137 | 130 | 525.56 | 680.75 | 450 |
| 61 | step | rig.Hand.R.turn_deg | 102 | 102 | 2.0722 | 16.641 | 15 |
| 62 | change | rig.Hand.R.turn_deg | 103 | 103 | 3.3049 | 20.652 | 15 |
| 63 | reversal | rig.Hand.R.turn_deg | 104, 130 | 104 | 3.1163 | -17.52 | 15 |
| 64 | change | rig.Hem.R.socket | 108–112 | 110 | 0.12343 | 0.20957 | 0.05 |
| 65 | change | rig.Pelvis.socket | 110–111, 135–139 | 137 | 0.20529 | 0.32374 | 0.05 |
| 66 | step | rig.Pelvis.socket | 139–140 | 139 | -0.06046 | -0.10075 | 0.08546 |
| 67 | change | rig.Satchel.socket | 111–112, 135–138 | 137 | 0.26149 | 0.39821 | 0.05 |
| 68 | step | rig.Satchel.socket | 138 | 138 | -0.064579 | -0.1359 | 0.089579 |
| 69 | reversal | rig.Satchel.socket | 139 | 139 | 0.017292 | -0.066116 | 0.05 |
| 70 | angular speed (deg/s) | rig.Shin.L.turn_deg | 123 | 123 | 565.38 | 565.38 | 450 |
| 71 | angular speed (deg/s) | rig.Shin.R.turn_deg | 122–123, 138–139 | 122 | 525.9 | 525.9 | 450 |
| 72 | change | rig.Shoulder.L.socket | 135–154 | 147 | 0.14448 | 5.9721e-08 | 0.05 |
| 73 | change | rig.Shoulder.L.turn_deg | 113 | 113 | 28.381 | 5.9381 | 15 |
| 74 | reversal | rig.Shoulder.L.turn_deg | 114 | 114 | -16.693 | 3.2535 | 15 |
| 75 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 122–124 | 123 | 731.48 | 664.69 | 450 |
| 76 | reversal | rig.Shoulder.R.turn_deg | 129 | 129 | 11.485 | -5.7629 | 15 |
| 77 | shared risk | upper.collar.intersects.tunic | 100–123 | 100 | 1 | 1 | 0.5 |
| 78 | change | upper.collar.intersects.tunic | 124, 135–154 | 124 | 0 | 1 | 0.5 |
| 79 | new risk | upper.collar.intersects.tunic | 124 | 124 | 0 | 1 | 0.5 |
| 80 | step | upper.collar.intersects.tunic | 125 | 125 | 0 | -1 | 0.5 |
| 81 | change | upper.eye.L.center_x | 103–106, 119–120, 134–136 | 119 | 0.59121 | 0.51192 | 0.04 |
| 82 | step | upper.eye.L.center_x | 119 | 119 | -0.034364 | -0.079297 | 0.054364 |
| 83 | change | upper.eye.L.center_y | 102–108, 134–143 | 106 | 0.82498 | 0.75022 | 0.04 |
| 84 | change | upper.eye.L.span_y | 107–111 | 109 | 0.093377 | 0.50707 | 0.02 |
| 85 | change | upper.eye.R.center_x | 103–106, 119, 134–135, 145–154 | 105 | -0.61332 | -0.67163 | 0.04 |
| 86 | change | upper.eye.R.center_y | 102–108, 134–143 | 106 | 0.82498 | 0.75017 | 0.04 |
| 87 | change | upper.eye.R.span_y | 107–111 | 109 | 0.093377 | 0.50787 | 0.02 |
| 88 | change | upper.eye.R.span_z | 104–105, 135 | 105 | 0.23641 | 0.26628 | 0.028369 |
| 89 | change | upper.grip.intersects.hood | 133–137 | 133 | 1 | 0 | 0.5 |
| 90 | change | upper.guard.intersects.hood | 133–136 | 133 | 1 | 0 | 0.5 |
| 91 | change | upper.satchel.intersects.tunic | 136 | 136 | 0 | 1 | 0.5 |
| 92 | step | upper.satchel.intersects.tunic | 137 | 137 | 0 | -1 | 0.5 |
| 93 | change | upper.scarf.high.intersects.hood | 108, 145–154 | 108 | 1 | 0 | 0.5 |
| 94 | change | upper.strap.front.center_x | 110–114, 123–124, 135–136 | 136 | 0.15463 | 0.051529 | 0.04 |
| 95 | reversal | upper.strap.front.center_x | 110, 137 | 137 | -0.0062501 | 0.10483 | 0.04 |
| 96 | step | upper.strap.front.center_y | 106 | 106 | 0.032331 | 0.055313 | 0.052331 |
| 97 | reversal | upper.strap.front.center_y | 110, 137 | 137 | -0.037992 | 0.0091115 | 0.04 |
| 98 | change | upper.strap.front.center_y | 111–114 | 112 | 0.66643 | 0.6056 | 0.04 |
| 99 | change | upper.strap.front.intersects.strap.rear | 104–109 | 104 | 0 | 1 | 0.5 |
| 100 | reversal | upper.strap.front.intersects.strap.rear | 106, 108 | 106 | 1 | -1 | 0.5 |
| 101 | change | upper.strap.front.max_edge | 110, 116, 123–124, 127, 133–134 | 134 | 0.067142 | 0.15737 | 0.016785 |
| 102 | step | upper.strap.front.max_edge | 116, 122, 128, 135 | 135 | -0.01237 | -0.090515 | 0.01987 |
| 103 | reversal | upper.strap.front.max_edge | 120 | 120 | -0.013921 | 0.019979 | 0.030554 |
| 104 | change | upper.strap.rear.center_x | 136–137 | 136 | -0.27827 | -0.4351 | 0.04 |
| 105 | reversal | upper.strap.rear.center_x | 136 | 136 | 0.168 | -0.020485 | 0.04 |
| 106 | step | upper.strap.rear.center_x | 137–138 | 137 | 0.085344 | 0.16275 | 0.10534 |
| 107 | change | upper.strap.rear.center_y | 136 | 136 | 0.52968 | 0.48488 | 0.04 |
| 108 | reversal | upper.strap.rear.center_y | 136 | 136 | 0.047391 | -0.013953 | 0.04 |
| 109 | step | upper.strap.rear.center_y | 137 | 137 | 0.018504 | 0.047859 | 0.04 |
| 110 | change | upper.strap.rear.center_z | 136–137 | 136 | -0.11861 | 0.0075247 | 0.04 |
| 111 | reversal | upper.strap.rear.center_z | 136, 138 | 136 | -0.1169 | 0.047974 | 0.04 |
| 112 | step | upper.strap.rear.center_z | 137 | 137 | -0.071166 | -0.12782 | 0.091166 |
| 113 | change | upper.strap.rear.max_edge | 112, 136, 148–153 | 150 | 0.033176 | 0.062326 | 0.015 |
| 114 | step | upper.strap.rear.max_edge | 137, 154 | 154 | -1.0146e-05 | -0.022245 | 0.015 |
| 115 | reversal | upper.strap.rear.max_edge | 148 | 148 | -0.017338 | 0.001557 | 0.015 |
| 116 | change | upper.tip.intersects.hood | 133–136 | 133 | 1 | 0 | 0.5 |
