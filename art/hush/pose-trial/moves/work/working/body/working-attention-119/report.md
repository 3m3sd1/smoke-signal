# Whole-body comparison

Frames 120–174 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-119.blend

Candidate ..\..\reach-working-attention-119.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | reversal | arm.L.armhole_elbow_span | 131 | 131 | 0.050543 | -0.010195 | 0.057029 |
| 2 | change | arm.L.armhole_elbow_span | 154–174 | 162 | 0.30253 | 0.47799 | 0.05 |
| 3 | change | arm.L.cuff_glove_radial_offset | 131–132 | 131 | 0.09641 | 0.017359 | 0.035 |
| 4 | step | arm.L.cuff_glove_radial_offset | 133 | 133 | -0.0027044 | 0.059728 | 0.035 |
| 5 | change | arm.L.elbow_angle_deg | 129–133, 160–174 | 130 | 129.73 | 157.13 | 15 |
| 6 | reversal | arm.L.elbow_angle_deg | 129 | 129 | -13.553 | 1.6726 | 15 |
| 7 | angular speed (deg/s) | arm.L.elbow_angle_deg | 131 | 131 | 256.49 | 454.19 | 450 |
| 8 | change | arm.L.elbow_z | 127–130, 132–135, 154–174 | 162 | 2.0489 | 2.3265 | 0.05 |
| 9 | reversal | arm.L.elbow_z | 131, 133 | 131 | 0.092997 | -0.056333 | 0.05 |
| 10 | step | arm.L.elbow_z | 136 | 136 | -0.022947 | -0.058291 | 0.05 |
| 11 | change | arm.L.glove_length | 131 | 131 | 0.85078 | 0.75883 | 0.085078 |
| 12 | reversal | arm.L.glove_length | 131 | 131 | 0.09381 | -0.024688 | 0.085078 |
| 13 | change | arm.L.shoulder_offset | 155–174 | 165 | 1.1973e-07 | 0.14448 | 0.055 |
| 14 | change | arm.L.sleeve_50_area | 161–174 | 174 | 0.21884 | 0.25432 | 0.035014 |
| 15 | change | arm.L.sleeve_80_area | 131–132 | 132 | 0.17613 | 0.21129 | 0.028181 |
| 16 | step | arm.L.sleeve_80_area | 133 | 133 | -3.8214e-05 | -0.035074 | 0.028181 |
| 17 | change | arm.L.sleeve_80_fallback | 131–132 | 131 | 1 | 0 | 0.5 |
| 18 | step | arm.L.sleeve_80_fallback | 133 | 133 | 0 | 1 | 0.5 |
| 19 | change | arm.L.wrist_angle_deg | 131–132 | 131 | 34.023 | 8.0422 | 18 |
| 20 | reversal | arm.L.wrist_angle_deg | 131 | 131 | 29.756 | -8.4444 | 18 |
| 21 | step | arm.L.wrist_angle_deg | 133, 143 | 133 | 0.23342 | 27.535 | 18 |
| 22 | change | arm.L.wrist_z | 127–135, 153–174 | 162 | 1.8313 | 2.6206 | 0.05 |
| 23 | step | arm.L.wrist_z | 132–133, 136, 153–156 | 155 | -0.0021304 | 0.10606 | 0.05 |
| 24 | reversal | arm.L.wrist_z | 157–160 | 157 | -0.011182 | 0.081854 | 0.05 |
| 25 | change | arm.R.elbow_angle_deg | 124–127 | 125 | 172 | 148.34 | 15 |
| 26 | angular speed (deg/s) | arm.R.elbow_angle_deg | 124, 156 | 124 | 0.00021748 | 631.63 | 450 |
| 27 | step | arm.R.elbow_angle_deg | 124, 156 | 124 | 7.2494e-06 | -21.054 | 15 |
| 28 | reversal | arm.R.elbow_angle_deg | 150 | 150 | 9.7246 | -13.226 | 15 |
| 29 | change | arm.R.elbow_z | 123–129, 149, 155–158 | 156 | 1.7197 | 1.8335 | 0.05 |
| 30 | reversal | arm.R.elbow_z | 123, 150, 155 | 123 | -0.072579 | 0.016746 | 0.05 |
| 31 | step | arm.R.elbow_z | 156 | 156 | 0.075447 | 0.12209 | 0.10045 |
| 32 | change | arm.R.sleeve_80_area | 156 | 156 | 0.17615 | 0.20851 | 0.028184 |
| 33 | step | arm.R.sleeve_80_area | 156 | 156 | 5.2769e-05 | 0.032398 | 0.028184 |
| 34 | reversal | arm.R.sleeve_80_area | 157 | 157 | 0.02232 | -0.012235 | 0.031755 |
| 35 | change | arm.R.sleeve_80_fallback | 153, 156 | 153 | 0 | 1 | 0.5 |
| 36 | step | arm.R.sleeve_80_fallback | 153, 156 | 153 | 0 | 1 | 0.5 |
| 37 | change | arm.R.wrist_z | 123–129, 149, 161 | 125 | 2.2656 | 2.5273 | 0.05 |
| 38 | reversal | arm.R.wrist_z | 123, 129–130, 149–150 | 123 | -0.14928 | 0.076486 | 0.05 |
| 39 | step | arm.R.wrist_z | 156 | 156 | 0.02058 | 0.058173 | 0.05 |
| 40 | change | boot.L.sole.ground_z | 155–157 | 157 | 0.045208 | 0.0044123 | 0.015 |
| 41 | step | boot.L.sole.ground_z | 155–156 | 155 | -0.0061173 | -0.024885 | 0.015 |
| 42 | change | boot.L.sole.top_z | 155–157 | 157 | 0.12365 | 0.082855 | 0.015 |
| 43 | step | boot.L.sole.top_z | 155–156 | 155 | -0.0061174 | -0.024885 | 0.015 |
| 44 | change | boot.L.sole.world_x | 155–157 | 156 | 0.73546 | 0.76919 | 0.015 |
| 45 | step | boot.L.sole.world_x | 155 | 155 | 0.0078674 | 0.027445 | 0.015367 |
| 46 | unverified | hips.hem.depth | 141–145 | 141 | unknown | unknown | unknown |
| 47 | reversal | hips.hem.drop.left_front | 158 | 158 | 0.021676 | -0.022678 | 0.04 |
| 48 | change | hips.hem.drop.right_front | 128–133 | 131 | 0.342 | 0.41468 | 0.04 |
| 49 | unverified | hips.hem.min_radius | 141–145 | 141 | unknown | unknown | unknown |
| 50 | change | hips.hem.off_center | 129 | 129 | 0.10807 | 0.054356 | 0.05 |
| 51 | unverified | hips.hem.off_center | 141–145 | 141 | unknown | unknown | unknown |
| 52 | unverified | hips.hem.width | 141–145 | 141 | unknown | unknown | unknown |
| 53 | change | leg.L.calf.min_radius | 129–133 | 131 | 0.1889 | 0.24029 | 0.026447 |
| 54 | step | leg.L.calf.min_radius | 133 | 133 | -0.010149 | -0.025782 | 0.024524 |
| 55 | change | leg.R.calf.min_radius | 156–158 | 157 | 0.11097 | 0.17629 | 0.02 |
| 56 | step | leg.R.calf.min_radius | 156–157 | 157 | 0.03297 | 0.065109 | 0.04297 |
| 57 | change | leg.R.calf.off_center | 158 | 158 | 0.1707 | 0.10105 | 0.05 |
| 58 | change | leg.R.cuff_overlap | 156–157 | 156 | 0.3724 | 0.31155 | 0.04 |
| 59 | step | leg.R.cuff_overlap | 156 | 156 | -0.020932 | -0.060399 | 0.040932 |
| 60 | reversal | leg.R.thigh.depth | 158 | 158 | -0.038556 | 0.03682 | 0.074146 |
| 61 | change | rig.Elbow.L.turn_deg | 131, 133, 152–153 | 131 | 38.332 | 9.8563 | 15 |
| 62 | reversal | rig.Elbow.L.turn_deg | 132 | 132 | -23.69 | 4.4972 | 15 |
| 63 | new risk | rig.Elbow.L.turn_deg | 133 | 133 | 14.378 | 35.751 | 35 |
| 64 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 133–134, 143, 152–153, 155–157 | 133 | 431.33 | 1072.5 | 450 |
| 65 | step | rig.Elbow.L.turn_deg | 133–134, 152 | 133 | -0.26389 | 21.398 | 15 |
| 66 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 149, 155 | 149 | 196.3 | 643.46 | 450 |
| 67 | reversal | rig.Elbow.R.turn_deg | 149–150 | 150 | 14.638 | -8.1042 | 15 |
| 68 | change | rig.Hand.L.turn_deg | 132, 152–153, 155 | 152 | 0.19403 | 31.434 | 15 |
| 69 | angular speed (deg/s) | rig.Hand.L.turn_deg | 134, 152–153, 155–159 | 152 | 5.8208 | 943.03 | 450 |
| 70 | reversal | rig.Hand.L.turn_deg | 134 | 134 | -4.9863 | 10.234 | 15 |
| 71 | step | rig.Hand.L.turn_deg | 152 | 152 | -0.19402 | 22.623 | 15 |
| 72 | change | rig.Hand.R.turn_deg | 123 | 123 | 25.467 | 6.4337 | 15 |
| 73 | angular speed (deg/s) | rig.Hand.R.turn_deg | 149–150, 156 | 149 | 292.6 | 574.98 | 450 |
| 74 | change | rig.Hem.R.socket | 128–133, 159 | 130 | 0.22996 | 0.12513 | 0.05 |
| 75 | change | rig.Pelvis.socket | 130–131, 155–159 | 157 | 0.35397 | 0.224 | 0.05 |
| 76 | step | rig.Pelvis.socket | 155–156 | 155 | -0.017056 | -0.073264 | 0.05 |
| 77 | change | rig.Satchel.socket | 130–133, 155–158 | 156 | 0.52253 | 0.38022 | 0.05 |
| 78 | step | rig.Satchel.socket | 155–156 | 155 | -0.023699 | -0.090261 | 0.05 |
| 79 | reversal | rig.Satchel.socket | 159 | 159 | -0.055555 | 0.031571 | 0.05 |
| 80 | angular speed (deg/s) | rig.Shin.L.turn_deg | 143, 158 | 143 | 740.65 | 740.65 | 450 |
| 81 | reversal | rig.Shin.L.turn_deg | 159 | 159 | 9.6786 | -10.184 | 15 |
| 82 | angular speed (deg/s) | rig.Shin.R.turn_deg | 142–143, 156–159 | 158 | 538.04 | 535.97 | 450 |
| 83 | change | rig.Shoulder.L.socket | 155–174 | 165 | 1.1973e-07 | 0.14448 | 0.05 |
| 84 | change | rig.Shoulder.L.turn_deg | 131 | 131 | 29.601 | 8.736 | 15 |
| 85 | reversal | rig.Shoulder.L.turn_deg | 132 | 132 | -15.948 | 1.6354 | 15 |
| 86 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 133, 141–144 | 133 | 421.85 | 793.64 | 450 |
| 87 | step | rig.Shoulder.L.turn_deg | 133 | 133 | 0.40867 | 16.083 | 15 |
| 88 | reversal | rig.Shoulder.R.turn_deg | 149 | 149 | -9.3627 | 6.4881 | 15 |
| 89 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 158 | 158 | 229.11 | 458.29 | 450 |
| 90 | reversal | rig.Thigh.L.turn_deg | 159 | 159 | 8.1812 | -8.9191 | 15 |
| 91 | shared risk | upper.collar.intersects.tunic | 120–143 | 120 | 1 | 1 | 0.5 |
| 92 | change | upper.collar.intersects.tunic | 144, 155–174 | 144 | 1 | 0 | 0.5 |
| 93 | step | upper.collar.intersects.tunic | 144, 155 | 144 | 0 | -1 | 0.5 |
| 94 | new risk | upper.collar.intersects.tunic | 155–174 | 155 | 0 | 1 | 0.5 |
| 95 | change | upper.eye.L.center_x | 139–140, 153–154 | 140 | 0.49768 | 0.55203 | 0.04 |
| 96 | step | upper.eye.L.center_x | 141 | 141 | -0.010667 | -0.042624 | 0.04 |
| 97 | change | upper.eye.L.center_y | 122–129, 154–163 | 126 | 0.75079 | 0.82498 | 0.04 |
| 98 | step | upper.eye.L.span_y | 128, 149–154 | 153 | 2.2973e-07 | 0.1608 | 0.060848 |
| 99 | change | upper.eye.L.span_y | 149–153 | 151 | 0.50707 | 0.093683 | 0.060848 |
| 100 | change | upper.eye.R.center_x | 128–130, 153–154 | 129 | -0.56066 | -0.61365 | 0.04 |
| 101 | change | upper.eye.R.center_y | 122–129, 154–163 | 126 | 0.75057 | 0.82498 | 0.04 |
| 102 | step | upper.eye.R.span_y | 128, 149–154 | 153 | 2.2997e-07 | 0.1608 | 0.060848 |
| 103 | change | upper.eye.R.span_y | 149–153 | 151 | 0.50707 | 0.093557 | 0.060848 |
| 104 | change | upper.grip.intersects.hood | 153–156 | 153 | 0 | 1 | 0.5 |
| 105 | new risk | upper.grip.intersects.hood | 153–156 | 153 | 0 | 1 | 0.5 |
| 106 | step | upper.grip.intersects.hood | 153, 157 | 153 | 0 | 1 | 0.5 |
| 107 | change | upper.guard.intersects.hood | 153–156 | 153 | 0 | 1 | 0.5 |
| 108 | new risk | upper.guard.intersects.hood | 153–156 | 153 | 0 | 1 | 0.5 |
| 109 | step | upper.guard.intersects.hood | 153, 157 | 153 | 0 | 1 | 0.5 |
| 110 | change | upper.satchel.intersects.tunic | 156, 158–159 | 156 | 1 | 0 | 0.5 |
| 111 | step | upper.satchel.intersects.tunic | 156, 158 | 156 | 0 | -1 | 0.5 |
| 112 | reversal | upper.satchel.intersects.tunic | 159 | 159 | 1 | -1 | 0.5 |
| 113 | change | upper.scarf.high.intersects.hood | 123–129, 159–174 | 123 | 0 | 1 | 0.5 |
| 114 | new risk | upper.scarf.high.intersects.hood | 123–129, 159–174 | 123 | 0 | 1 | 0.5 |
| 115 | step | upper.scarf.high.intersects.hood | 123, 130, 159 | 123 | 0 | 1 | 0.5 |
| 116 | change | upper.strap.front.center_x | 133–134, 138, 154–156 | 155 | -0.036795 | 0.076347 | 0.04 |
| 117 | step | upper.strap.front.center_x | 135, 138, 155 | 135 | -0.019573 | -0.083163 | 0.04 |
| 118 | reversal | upper.strap.front.center_x | 154, 157 | 157 | 0.077632 | -0.011064 | 0.04 |
| 119 | change | upper.strap.front.center_y | 133–134, 138, 157 | 134 | 0.59131 | 0.6741 | 0.04 |
| 120 | reversal | upper.strap.front.center_y | 133 | 133 | -0.047689 | 0.0094623 | 0.04 |
| 121 | step | upper.strap.front.center_y | 135, 138, 157 | 135 | -0.0087574 | -0.081789 | 0.04 |
| 122 | change | upper.strap.front.intersects.strap.rear | 127–129, 131–132 | 127 | 0 | 1 | 0.5 |
| 123 | reversal | upper.strap.front.intersects.strap.rear | 129 | 129 | 1 | -1 | 0.5 |
| 124 | step | upper.strap.front.intersects.strap.rear | 133 | 133 | 0 | 1 | 0.5 |
| 125 | change | upper.strap.front.max_edge | 135, 138, 144, 153–154 | 138 | 0.054998 | 0.12495 | 0.015 |
| 126 | step | upper.strap.front.max_edge | 136, 138, 143, 153 | 138 | 6.1084e-07 | 0.069952 | 0.015 |
| 127 | reversal | upper.strap.front.max_edge | 139 | 139 | 0.071809 | -0.016692 | 0.031702 |
| 128 | change | upper.strap.front.span_y | 157 | 157 | 0.9929 | 1.1254 | 0.11915 |
| 129 | change | upper.strap.rear.center_x | 156–157 | 156 | -0.43362 | -0.26722 | 0.04 |
| 130 | reversal | upper.strap.rear.center_x | 156 | 156 | -0.018503 | 0.18003 | 0.04 |
| 131 | change | upper.strap.rear.center_y | 156 | 156 | 0.48151 | 0.52399 | 0.04 |
| 132 | reversal | upper.strap.rear.center_y | 156 | 156 | -0.016108 | 0.046117 | 0.04 |
| 133 | change | upper.strap.rear.center_z | 155–157 | 156 | -0.00085826 | -0.13458 | 0.04 |
| 134 | step | upper.strap.rear.center_z | 155 | 155 | 0.0020121 | 0.05827 | 0.04 |
| 135 | reversal | upper.strap.rear.center_z | 156, 158 | 156 | 0.054999 | -0.13813 | 0.04 |
| 136 | change | upper.strap.rear.max_edge | 128, 131, 155, 161–163 | 155 | 0.12702 | 0.084494 | 0.031755 |
| 137 | step | upper.strap.rear.max_edge | 155 | 155 | -0.0050433 | -0.041052 | 0.033016 |
| 138 | reversal | upper.strap.rear.max_edge | 161 | 161 | 0.0042757 | -0.019204 | 0.015 |
| 139 | change | upper.tip.intersects.hood | 153–156 | 153 | 0 | 1 | 0.5 |
| 140 | new risk | upper.tip.intersects.hood | 153–156 | 153 | 0 | 1 | 0.5 |
| 141 | step | upper.tip.intersects.hood | 153, 157 | 153 | 0 | 1 | 0.5 |
