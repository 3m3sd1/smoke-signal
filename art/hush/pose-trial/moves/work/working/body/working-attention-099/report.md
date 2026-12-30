# Whole-body comparison

Frames 100–154 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-099.blend

Candidate ..\..\reach-working-attention-099.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 134–154 | 142 | 0.30267 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 110–112 | 111 | 0.095704 | 0.016743 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 113 | 113 | -0.0019841 | 0.054974 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 109–113, 140–154 | 110 | 129.42 | 156.15 | 15 |
| 5 | change | arm.L.elbow_z | 108, 111, 113–115, 133–154 | 142 | 2.1219 | 2.4155 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 109, 113 | 113 | -0.054386 | 0.036694 | 0.05 |
| 7 | step | arm.L.elbow_z | 111, 116, 136 | 116 | -0.024887 | -0.056832 | 0.05 |
| 8 | change | arm.L.glove_length | 111 | 111 | 0.85457 | 0.7612 | 0.085457 |
| 9 | change | arm.L.shoulder_offset | 135–154 | 147 | 5.9721e-08 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 139–154 | 149 | 0.21837 | 0.25431 | 0.034939 |
| 11 | change | arm.L.sleeve_80_area | 111–112 | 112 | 0.17613 | 0.2126 | 0.028181 |
| 12 | step | arm.L.sleeve_80_area | 113 | 113 | -3.5296e-05 | -0.036392 | 0.028181 |
| 13 | change | arm.L.sleeve_80_fallback | 111–112 | 111 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 113 | 113 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 110 | 110 | 15.527 | -4.2988 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 111–112 | 111 | 35.427 | 8.4595 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 113, 123 | 113 | -0.38002 | 24.891 | 18 |
| 18 | change | arm.L.wrist_z | 107–115, 132–154 | 142 | 1.9252 | 2.7234 | 0.05 |
| 19 | step | arm.L.wrist_z | 112, 116, 132–137 | 136 | 0.0086937 | 0.12138 | 0.05 |
| 20 | reversal | arm.L.wrist_z | 138–140 | 138 | -0.0059091 | 0.064366 | 0.05 |
| 21 | change | arm.R.cuff_glove_radial_offset | 105–109 | 107 | 0.031257 | 0.083254 | 0.035 |
| 22 | change | arm.R.elbow_angle_deg | 129 | 129 | 137.21 | 152.66 | 15 |
| 23 | angular speed (deg/s) | arm.R.elbow_angle_deg | 130, 136 | 130 | 392.21 | 515.54 | 450 |
| 24 | reversal | arm.R.elbow_angle_deg | 130 | 130 | 13.074 | -17.185 | 15 |
| 25 | step | arm.R.elbow_angle_deg | 136 | 136 | 4.0352 | 15.328 | 15 |
| 26 | change | arm.R.elbow_z | 103–109, 129, 135–138 | 104 | 2.2247 | 2.3996 | 0.05 |
| 27 | reversal | arm.R.elbow_z | 103–104, 130, 135 | 130 | 0.0638 | -0.056882 | 0.05 |
| 28 | step | arm.R.elbow_z | 129, 136 | 136 | 0.063104 | 0.10746 | 0.088104 |
| 29 | reversal | arm.R.sleeve_80_aspect | 130 | 130 | 0.09441 | -0.11828 | 0.1985 |
| 30 | change | arm.R.sleeve_80_fallback | 133 | 133 | 0 | 1 | 0.5 |
| 31 | step | arm.R.sleeve_80_fallback | 133 | 133 | 0 | 1 | 0.5 |
| 32 | reversal | arm.R.sleeve_80_width | 130 | 130 | -0.04291 | 0.052348 | 0.068847 |
| 33 | change | arm.R.wrist_angle_deg | 106–109 | 108 | 19.729 | 44.729 | 18 |
| 34 | change | arm.R.wrist_z | 103–110, 129, 134, 140–141 | 105 | 2.2324 | 2.5872 | 0.05 |
| 35 | reversal | arm.R.wrist_z | 103–104, 109–111, 130 | 103 | -0.12135 | 0.091096 | 0.05 |
| 36 | step | arm.R.wrist_z | 129 | 129 | 0.0033662 | 0.050801 | 0.05 |
| 37 | change | boot.L.sole.ground_z | 135–138 | 137 | 0.053666 | 0.02089 | 0.015 |
| 38 | step | boot.L.sole.ground_z | 135–136 | 135 | -0.0044926 | -0.019881 | 0.015 |
| 39 | change | boot.L.sole.top_z | 135–138 | 137 | 0.13211 | 0.099333 | 0.015 |
| 40 | step | boot.L.sole.top_z | 135–136 | 135 | -0.0044926 | -0.019881 | 0.015 |
| 41 | change | boot.L.sole.world_x | 135–137 | 136 | 0.73287 | 0.76278 | 0.015 |
| 42 | step | boot.L.sole.world_x | 135 | 135 | 0.0063035 | 0.02328 | 0.015 |
| 43 | unverified | hips.hem.depth | 113–132 | 113 | unknown | 1.3898 | unknown |
| 44 | change | hips.hem.drop.right_front | 109–112 | 111 | 0.36504 | 0.42195 | 0.04 |
| 45 | unverified | hips.hem.min_radius | 113–132 | 113 | unknown | 0.57842 | unknown |
| 46 | change | hips.hem.off_center | 109 | 109 | 0.11132 | 0.059558 | 0.05 |
| 47 | unverified | hips.hem.off_center | 113–132 | 113 | unknown | 0.13661 | unknown |
| 48 | unverified | hips.hem.width | 113–132 | 113 | unknown | 1.9851 | unknown |
| 49 | change | leg.L.calf.min_radius | 109–113 | 111 | 0.18262 | 0.23694 | 0.025566 |
| 50 | step | leg.L.calf.min_radius | 113 | 113 | -0.011693 | -0.026203 | 0.023392 |
| 51 | change | leg.R.calf.min_radius | 136–139 | 138 | 0.16155 | 0.23002 | 0.022617 |
| 52 | step | leg.R.calf.min_radius | 136–138 | 137 | 0.02892 | 0.052749 | 0.03892 |
| 53 | change | leg.R.calf.off_center | 138 | 138 | 0.17972 | 0.118 | 0.05 |
| 54 | change | leg.R.cuff_overlap | 136–137 | 137 | 0.31924 | 0.25941 | 0.04 |
| 55 | step | leg.R.cuff_overlap | 136 | 136 | -0.017673 | -0.051664 | 0.04 |
| 56 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 112–113, 123, 132–133, 135–138 | 113 | 289.28 | 1037.2 | 450 |
| 57 | change | rig.Elbow.L.turn_deg | 113, 132–133, 135 | 132 | 0.32273 | 27.951 | 15 |
| 58 | step | rig.Elbow.L.turn_deg | 113–114, 132 | 114 | -2.9542 | -20.724 | 15 |
| 59 | change | rig.Elbow.R.turn_deg | 129 | 129 | 7.8738 | 25.026 | 15 |
| 60 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 129, 135 | 129 | 236.21 | 750.77 | 450 |
| 61 | step | rig.Elbow.R.turn_deg | 129 | 129 | 0.33224 | 21.586 | 15 |
| 62 | reversal | rig.Elbow.R.turn_deg | 130 | 130 | 17.337 | -11.473 | 15 |
| 63 | angular speed (deg/s) | rig.Hand.L.turn_deg | 114, 132–133, 135–139 | 132 | 7.135 | 922.73 | 450 |
| 64 | change | rig.Hand.L.turn_deg | 132–133, 135 | 132 | 0.23783 | 30.758 | 15 |
| 65 | step | rig.Hand.L.turn_deg | 132 | 132 | -0.15543 | 22.079 | 15 |
| 66 | change | rig.Hand.R.turn_deg | 103 | 103 | 20.652 | 3.3049 | 15 |
| 67 | reversal | rig.Hand.R.turn_deg | 104, 130 | 104 | -17.52 | 3.1163 | 15 |
| 68 | angular speed (deg/s) | rig.Hand.R.turn_deg | 129–130, 136 | 129 | 312.85 | 662.48 | 450 |
| 69 | step | rig.Hand.R.turn_deg | 129 | 129 | 7.7111 | 15.671 | 15.211 |
| 70 | change | rig.Hem.R.socket | 108–112 | 110 | 0.20957 | 0.12343 | 0.05 |
| 71 | change | rig.Pelvis.socket | 110–111, 135–139 | 137 | 0.32374 | 0.20529 | 0.05 |
| 72 | step | rig.Pelvis.socket | 135–136 | 135 | -0.017172 | -0.068077 | 0.05 |
| 73 | change | rig.Satchel.socket | 111–112, 135–138 | 137 | 0.39821 | 0.26149 | 0.05 |
| 74 | step | rig.Satchel.socket | 135–136 | 135 | -0.017519 | -0.080121 | 0.05 |
| 75 | reversal | rig.Satchel.socket | 139 | 139 | -0.066116 | 0.017292 | 0.05 |
| 76 | angular speed (deg/s) | rig.Shin.L.turn_deg | 123 | 123 | 565.38 | 565.38 | 450 |
| 77 | angular speed (deg/s) | rig.Shin.R.turn_deg | 122–123, 137–138 | 122 | 525.9 | 525.9 | 450 |
| 78 | change | rig.Shoulder.L.socket | 135–154 | 147 | 5.9721e-08 | 0.14448 | 0.05 |
| 79 | change | rig.Shoulder.L.turn_deg | 113 | 113 | 5.9381 | 28.381 | 15 |
| 80 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 113, 121–124 | 113 | 178.14 | 851.43 | 450 |
| 81 | step | rig.Shoulder.L.turn_deg | 113 | 113 | 2.0683 | 16.721 | 15 |
| 82 | reversal | rig.Shoulder.L.turn_deg | 114 | 114 | 3.2535 | -16.693 | 15 |
| 83 | reversal | rig.Shoulder.R.turn_deg | 129 | 129 | -5.7629 | 11.485 | 15 |
| 84 | shared risk | upper.collar.intersects.tunic | 100–123 | 100 | 1 | 1 | 0.5 |
| 85 | change | upper.collar.intersects.tunic | 124, 135–154 | 124 | 1 | 0 | 0.5 |
| 86 | step | upper.collar.intersects.tunic | 124, 135 | 124 | 0 | -1 | 0.5 |
| 87 | new risk | upper.collar.intersects.tunic | 135–154 | 135 | 0 | 1 | 0.5 |
| 88 | change | upper.eye.L.center_x | 103–106, 119–120, 134–136 | 119 | 0.51192 | 0.59121 | 0.04 |
| 89 | step | upper.eye.L.center_x | 120 | 120 | -0.045776 | -0.07753 | 0.065776 |
| 90 | change | upper.eye.L.center_y | 102–108, 134–143 | 106 | 0.75022 | 0.82498 | 0.04 |
| 91 | change | upper.eye.L.span_y | 107–111 | 109 | 0.50707 | 0.093377 | 0.060848 |
| 92 | step | upper.eye.L.span_y | 107–112, 133 | 108 | 2.1801e-08 | -0.15669 | 0.060848 |
| 93 | change | upper.eye.R.center_x | 103–106, 119, 134–135, 145–154 | 105 | -0.67163 | -0.61332 | 0.04 |
| 94 | step | upper.eye.R.center_x | 120 | 120 | -0.0012409 | -0.050548 | 0.04 |
| 95 | change | upper.eye.R.center_y | 102–108, 134–143 | 106 | 0.75017 | 0.82498 | 0.04 |
| 96 | change | upper.eye.R.span_y | 107–111 | 109 | 0.50787 | 0.093377 | 0.060944 |
| 97 | step | upper.eye.R.span_y | 107–112, 133 | 108 | 0.00032069 | -0.15669 | 0.060953 |
| 98 | change | upper.grip.intersects.hood | 133–137 | 133 | 0 | 1 | 0.5 |
| 99 | new risk | upper.grip.intersects.hood | 133–137 | 133 | 0 | 1 | 0.5 |
| 100 | step | upper.grip.intersects.hood | 133, 138 | 133 | 0 | 1 | 0.5 |
| 101 | change | upper.guard.intersects.hood | 133–136 | 133 | 0 | 1 | 0.5 |
| 102 | new risk | upper.guard.intersects.hood | 133–136 | 133 | 0 | 1 | 0.5 |
| 103 | step | upper.guard.intersects.hood | 133, 137 | 133 | 0 | 1 | 0.5 |
| 104 | change | upper.satchel.intersects.tunic | 136 | 136 | 1 | 0 | 0.5 |
| 105 | step | upper.satchel.intersects.tunic | 136 | 136 | 0 | -1 | 0.5 |
| 106 | change | upper.scarf.high.intersects.hood | 108, 145–154 | 108 | 0 | 1 | 0.5 |
| 107 | new risk | upper.scarf.high.intersects.hood | 108, 145–154 | 108 | 0 | 1 | 0.5 |
| 108 | step | upper.scarf.high.intersects.hood | 108–109, 145 | 108 | 0 | 1 | 0.5 |
| 109 | step | upper.strap.front.center_x | 104, 123, 135 | 135 | 0.024748 | 0.090818 | 0.044748 |
| 110 | change | upper.strap.front.center_x | 110–114, 123–124, 135–136 | 136 | 0.051529 | 0.15463 | 0.04 |
| 111 | reversal | upper.strap.front.center_x | 110, 137 | 137 | 0.10483 | -0.0062501 | 0.04 |
| 112 | step | upper.strap.front.center_y | 104 | 104 | 0.022666 | 0.0476 | 0.042666 |
| 113 | reversal | upper.strap.front.center_y | 110, 137 | 137 | 0.0091115 | -0.037992 | 0.04 |
| 114 | change | upper.strap.front.center_y | 111–114 | 112 | 0.6056 | 0.66643 | 0.04 |
| 115 | change | upper.strap.front.intersects.strap.rear | 104–109 | 104 | 1 | 0 | 0.5 |
| 116 | step | upper.strap.front.intersects.strap.rear | 104, 110 | 104 | 0 | -1 | 0.5 |
| 117 | reversal | upper.strap.front.intersects.strap.rear | 106, 108 | 106 | -1 | 1 | 0.5 |
| 118 | change | upper.strap.front.max_edge | 110, 116, 124, 127, 134 | 134 | 0.15737 | 0.067142 | 0.039342 |
| 119 | step | upper.strap.front.max_edge | 117, 123, 126–127, 134 | 117 | -0.0018065 | -0.063449 | 0.015 |
| 120 | reversal | upper.strap.front.max_edge | 120 | 120 | 0.019979 | -0.013921 | 0.031687 |
| 121 | change | upper.strap.front.span_y | 137 | 137 | 0.97755 | 1.1065 | 0.11731 |
| 122 | change | upper.strap.rear.center_x | 136–137 | 136 | -0.4351 | -0.27827 | 0.04 |
| 123 | reversal | upper.strap.rear.center_x | 136 | 136 | -0.020485 | 0.168 | 0.04 |
| 124 | change | upper.strap.rear.center_y | 136 | 136 | 0.48488 | 0.52968 | 0.04 |
| 125 | reversal | upper.strap.rear.center_y | 136 | 136 | -0.013953 | 0.047391 | 0.04 |
| 126 | step | upper.strap.rear.center_z | 135 | 135 | 0.0082113 | 0.045311 | 0.04 |
| 127 | change | upper.strap.rear.center_z | 136–137 | 136 | 0.0075247 | -0.11861 | 0.04 |
| 128 | reversal | upper.strap.rear.center_z | 136, 138 | 136 | 0.047974 | -0.1169 | 0.04 |
| 129 | change | upper.strap.rear.max_edge | 112, 148–153 | 150 | 0.062326 | 0.033176 | 0.015582 |
| 130 | reversal | upper.strap.rear.max_edge | 148 | 148 | 0.001557 | -0.017338 | 0.015363 |
| 131 | change | upper.tip.intersects.hood | 133–136 | 133 | 0 | 1 | 0.5 |
| 132 | new risk | upper.tip.intersects.hood | 133–136 | 133 | 0 | 1 | 0.5 |
| 133 | step | upper.tip.intersects.hood | 133, 137 | 133 | 0 | 1 | 0.5 |
