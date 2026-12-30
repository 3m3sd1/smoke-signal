# Whole-body comparison

Frames 120–174 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-119.blend

Candidate ..\..\reach-working-quiet-119.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | reversal | arm.L.armhole_elbow_span | 131 | 131 | -0.010195 | 0.050543 | 0.053572 |
| 2 | change | arm.L.armhole_elbow_span | 132, 154–174 | 162 | 0.47799 | 0.30253 | 0.057359 |
| 3 | change | arm.L.cuff_glove_radial_offset | 131–132 | 131 | 0.017359 | 0.09641 | 0.035 |
| 4 | step | arm.L.cuff_glove_radial_offset | 131 | 131 | 0.0091187 | 0.068446 | 0.035 |
| 5 | change | arm.L.elbow_angle_deg | 129–133, 160–174 | 130 | 157.13 | 129.73 | 15 |
| 6 | reversal | arm.L.elbow_angle_deg | 129 | 129 | 1.6726 | -13.553 | 15 |
| 7 | change | arm.L.elbow_z | 127–130, 132–135, 154–174 | 162 | 2.3265 | 2.0489 | 0.05 |
| 8 | step | arm.L.elbow_z | 129, 134 | 134 | -0.033707 | -0.066033 | 0.058707 |
| 9 | reversal | arm.L.elbow_z | 131, 133 | 131 | -0.056333 | 0.092997 | 0.05 |
| 10 | change | arm.L.glove_length | 131 | 131 | 0.75883 | 0.85078 | 0.075883 |
| 11 | reversal | arm.L.glove_length | 131 | 131 | -0.024688 | 0.09381 | 0.078352 |
| 12 | change | arm.L.shoulder_offset | 155–174 | 165 | 0.14448 | 1.1973e-07 | 0.055 |
| 13 | change | arm.L.sleeve_80_area | 132 | 132 | 0.21129 | 0.17613 | 0.033806 |
| 14 | change | arm.L.sleeve_80_fallback | 131–132 | 131 | 0 | 1 | 0.5 |
| 15 | step | arm.L.sleeve_80_fallback | 131 | 131 | 0 | 1 | 0.5 |
| 16 | change | arm.L.wrist_angle_deg | 131–132 | 131 | 8.0422 | 34.023 | 18 |
| 17 | reversal | arm.L.wrist_angle_deg | 131 | 131 | -8.4444 | 29.756 | 18 |
| 18 | change | arm.L.wrist_z | 127–135, 153–174 | 162 | 2.6206 | 1.8313 | 0.05 |
| 19 | step | arm.L.wrist_z | 128 | 128 | -0.0093312 | -0.056713 | 0.05 |
| 20 | reversal | arm.L.wrist_z | 157–160 | 157 | 0.081854 | -0.011182 | 0.05 |
| 21 | change | arm.R.elbow_angle_deg | 124–127 | 125 | 148.34 | 172 | 15 |
| 22 | reversal | arm.R.elbow_angle_deg | 150 | 150 | -13.226 | 9.7246 | 15 |
| 23 | angular speed (deg/s) | arm.R.elbow_angle_deg | 157 | 157 | 379.47 | 513.77 | 450 |
| 24 | change | arm.R.elbow_z | 123–129, 149, 155–158 | 156 | 1.8335 | 1.7197 | 0.05 |
| 25 | reversal | arm.R.elbow_z | 123, 150, 155 | 123 | 0.016746 | -0.072579 | 0.05 |
| 26 | step | arm.R.elbow_z | 148, 158–160 | 159 | 0.05193 | 0.091139 | 0.07693 |
| 27 | reversal | arm.R.sleeve_80_area | 157 | 157 | -0.012235 | 0.02232 | 0.033362 |
| 28 | change | arm.R.sleeve_80_fallback | 153, 156 | 153 | 1 | 0 | 0.5 |
| 29 | step | arm.R.sleeve_80_fallback | 154, 157 | 154 | 0 | 1 | 0.5 |
| 30 | change | arm.R.wrist_z | 123–129, 149, 161 | 125 | 2.5273 | 2.2656 | 0.05 |
| 31 | reversal | arm.R.wrist_z | 123, 129–130, 149–150 | 123 | 0.076486 | -0.14928 | 0.05 |
| 32 | step | arm.R.wrist_z | 148, 158 | 148 | -0.035895 | -0.07449 | 0.060895 |
| 33 | change | boot.L.sole.ground_z | 155–157 | 157 | 0.0044123 | 0.045208 | 0.015 |
| 34 | step | boot.L.sole.ground_z | 158 | 158 | -0.0044127 | -0.042553 | 0.015 |
| 35 | change | boot.L.sole.top_z | 155–157 | 157 | 0.082855 | 0.12365 | 0.015 |
| 36 | step | boot.L.sole.top_z | 158 | 158 | -0.0044127 | -0.042553 | 0.015 |
| 37 | change | boot.L.sole.world_x | 155–157 | 156 | 0.76919 | 0.73546 | 0.015 |
| 38 | step | boot.L.sole.world_x | 157–158 | 158 | 0.0018558 | 0.024278 | 0.015 |
| 39 | unverified | hips.hem.depth | 141–145 | 141 | unknown | unknown | unknown |
| 40 | reversal | hips.hem.drop.left_front | 158 | 158 | -0.022678 | 0.021676 | 0.04 |
| 41 | change | hips.hem.drop.right_front | 128–133 | 131 | 0.41468 | 0.342 | 0.04 |
| 42 | unverified | hips.hem.min_radius | 141–145 | 141 | unknown | unknown | unknown |
| 43 | change | hips.hem.off_center | 129 | 129 | 0.054356 | 0.10807 | 0.05 |
| 44 | unverified | hips.hem.off_center | 141–145 | 141 | unknown | unknown | unknown |
| 45 | unverified | hips.hem.width | 141–145 | 141 | unknown | unknown | unknown |
| 46 | change | leg.L.calf.min_radius | 130–132 | 131 | 0.24029 | 0.1889 | 0.03364 |
| 47 | change | leg.R.calf.min_radius | 156–158 | 157 | 0.17629 | 0.11097 | 0.02468 |
| 48 | step | leg.R.calf.min_radius | 159 | 159 | 0.026522 | 0.068583 | 0.045516 |
| 49 | change | leg.R.calf.off_center | 158 | 158 | 0.10105 | 0.1707 | 0.05 |
| 50 | step | leg.R.calf.off_center | 159 | 159 | -0.019424 | -0.069477 | 0.05 |
| 51 | change | leg.R.cuff_overlap | 156–157 | 156 | 0.31155 | 0.3724 | 0.04 |
| 52 | step | leg.R.cuff_overlap | 158 | 158 | 3.2231e-07 | -0.052317 | 0.04 |
| 53 | reversal | leg.R.thigh.depth | 158 | 158 | 0.03682 | -0.038556 | 0.073988 |
| 54 | change | rig.Elbow.L.turn_deg | 131, 133, 152–153 | 131 | 9.8563 | 38.332 | 15 |
| 55 | new risk | rig.Elbow.L.turn_deg | 131 | 131 | 9.8563 | 38.332 | 35 |
| 56 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 131 | 131 | 295.69 | 1149.9 | 450 |
| 57 | step | rig.Elbow.L.turn_deg | 131 | 131 | 3.876 | 29.96 | 15 |
| 58 | reversal | rig.Elbow.L.turn_deg | 132 | 132 | 4.4972 | -23.69 | 15 |
| 59 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 122–123, 150, 156 | 123 | 301.52 | 693.78 | 450 |
| 60 | reversal | rig.Elbow.R.turn_deg | 149–150 | 150 | -8.1042 | 14.638 | 15 |
| 61 | change | rig.Hand.L.turn_deg | 132, 152–153, 155 | 152 | 31.434 | 0.19403 | 15 |
| 62 | angular speed (deg/s) | rig.Hand.L.turn_deg | 132 | 132 | 48.59 | 501.17 | 450 |
| 63 | reversal | rig.Hand.L.turn_deg | 134 | 134 | 10.234 | -4.9863 | 15 |
| 64 | angular speed (deg/s) | rig.Hand.R.turn_deg | 122–123, 150–151, 157 | 123 | 193.01 | 764 | 450 |
| 65 | step | rig.Hand.R.turn_deg | 122 | 122 | 0.35608 | 15.132 | 15 |
| 66 | change | rig.Hand.R.turn_deg | 123 | 123 | 6.4337 | 25.467 | 15 |
| 67 | change | rig.Hem.R.socket | 128–133, 159 | 130 | 0.12513 | 0.22996 | 0.05 |
| 68 | step | rig.Hem.R.socket | 160 | 160 | -0.0099884 | -0.050341 | 0.05 |
| 69 | change | rig.Pelvis.socket | 130–131, 155–159 | 157 | 0.224 | 0.35397 | 0.05 |
| 70 | step | rig.Pelvis.socket | 159–160 | 159 | -0.06517 | -0.10901 | 0.09017 |
| 71 | change | rig.Satchel.socket | 130–133, 155–158 | 156 | 0.38022 | 0.52253 | 0.05 |
| 72 | step | rig.Satchel.socket | 158 | 158 | -0.057224 | -0.1412 | 0.082224 |
| 73 | reversal | rig.Satchel.socket | 159 | 159 | 0.031571 | -0.055555 | 0.05 |
| 74 | angular speed (deg/s) | rig.Shin.L.turn_deg | 143, 159 | 143 | 740.65 | 740.65 | 450 |
| 75 | reversal | rig.Shin.L.turn_deg | 159 | 159 | -10.184 | 9.6786 | 15 |
| 76 | angular speed (deg/s) | rig.Shin.R.turn_deg | 142–143, 157–160 | 159 | 472.18 | 538.59 | 450 |
| 77 | change | rig.Shoulder.L.socket | 155–174 | 165 | 0.14448 | 1.1973e-07 | 0.05 |
| 78 | change | rig.Shoulder.L.turn_deg | 131 | 131 | 8.736 | 29.601 | 15 |
| 79 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 131, 142–144 | 131 | 262.08 | 888.04 | 450 |
| 80 | step | rig.Shoulder.L.turn_deg | 131 | 131 | 5.1145 | 20.596 | 15 |
| 81 | reversal | rig.Shoulder.L.turn_deg | 132 | 132 | 1.6354 | -15.948 | 15 |
| 82 | reversal | rig.Shoulder.R.turn_deg | 149 | 149 | 6.4881 | -9.3627 | 15 |
| 83 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 159 | 159 | 190.72 | 474.54 | 450 |
| 84 | reversal | rig.Thigh.L.turn_deg | 159 | 159 | -8.9191 | 8.1812 | 15 |
| 85 | shared risk | upper.collar.intersects.tunic | 120–143 | 120 | 1 | 1 | 0.5 |
| 86 | change | upper.collar.intersects.tunic | 144, 155–174 | 144 | 0 | 1 | 0.5 |
| 87 | new risk | upper.collar.intersects.tunic | 144 | 144 | 0 | 1 | 0.5 |
| 88 | step | upper.collar.intersects.tunic | 145 | 145 | 0 | -1 | 0.5 |
| 89 | change | upper.eye.L.center_x | 139–140, 153–154 | 140 | 0.55203 | 0.49768 | 0.04 |
| 90 | change | upper.eye.L.center_y | 122–129, 154–163 | 126 | 0.82498 | 0.75079 | 0.04 |
| 91 | change | upper.eye.L.span_y | 149–153 | 151 | 0.093683 | 0.50707 | 0.02 |
| 92 | change | upper.eye.R.center_x | 128–130, 153–154 | 129 | -0.61365 | -0.56066 | 0.04 |
| 93 | change | upper.eye.R.center_y | 122–129, 154–163 | 126 | 0.82498 | 0.75057 | 0.04 |
| 94 | change | upper.eye.R.span_y | 149–153 | 151 | 0.093557 | 0.50707 | 0.02 |
| 95 | change | upper.grip.intersects.hood | 153–156 | 153 | 1 | 0 | 0.5 |
| 96 | change | upper.guard.intersects.hood | 153–156 | 153 | 1 | 0 | 0.5 |
| 97 | change | upper.satchel.intersects.tunic | 156, 158–159 | 156 | 0 | 1 | 0.5 |
| 98 | step | upper.satchel.intersects.tunic | 157, 160 | 157 | 0 | -1 | 0.5 |
| 99 | reversal | upper.satchel.intersects.tunic | 159 | 159 | -1 | 1 | 0.5 |
| 100 | change | upper.scarf.high.intersects.hood | 123–129, 159–174 | 123 | 1 | 0 | 0.5 |
| 101 | change | upper.strap.front.center_x | 133–134, 138, 154–156 | 155 | 0.076347 | -0.036795 | 0.04 |
| 102 | step | upper.strap.front.center_x | 133, 139, 147, 156 | 139 | 0.047449 | 0.10623 | 0.067449 |
| 103 | reversal | upper.strap.front.center_x | 154, 157 | 157 | -0.011064 | 0.077632 | 0.04 |
| 104 | change | upper.strap.front.center_y | 133–134, 138, 157 | 134 | 0.6741 | 0.59131 | 0.04 |
| 105 | reversal | upper.strap.front.center_y | 133 | 133 | 0.0094623 | -0.047689 | 0.04 |
| 106 | step | upper.strap.front.center_y | 139 | 139 | 0.049841 | 0.091656 | 0.069841 |
| 107 | change | upper.strap.front.intersects.strap.rear | 127–129, 131–132 | 127 | 1 | 0 | 0.5 |
| 108 | step | upper.strap.front.intersects.strap.rear | 127, 130–131 | 127 | 0 | -1 | 0.5 |
| 109 | reversal | upper.strap.front.intersects.strap.rear | 129 | 129 | -1 | 1 | 0.5 |
| 110 | change | upper.strap.front.max_edge | 135, 138, 144, 153–154 | 138 | 0.12495 | 0.054998 | 0.031237 |
| 111 | step | upper.strap.front.max_edge | 135, 154–155 | 135 | -0.00010442 | -0.071851 | 0.030533 |
| 112 | reversal | upper.strap.front.max_edge | 139 | 139 | -0.016692 | 0.071809 | 0.031237 |
| 113 | change | upper.strap.rear.center_x | 156–157 | 156 | -0.26722 | -0.43362 | 0.04 |
| 114 | reversal | upper.strap.rear.center_x | 156 | 156 | 0.18003 | -0.018503 | 0.04 |
| 115 | step | upper.strap.rear.center_x | 157–158 | 157 | 0.083886 | 0.16235 | 0.10389 |
| 116 | change | upper.strap.rear.center_y | 156 | 156 | 0.52399 | 0.48151 | 0.04 |
| 117 | reversal | upper.strap.rear.center_y | 156 | 156 | 0.046117 | -0.016108 | 0.04 |
| 118 | step | upper.strap.rear.center_y | 157 | 157 | 0.016116 | 0.041552 | 0.04 |
| 119 | change | upper.strap.rear.center_z | 155–157 | 156 | -0.13458 | -0.00085826 | 0.04 |
| 120 | reversal | upper.strap.rear.center_z | 156, 158 | 156 | -0.13813 | 0.054999 | 0.04 |
| 121 | step | upper.strap.rear.center_z | 157 | 157 | -0.058527 | -0.12712 | 0.078527 |
| 122 | change | upper.strap.rear.max_edge | 128, 131, 155, 161–163 | 155 | 0.084494 | 0.12702 | 0.021124 |
| 123 | step | upper.strap.rear.max_edge | 156 | 156 | -0.016919 | -0.044753 | 0.025366 |
| 124 | reversal | upper.strap.rear.max_edge | 161 | 161 | -0.019204 | 0.0042757 | 0.015 |
| 125 | change | upper.tip.intersects.hood | 153–156 | 153 | 1 | 0 | 0.5 |
