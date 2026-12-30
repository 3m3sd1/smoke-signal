# Whole-body comparison

Frames 41–95 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-040.blend

Candidate ..\..\reach-working-attention-040.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 75–95 | 83 | 0.30219 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 52–53 | 53 | 0.076874 | 0.030257 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 54 | 54 | 0.0099925 | 0.064175 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 50–54, 81–95 | 51 | 127.26 | 151.91 | 15 |
| 5 | change | arm.L.elbow_z | 49–51, 53, 55–56, 74–95 | 83 | 2.1889 | 2.4943 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 52–55 | 53 | 0.076664 | -0.03328 | 0.05 |
| 7 | step | arm.L.elbow_z | 57, 77–78 | 77 | 0.016813 | 0.058731 | 0.05 |
| 8 | step | arm.L.glove_length | 54 | 54 | 0.013276 | 0.087455 | 0.084533 |
| 9 | change | arm.L.shoulder_offset | 76–95 | 89 | 1.3039e-08 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 80–95 | 90 | 0.21828 | 0.25431 | 0.034925 |
| 11 | change | arm.L.sleeve_80_area | 53 | 53 | 0.17612 | 0.20773 | 0.028178 |
| 12 | step | arm.L.sleeve_80_area | 54 | 54 | -4.1032e-05 | -0.031522 | 0.028178 |
| 13 | change | arm.L.sleeve_80_fallback | 53 | 53 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 54 | 54 | 0 | 1 | 0.5 |
| 15 | change | arm.L.wrist_angle_deg | 53 | 53 | 27.352 | 5.0678 | 18 |
| 16 | reversal | arm.L.wrist_angle_deg | 53 | 53 | 11.833 | -6.1674 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 54 | 54 | 4.568 | 28.088 | 18 |
| 18 | change | arm.L.wrist_z | 48–53, 55–56, 73–95 | 83 | 2.0191 | 2.8168 | 0.05 |
| 19 | step | arm.L.wrist_z | 53–54, 57, 73–80 | 77 | 0.014128 | 0.13082 | 0.05 |
| 20 | change | arm.R.elbow_angle_deg | 44–48 | 45 | 172 | 137.41 | 15 |
| 21 | reversal | arm.R.elbow_angle_deg | 44–45 | 44 | 8.4411 | -8.6199 | 15 |
| 22 | change | arm.R.elbow_z | 48–50, 76–79 | 77 | 1.6892 | 1.7834 | 0.05 |
| 23 | step | arm.R.elbow_z | 68, 77 | 77 | 0.059575 | 0.10034 | 0.084575 |
| 24 | reversal | arm.R.elbow_z | 76 | 76 | -0.013419 | 0.060374 | 0.05 |
| 25 | change | arm.R.sleeve_80_fallback | 74 | 74 | 0 | 1 | 0.5 |
| 26 | step | arm.R.sleeve_80_fallback | 74 | 74 | 0 | 1 | 0.5 |
| 27 | change | arm.R.wrist_z | 44–51, 68, 75, 81–82 | 49 | 2.4554 | 2.6243 | 0.05 |
| 28 | reversal | arm.R.wrist_z | 44 | 44 | -0.063006 | 0.0429 | 0.05 |
| 29 | step | arm.R.wrist_z | 51–52, 68 | 68 | -0.080009 | -0.13332 | 0.10501 |
| 30 | change | boot.L.sole.ground_z | 76–79 | 77 | 0.0822 | 0.051643 | 0.015 |
| 31 | step | boot.L.sole.ground_z | 76–77 | 76 | -0.0053373 | -0.020376 | 0.015 |
| 32 | change | boot.L.sole.top_z | 76–79 | 77 | 0.16064 | 0.13009 | 0.015 |
| 33 | step | boot.L.sole.top_z | 76–77 | 76 | -0.0053373 | -0.020376 | 0.015 |
| 34 | change | boot.L.sole.world_x | 76–78 | 77 | 0.73421 | 0.76317 | 0.015 |
| 35 | step | boot.L.sole.world_x | 76 | 76 | 0.0067942 | 0.023499 | 0.015 |
| 36 | unverified | hips.hem.depth | 62–67 | 62 | unknown | unknown | unknown |
| 37 | change | hips.hem.drop.right_front | 49–54 | 51 | 0.38336 | 0.45792 | 0.04 |
| 38 | unverified | hips.hem.min_radius | 62–67 | 62 | unknown | unknown | unknown |
| 39 | unverified | hips.hem.off_center | 62–67 | 62 | unknown | unknown | unknown |
| 40 | unverified | hips.hem.width | 62–67 | 62 | unknown | unknown | unknown |
| 41 | change | leg.L.calf.min_radius | 50–53 | 51 | 0.19475 | 0.23973 | 0.027265 |
| 42 | change | leg.R.calf.min_radius | 77–80 | 79 | 0.1587 | 0.22666 | 0.022218 |
| 43 | step | leg.R.calf.min_radius | 77–79 | 78 | 0.029207 | 0.051302 | 0.039207 |
| 44 | change | leg.R.calf.off_center | 79 | 79 | 0.18129 | 0.12483 | 0.05 |
| 45 | change | leg.R.cuff_overlap | 77–78 | 78 | 0.32033 | 0.25941 | 0.04 |
| 46 | step | leg.R.cuff_overlap | 77 | 77 | -0.018611 | -0.051419 | 0.04 |
| 47 | change | rig.Elbow.L.turn_deg | 53, 73–74 | 73 | 0.15964 | 27.946 | 15 |
| 48 | new risk | rig.Elbow.L.turn_deg | 54 | 54 | 25.945 | 36.931 | 35 |
| 49 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 54–55, 64, 73–74, 76–79 | 54 | 778.35 | 1107.9 | 450 |
| 50 | step | rig.Elbow.L.turn_deg | 54, 73 | 54 | 0.63014 | 27.648 | 15 |
| 51 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 76 | 76 | 333.6 | 461.09 | 450 |
| 52 | angular speed (deg/s) | rig.Hand.L.turn_deg | 55, 73–74, 76–80 | 73 | 5.2538 | 934.39 | 450 |
| 53 | reversal | rig.Hand.L.turn_deg | 55 | 55 | -6.2914 | 15.523 | 15 |
| 54 | change | rig.Hand.L.turn_deg | 73–74, 76 | 73 | 0.17513 | 31.146 | 15 |
| 55 | step | rig.Hand.L.turn_deg | 73 | 73 | -0.073828 | 22.262 | 15 |
| 56 | angular speed (deg/s) | rig.Hand.R.turn_deg | 77 | 77 | 358.6 | 493.1 | 450 |
| 57 | change | rig.Hem.R.socket | 49–54 | 51 | 0.2211 | 0.11121 | 0.05 |
| 58 | change | rig.Pelvis.socket | 76–80 | 78 | 0.31574 | 0.20067 | 0.05 |
| 59 | step | rig.Pelvis.socket | 76–77 | 76 | -0.020147 | -0.069998 | 0.05 |
| 60 | change | rig.Satchel.socket | 52–54, 76–79 | 77 | 0.52056 | 0.38675 | 0.05 |
| 61 | step | rig.Satchel.socket | 76–77 | 76 | -0.018679 | -0.081082 | 0.05 |
| 62 | reversal | rig.Satchel.socket | 80 | 80 | -0.056379 | 0.023349 | 0.05 |
| 63 | angular speed (deg/s) | rig.Shin.L.turn_deg | 64 | 64 | 650.24 | 650.24 | 450 |
| 64 | angular speed (deg/s) | rig.Shin.R.turn_deg | 63–64, 78 | 63 | 529.26 | 529.26 | 450 |
| 65 | change | rig.Shoulder.L.socket | 76–95 | 89 | 1.3039e-08 | 0.14448 | 0.05 |
| 66 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 54–55, 62–64 | 54 | 727.54 | 720.14 | 450 |
| 67 | shared risk | upper.collar.intersects.tunic | 41–65 | 41 | 1 | 1 | 0.5 |
| 68 | change | upper.collar.intersects.tunic | 76–95 | 76 | 0 | 1 | 0.5 |
| 69 | new risk | upper.collar.intersects.tunic | 76–95 | 76 | 0 | 1 | 0.5 |
| 70 | step | upper.collar.intersects.tunic | 76 | 76 | 0 | 1 | 0.5 |
| 71 | change | upper.cuff.R.intersects.hood | 61–62 | 61 | 1 | 0 | 0.5 |
| 72 | change | upper.eye.L.center_x | 60–61, 74, 86–95 | 61 | 0.49304 | 0.55285 | 0.04 |
| 73 | step | upper.eye.L.center_x | 62 | 62 | -0.010192 | -0.046777 | 0.04 |
| 74 | change | upper.eye.L.center_y | 43–49, 75–83 | 47 | 0.74753 | 0.82498 | 0.04 |
| 75 | change | upper.eye.L.span_y | 48–52, 70–74, 77–79 | 72 | 0.50707 | 0.093689 | 0.060848 |
| 76 | step | upper.eye.L.span_y | 48–53, 70–75 | 74 | -2.8569e-07 | 0.1608 | 0.060848 |
| 77 | change | upper.eye.R.center_x | 49–51, 74, 77–95 | 92 | -0.51825 | -0.61332 | 0.04 |
| 78 | change | upper.eye.R.center_y | 43–49, 75–83 | 47 | 0.74719 | 0.82498 | 0.04 |
| 79 | change | upper.eye.R.span_y | 48–52, 70–74 | 50 | 0.51061 | 0.093377 | 0.061273 |
| 80 | step | upper.eye.R.span_y | 48–53, 70–75 | 74 | -2.8766e-07 | 0.1608 | 0.060848 |
| 81 | change | upper.grip.intersects.hood | 74–78 | 74 | 0 | 1 | 0.5 |
| 82 | new risk | upper.grip.intersects.hood | 74–78 | 74 | 0 | 1 | 0.5 |
| 83 | step | upper.grip.intersects.hood | 74, 79 | 74 | 0 | 1 | 0.5 |
| 84 | change | upper.guard.intersects.hood | 74–78 | 74 | 0 | 1 | 0.5 |
| 85 | new risk | upper.guard.intersects.hood | 74–78 | 74 | 0 | 1 | 0.5 |
| 86 | step | upper.guard.intersects.hood | 74, 79 | 74 | 0 | 1 | 0.5 |
| 87 | change | upper.neck.max_edge | 45–47 | 46 | 0.22662 | 0.30155 | 0.056655 |
| 88 | change | upper.satchel.intersects.tunic | 77 | 77 | 1 | 0 | 0.5 |
| 89 | step | upper.satchel.intersects.tunic | 77 | 77 | 0 | -1 | 0.5 |
| 90 | change | upper.scarf.high.intersects.hood | 44–50 | 44 | 0 | 1 | 0.5 |
| 91 | new risk | upper.scarf.high.intersects.hood | 44–50 | 44 | 0 | 1 | 0.5 |
| 92 | step | upper.scarf.high.intersects.hood | 44, 51 | 44 | 0 | 1 | 0.5 |
| 93 | change | upper.strap.front.center_x | 50–52, 55, 61, 65, 75–77 | 76 | -0.022439 | 0.10115 | 0.04 |
| 94 | reversal | upper.strap.front.center_x | 53, 61, 75, 78 | 78 | 0.081893 | -0.0061143 | 0.04 |
| 95 | step | upper.strap.front.center_x | 56, 65, 76 | 76 | 0.036896 | 0.089922 | 0.056896 |
| 96 | change | upper.strap.front.center_y | 50–52, 55, 65 | 51 | 0.57293 | 0.50284 | 0.04 |
| 97 | step | upper.strap.front.center_y | 56 | 56 | 0.00041553 | 0.050101 | 0.04 |
| 98 | reversal | upper.strap.front.center_y | 61 | 61 | -0.0095954 | 0.035945 | 0.04 |
| 99 | change | upper.strap.front.intersects.strap.rear | 53 | 53 | 1 | 0 | 0.5 |
| 100 | step | upper.strap.front.intersects.strap.rear | 53–54 | 53 | 0 | -1 | 0.5 |
| 101 | change | upper.strap.front.max_edge | 50–54, 79–80, 85–87, 89–91 | 50 | 0.10687 | 0.034707 | 0.026718 |
| 102 | reversal | upper.strap.front.max_edge | 53–54, 76, 81 | 53 | -0.050966 | 0.066139 | 0.025182 |
| 103 | step | upper.strap.front.max_edge | 55, 88 | 88 | -0.0013915 | -0.034638 | 0.015 |
| 104 | change | upper.strap.front.span_y | 78 | 78 | 0.99535 | 1.1163 | 0.11944 |
| 105 | change | upper.strap.front.span_z | 77–78 | 77 | 0.63929 | 0.71927 | 0.076715 |
| 106 | step | upper.strap.front.span_z | 77 | 77 | -0.00067021 | 0.080299 | 0.076796 |
| 107 | change | upper.strap.rear.center_x | 77–78 | 77 | -0.45067 | -0.31657 | 0.04 |
| 108 | reversal | upper.strap.rear.center_x | 77, 79 | 77 | -0.012021 | 0.14799 | 0.04 |
| 109 | step | upper.strap.rear.center_x | 86 | 86 | 0.0038801 | 0.041804 | 0.04 |
| 110 | reversal | upper.strap.rear.center_y | 77 | 77 | -0.0070554 | 0.039828 | 0.04 |
| 111 | change | upper.strap.rear.center_z | 76–78 | 77 | 0.0062781 | -0.11822 | 0.04 |
| 112 | step | upper.strap.rear.center_z | 76 | 76 | 0.01473 | 0.041903 | 0.04 |
| 113 | reversal | upper.strap.rear.center_z | 77, 79 | 77 | 0.04044 | -0.13009 | 0.04 |
| 114 | change | upper.strap.rear.max_edge | 75 | 75 | 0.14938 | 0.1119 | 0.037345 |
| 115 | step | upper.strap.rear.max_edge | 75 | 75 | -0.0037389 | -0.039722 | 0.03828 |
| 116 | change | upper.tip.intersects.hood | 74–77 | 74 | 0 | 1 | 0.5 |
| 117 | new risk | upper.tip.intersects.hood | 74–77 | 74 | 0 | 1 | 0.5 |
| 118 | step | upper.tip.intersects.hood | 74, 78 | 74 | 0 | 1 | 0.5 |
