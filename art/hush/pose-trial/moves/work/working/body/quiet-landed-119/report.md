# Whole-body comparison

Frames 120–219 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-119-quiet.blend

Candidate ..\..\route\quiet-landed-119.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 134–170 | 136 | 0.3025 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 135 | 135 | 3.0533e-05 | 0.092908 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 151–171 | 161 | 156.94 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 151 | 151 | 2.9552 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 151 | 151 | 0.098508 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 126–181, 187–192 | 137 | 2.1322 | 2.8095 | 0.05 |
| 7 | step | arm.L.elbow_z | 126–127, 133–136, 150–151, 166–169, 173–176, 179–181, 187 | 151 | -0.0031152 | -0.89724 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 165 | 165 | -0.0051107 | 0.12819 | 0.05 |
| 9 | change | arm.L.glove_length | 127–167 | 133 | 0.79558 | 0.71287 | 0.079558 |
| 10 | change | arm.L.knuckle_crown_radius | 127–175 | 129 | 0.14676 | 0.18099 | 0.022014 |
| 11 | change | arm.L.shoulder_offset | 134–170 | 149 | 6.0643e-08 | 0.149 | 0.055 |
| 12 | change | arm.L.sleeve_50_area | 135–150 | 136 | 0.21831 | 0.26096 | 0.03493 |
| 13 | change | arm.L.sleeve_80_fallback | 159–164 | 159 | 0 | 1 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 159, 165 | 159 | 0 | 1 | 0.5 |
| 15 | change | arm.L.wrist_angle_deg | 127–174 | 131 | 24.761 | 3.2712e-05 | 18 |
| 16 | change | arm.L.wrist_z | 126–160, 162–164, 166–182, 185–192 | 137 | 1.9266 | 3.1474 | 0.05 |
| 17 | step | arm.L.wrist_z | 126–127, 133–136, 150–151, 162–163, 167–169, 172–176, 179–181 | 151 | -0.0041035 | -1.1657 | 0.05 |
| 18 | reversal | arm.L.wrist_z | 159–160, 165–166 | 166 | -0.0057518 | 0.19194 | 0.05 |
| 19 | change | arm.R.elbow_z | 126–166, 168–173, 175–180, 182–185, 187–192 | 164 | 2.1166 | 1.8382 | 0.05 |
| 20 | step | arm.R.elbow_z | 126–127, 151, 167–169, 173–176, 179–181, 187–188 | 167 | -6.2943e-05 | 0.21606 | 0.05 |
| 21 | change | arm.R.wrist_z | 126–166, 168–173, 175–180, 182–185, 187–192 | 164 | 1.876 | 1.5921 | 0.05 |
| 22 | step | arm.R.wrist_z | 126–127, 166–169, 173–176, 179–181, 187–188 | 167 | 0.00014043 | 0.21917 | 0.05 |
| 23 | change | boot.L.sole.ground_z | 167–174, 181–186 | 171 | 1.304e-06 | 0.37531 | 0.015 |
| 24 | step | boot.L.sole.ground_z | 167–170, 172–175, 181–183, 185–187 | 167 | 4.4267e-13 | 0.15014 | 0.015 |
| 25 | change | boot.L.sole.top_z | 167–174, 181–186 | 171 | 0.078444 | 0.45375 | 0.015 |
| 26 | step | boot.L.sole.top_z | 167–170, 172–175, 181–183, 185–187 | 167 | 9.3516e-09 | 0.15014 | 0.015 |
| 27 | change | boot.R.sole.ground_z | 167–174, 181–186 | 171 | 2.6195e-07 | 0.37531 | 0.015 |
| 28 | step | boot.R.sole.ground_z | 167–170, 172–175, 181–183, 185–187 | 167 | -1.1921e-07 | 0.15013 | 0.015 |
| 29 | change | boot.R.sole.top_z | 167–174, 181–186 | 171 | 0.078443 | 0.45375 | 0.015 |
| 30 | step | boot.R.sole.top_z | 167–170, 172–175, 181–183, 185–187 | 167 | -1.3791e-07 | 0.15013 | 0.015 |
| 31 | change | hips.hem.drop.back | 126–133, 151–166, 175–179 | 164 | 0.51604 | 0.42627 | 0.04 |
| 32 | step | hips.hem.drop.back | 126, 151 | 151 | 0.00014169 | -0.056891 | 0.04 |
| 33 | change | hips.hem.drop.front | 126–133, 150–181, 187–191 | 158 | 0.52385 | 0.38571 | 0.04 |
| 34 | step | hips.hem.drop.front | 126, 134, 150–151, 175 | 126 | -0.0003579 | -0.088088 | 0.04 |
| 35 | change | hips.hem.drop.left | 126–133, 151–165, 176–179 | 151 | 0.44269 | 0.36624 | 0.04 |
| 36 | step | hips.hem.drop.left | 126, 151 | 151 | -3.961e-05 | -0.058713 | 0.04 |
| 37 | change | hips.hem.drop.left_back | 126–133, 151–166, 176–179 | 151 | 0.50594 | 0.42392 | 0.04 |
| 38 | step | hips.hem.drop.left_back | 126, 151 | 151 | -3.8119e-05 | -0.059241 | 0.04 |
| 39 | change | hips.hem.drop.left_front | 126–134, 150–167, 175–180, 187–192 | 151 | 0.49491 | 0.31264 | 0.04 |
| 40 | step | hips.hem.drop.left_front | 126–127, 134–135, 150–151, 166–167, 175–176, 180 | 151 | -0.00043415 | -0.12753 | 0.04 |
| 41 | change | hips.hem.drop.right | 126–133, 151–166, 175–179, 188–190 | 164 | 0.4406 | 0.33894 | 0.04 |
| 42 | step | hips.hem.drop.right | 126, 151 | 151 | 0.00042735 | -0.066612 | 0.04 |
| 43 | change | hips.hem.drop.right_back | 126–133, 151–166, 175–179, 188–190 | 164 | 0.50919 | 0.40237 | 0.04 |
| 44 | step | hips.hem.drop.right_back | 126, 151 | 151 | 0.00018539 | -0.064911 | 0.04 |
| 45 | change | hips.hem.drop.right_front | 126–134, 150–192 | 164 | 0.51409 | 0.27593 | 0.04 |
| 46 | step | hips.hem.drop.right_front | 126–127, 134–135, 150–151, 166–167, 175–176, 180–181 | 151 | 0.00096659 | -0.13918 | 0.04 |
| 47 | change | hips.hem.min_radius | 151–160, 162–165 | 155 | 0.66264 | 0.55612 | 0.09277 |
| 48 | change | hips.hem.off_center | 126–134, 150–192 | 158 | 0.022944 | 0.21896 | 0.05 |
| 49 | step | hips.hem.off_center | 126, 134–135, 150–151, 175, 180 | 126 | 0.00030966 | 0.12477 | 0.05 |
| 50 | change | hips.lining.depth | 151–158, 163–164 | 156 | 1.2145 | 1.0853 | 0.12145 |
| 51 | change | hips.lining.min_radius | 126–133, 151–165, 176–179 | 155 | 0.60468 | 0.47554 | 0.084655 |
| 52 | step | hips.lining.min_radius | 126 | 126 | 0.00068038 | -0.085299 | 0.083326 |
| 53 | change | hips.lining.off_center | 127–132, 151–165, 176–178 | 151 | 0.011004 | 0.077019 | 0.05 |
| 54 | change | hips.tunic.min_radius | 151–158, 163–164 | 158 | 0.63278 | 0.54037 | 0.08859 |
| 55 | change | hips.tunic.off_center | 126–134, 150–180, 187–192 | 164 | 0.022763 | 0.19928 | 0.05 |
| 56 | step | hips.tunic.off_center | 126, 134, 150–151, 175, 180 | 126 | 0.00019982 | 0.10624 | 0.05 |
| 57 | change | leg.L.calf.min_radius | 126–133, 151–167, 170–180, 187–191 | 164 | 0.25499 | 0.098478 | 0.035698 |
| 58 | step | leg.L.calf.min_radius | 126, 134, 151, 167, 175–176, 180–181 | 151 | -0.00048411 | -0.11728 | 0.037666 |
| 59 | change | leg.L.calf.off_center | 126–133, 151–167, 175–180, 187–191 | 158 | 0.08667 | 0.23627 | 0.05 |
| 60 | step | leg.L.calf.off_center | 126, 134, 151, 175, 180 | 151 | 0.00032745 | 0.114 | 0.05 |
| 61 | change | leg.L.cuff_overlap | 155–158, 163–165, 176–177 | 164 | 0.26122 | 0.32655 | 0.04 |
| 62 | step | leg.L.cuff_overlap | 166, 176 | 176 | 1.4306e-07 | 0.041687 | 0.04 |
| 63 | change | leg.L.knee.depth | 126–133 | 133 | 0.80462 | 0.91748 | 0.080462 |
| 64 | step | leg.L.knee.depth | 126 | 126 | 0.0002711 | 0.1118 | 0.080316 |
| 65 | change | leg.L.knee.off_center | 126–133 | 133 | 0.10285 | 0.15697 | 0.05 |
| 66 | step | leg.L.knee.off_center | 126 | 126 | 0.00012786 | 0.053581 | 0.05 |
| 67 | step | leg.L.thigh.depth | 127, 133, 151, 167, 180 | 180 | 0.0001758 | -0.10759 | 0.074109 |
| 68 | change | leg.L.thigh.depth | 151–165, 176–178 | 176 | 0.7405 | 0.83675 | 0.07405 |
| 69 | change | leg.R.calf.min_radius | 126–133, 151–166, 175–179, 188–190 | 151 | 0.27847 | 0.13792 | 0.038986 |
| 70 | step | leg.R.calf.min_radius | 126, 134, 151 | 151 | 0.000554 | -0.11097 | 0.038986 |
| 71 | change | leg.R.calf.off_center | 126–133, 151–166, 175–179 | 151 | 0.078774 | 0.21564 | 0.05 |
| 72 | step | leg.R.calf.off_center | 126, 134, 151 | 151 | -0.00028498 | 0.11811 | 0.05 |
| 73 | change | leg.R.knee.depth | 126, 131–133, 151–166, 175–179, 188–191 | 161 | 0.79512 | 0.9194 | 0.079512 |
| 74 | step | leg.R.knee.depth | 126 | 126 | -0.0011072 | 0.088437 | 0.083138 |
| 75 | change | leg.R.knee.off_center | 158–166, 175–179 | 161 | 0.098288 | 0.15738 | 0.05 |
| 76 | change | leg.R.thigh.depth | 127 | 127 | 0.74276 | 0.81707 | 0.074276 |
| 77 | step | leg.R.thigh.depth | 151 | 151 | 9.8847e-05 | 0.076459 | 0.074499 |
| 78 | change | rig.Elbow.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 0.32492 | 77.748 | 15 |
| 79 | new risk | rig.Elbow.L.turn_deg | 134–135, 151 | 151 | 0.32492 | 77.748 | 35 |
| 80 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 9.7477 | 2332.5 | 450 |
| 81 | step | rig.Elbow.L.turn_deg | 134, 136–137, 150–152, 175, 177 | 152 | 0.04443 | -77.475 | 15 |
| 82 | change | rig.Elbow.R.turn_deg | 151 | 151 | 0.17963 | 16.751 | 15 |
| 83 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 151 | 151 | 5.389 | 502.54 | 450 |
| 84 | step | rig.Elbow.R.turn_deg | 152 | 152 | -0.016253 | -16.588 | 15 |
| 85 | change | rig.Hand.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 0.26634 | 77.748 | 15 |
| 86 | new risk | rig.Hand.L.turn_deg | 134–135, 151, 175–176 | 151 | 0.26634 | 77.748 | 35 |
| 87 | angular speed (deg/s) | rig.Hand.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 7.9903 | 2332.5 | 450 |
| 88 | step | rig.Hand.L.turn_deg | 134, 136–137, 150–152, 175, 177 | 152 | 0.010684 | -77.475 | 15 |
| 89 | change | rig.Hand.R.turn_deg | 151 | 151 | 0.19084 | 16.714 | 15 |
| 90 | angular speed (deg/s) | rig.Hand.R.turn_deg | 151 | 151 | 5.7252 | 501.41 | 450 |
| 91 | step | rig.Hand.R.turn_deg | 152 | 152 | -0.0065596 | -16.529 | 15 |
| 92 | change | rig.Head.turn_deg | 134–135, 151, 176 | 151 | 0.31153 | 29.348 | 15 |
| 93 | angular speed (deg/s) | rig.Head.turn_deg | 134–135, 151, 176 | 151 | 9.3459 | 880.45 | 450 |
| 94 | step | rig.Head.turn_deg | 151–152 | 152 | 0.011687 | -29.025 | 15 |
| 95 | change | rig.Hem.L.socket | 126–134, 150–192 | 151 | 0.042752 | 0.30176 | 0.05 |
| 96 | step | rig.Hem.L.socket | 126–127, 134–135, 150–151, 167, 175, 180, 193 | 126 | -0.0010733 | 0.17496 | 0.05 |
| 97 | change | rig.Hem.R.socket | 126–134, 150–192 | 164 | 0.050638 | 0.34946 | 0.05 |
| 98 | step | rig.Hem.R.socket | 126–127, 134–135, 150–151, 166–167, 175–176, 180–181, 193 | 151 | 0.0014967 | 0.18354 | 0.05 |
| 99 | change | rig.Neck.turn_deg | 151 | 151 | 0.25848 | 16.8 | 15 |
| 100 | angular speed (deg/s) | rig.Neck.turn_deg | 151 | 151 | 7.7545 | 504.01 | 450 |
| 101 | step | rig.Neck.turn_deg | 152 | 152 | 0.015796 | -16.526 | 15 |
| 102 | change | rig.Pelvis.socket | 126–134, 150–180, 187–192 | 163 | 0.029969 | 0.34497 | 0.05 |
| 103 | step | rig.Pelvis.socket | 126–127, 133–135, 150–151, 166–167, 175–176, 179–181 | 151 | 0.00023639 | 0.23274 | 0.05 |
| 104 | change | rig.Scarf.high.turn_deg | 151 | 151 | 0.25707 | 16.818 | 15 |
| 105 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 151 | 151 | 7.7122 | 504.55 | 450 |
| 106 | step | rig.Scarf.high.turn_deg | 152 | 152 | 0.016144 | -16.545 | 15 |
| 107 | change | rig.Scarf.low.turn_deg | 151 | 151 | 0.25708 | 16.818 | 15 |
| 108 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 151 | 151 | 7.7123 | 504.55 | 450 |
| 109 | step | rig.Scarf.low.turn_deg | 152 | 152 | 0.016142 | -16.545 | 15 |
| 110 | change | rig.Shin.L.turn_deg | 126, 134, 151 | 126 | 0.21072 | 30.647 | 15 |
| 111 | angular speed (deg/s) | rig.Shin.L.turn_deg | 126, 134, 151 | 126 | 6.3216 | 919.42 | 450 |
| 112 | step | rig.Shin.L.turn_deg | 126–127, 152 | 126 | -0.026751 | 30.41 | 15 |
| 113 | change | rig.Shin.R.turn_deg | 126, 134, 150–151 | 151 | 0.83058 | 26.672 | 15 |
| 114 | angular speed (deg/s) | rig.Shin.R.turn_deg | 126, 134, 150–151 | 151 | 24.917 | 800.16 | 450 |
| 115 | step | rig.Shin.R.turn_deg | 126–127, 150, 152 | 152 | -0.0080371 | -26.078 | 15 |
| 116 | change | rig.Shoulder.L.socket | 134–170 | 149 | 6.0643e-08 | 0.149 | 0.05 |
| 117 | step | rig.Shoulder.L.socket | 135 | 135 | 4.2083e-07 | 0.052683 | 0.05 |
| 118 | change | rig.Shoulder.L.turn_deg | 134–135, 150–151, 175 | 151 | 0.37142 | 74.986 | 15 |
| 119 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 134–135, 150–151, 175 | 151 | 11.142 | 2249.6 | 450 |
| 120 | step | rig.Shoulder.L.turn_deg | 134, 136, 150–152, 175 | 152 | 0.056987 | -74.713 | 15 |
| 121 | new risk | rig.Shoulder.L.turn_deg | 135, 151 | 151 | 0.37142 | 74.986 | 35 |
| 122 | change | rig.Shoulder.R.turn_deg | 151 | 151 | 0.18211 | 16.751 | 15 |
| 123 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 151 | 151 | 5.4632 | 502.54 | 450 |
| 124 | step | rig.Shoulder.R.turn_deg | 152 | 152 | -0.010152 | -16.579 | 15 |
| 125 | change | rig.Thigh.L.turn_deg | 126, 151 | 126 | 0.18309 | 23.8 | 15 |
| 126 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 126, 151 | 126 | 5.4927 | 714 | 450 |
| 127 | step | rig.Thigh.L.turn_deg | 126–127, 152 | 126 | -0.0018724 | 23.615 | 15 |
| 128 | change | rig.Thigh.R.turn_deg | 126, 151 | 151 | 0.42384 | 21.193 | 15 |
| 129 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 126, 151 | 151 | 12.715 | 635.78 | 450 |
| 130 | step | rig.Thigh.R.turn_deg | 126, 152 | 152 | -0.011537 | -20.787 | 15 |
| 131 | change | rig.Torso.turn_deg | 151 | 151 | 0.25708 | 16.818 | 15 |
| 132 | angular speed (deg/s) | rig.Torso.turn_deg | 151 | 151 | 7.7124 | 504.55 | 450 |
| 133 | step | rig.Torso.turn_deg | 152 | 152 | 0.016134 | -16.545 | 15 |
| 134 | change | torso.waist.depth | 162–163 | 163 | 1.1598 | 1.3239 | 0.11598 |
| 135 | change | torso.waist.off_center | 135–138, 151–164, 176–178 | 163 | 0.0052708 | 0.13507 | 0.05 |
| 136 | step | torso.waist.off_center | 151, 165, 176 | 151 | 5.5222e-05 | 0.085181 | 0.05 |
| 137 | change | upper.collar.intersects.tunic | 134–150 | 134 | 0 | 1 | 0.5 |
| 138 | new risk | upper.collar.intersects.tunic | 134–150 | 134 | 0 | 1 | 0.5 |
| 139 | step | upper.collar.intersects.tunic | 134, 151 | 134 | 0 | 1 | 0.5 |
| 140 | change | upper.cuff.L.intersects.strap.front | 151–167 | 151 | 0 | 1 | 0.5 |
| 141 | new risk | upper.cuff.L.intersects.strap.front | 151–167 | 151 | 0 | 1 | 0.5 |
| 142 | step | upper.cuff.L.intersects.strap.front | 151, 168 | 151 | 0 | 1 | 0.5 |
| 143 | change | upper.eye.L.center_x | 140–144, 187–219 | 188 | 0.56478 | 0.61705 | 0.04 |
| 144 | step | upper.eye.L.center_y | 135, 166, 211 | 166 | 3.0453e-07 | 0.060625 | 0.04 |
| 145 | change | upper.eye.L.center_y | 187–209 | 189 | 0.77787 | 0.82855 | 0.04 |
| 146 | change | upper.eye.L.max_edge | 166–209 | 166 | 0.046204 | 0.079579 | 0.015 |
| 147 | step | upper.eye.L.max_edge | 166, 210 | 166 | 1.5873e-05 | 0.031647 | 0.015 |
| 148 | change | upper.eye.L.span_x | 166–209 | 166 | 0.44245 | 0.59224 | 0.053094 |
| 149 | step | upper.eye.L.span_x | 166, 210 | 166 | 0.00047824 | 0.13304 | 0.053094 |
| 150 | change | upper.eye.L.span_y | 126–128, 131–135, 163–214 | 163 | 0.50707 | 0.093047 | 0.060848 |
| 151 | step | upper.eye.L.span_y | 126–127, 135, 163, 166, 210–211, 214–215 | 135 | -0.0011446 | 0.46777 | 0.059854 |
| 152 | change | upper.eye.L.span_z | 166–213 | 189 | 0.21603 | 0.28932 | 0.025924 |
| 153 | step | upper.eye.L.span_z | 166, 210 | 166 | 9.4396e-05 | 0.04147 | 0.028667 |
| 154 | change | upper.eye.R.center_x | 187–205, 215–219 | 188 | -0.64844 | -0.60129 | 0.04 |
| 155 | step | upper.eye.R.center_y | 135, 166, 211 | 166 | 3.3604e-05 | 0.060677 | 0.04 |
| 156 | change | upper.eye.R.center_y | 187–209 | 189 | 0.77761 | 0.8285 | 0.04 |
| 157 | change | upper.eye.R.max_edge | 166–209 | 166 | 0.046155 | 0.079655 | 0.015 |
| 158 | step | upper.eye.R.max_edge | 166, 210 | 166 | 9.8224e-06 | 0.031767 | 0.015 |
| 159 | change | upper.eye.R.span_x | 166–209 | 166 | 0.4413 | 0.59203 | 0.052956 |
| 160 | step | upper.eye.R.span_x | 166, 210 | 166 | 0.00046793 | 0.134 | 0.052956 |
| 161 | change | upper.eye.R.span_y | 126–128, 131–134, 163–214 | 134 | 0.51217 | 0.093687 | 0.06146 |
| 162 | step | upper.eye.R.span_y | 126–127, 135, 163, 166, 210–211, 214–215 | 135 | 0.00021079 | 0.47314 | 0.061486 |
| 163 | change | upper.eye.R.span_z | 166–186 | 182 | 0.2386 | 0.28952 | 0.028632 |
| 164 | step | upper.eye.R.span_z | 166, 210 | 166 | 5.1453e-05 | 0.04185 | 0.02862 |
| 165 | change | upper.satchel.intersects.tunic | 126–134, 150–192 | 126 | 0 | 1 | 0.5 |
| 166 | step | upper.satchel.intersects.tunic | 126, 135, 150, 193 | 126 | 0 | 1 | 0.5 |
| 167 | change | upper.scarf.high.center_z | 133–135, 138–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 192–195, 199–203 | 156 | 0.087757 | 0.23748 | 0.04 |
| 168 | step | upper.scarf.high.center_z | 137–138, 152–154, 159–161, 167–169, 174–177, 182–184, 190 | 175 | -0.00066823 | -0.051755 | 0.04 |
| 169 | change | upper.scarf.high.intersects.hood | 169–175 | 169 | 0 | 1 | 0.5 |
| 170 | new risk | upper.scarf.high.intersects.hood | 169–175 | 169 | 0 | 1 | 0.5 |
| 171 | step | upper.scarf.high.intersects.hood | 169, 176 | 169 | 0 | 1 | 0.5 |
| 172 | change | upper.scarf.high.span_x | 141–142, 155–158, 170–174, 185–188 | 172 | 0.18618 | 0.24226 | 0.022342 |
| 173 | step | upper.scarf.high.span_x | 155, 170, 175 | 170 | 0.00013392 | 0.024075 | 0.02231 |
| 174 | change | upper.scarf.high.span_z | 133–137, 139–145, 148–152, 154–160, 162–167, 173–182, 184–190, 193–196, 200–204 | 179 | 0.56426 | 0.79606 | 0.067711 |
| 175 | step | upper.scarf.high.span_z | 133, 137–139, 146–148, 152–154, 161–163, 167–168, 176–178, 182–184, 191–192 | 177 | 0.0030198 | 0.14617 | 0.066838 |
| 176 | change | upper.scarf.low.center_z | 135–137, 141–146, 150–153, 156–161, 165–168, 171–176, 180–183, 186–191 | 159 | 0.078307 | 0.18646 | 0.04 |
| 177 | step | upper.scarf.low.span_x | 136, 151, 166, 181 | 181 | -3.2866e-05 | 0.024691 | 0.02 |
| 178 | change | upper.scarf.low.span_x | 152–153, 167–168, 182–183 | 182 | 0.15976 | 0.1905 | 0.02 |
| 179 | change | upper.scarf.low.span_z | 136–138, 151–154, 157–160, 166–168, 172–175, 181–183, 187–189 | 152 | 0.43678 | 0.55477 | 0.052414 |
| 180 | step | upper.scarf.low.span_z | 136, 151, 166, 181 | 151 | -4.8862e-05 | 0.063925 | 0.052423 |
| 181 | change | upper.sheath.intersects.tunic | 135–139, 143–149 | 135 | 0 | 1 | 0.5 |
| 182 | step | upper.sheath.intersects.tunic | 135, 140, 143, 150 | 135 | 0 | 1 | 0.5 |
| 183 | change | upper.strap.front.center_x | 151–164 | 163 | 0.13302 | 0.074815 | 0.04 |
| 184 | step | upper.strap.front.center_x | 151 | 151 | -0.00038028 | -0.053006 | 0.04 |
| 185 | change | upper.strap.front.intersects.buckle | 167–174 | 167 | 1 | 0 | 0.5 |
| 186 | step | upper.strap.front.intersects.buckle | 167, 175 | 167 | 0 | -1 | 0.5 |
| 187 | change | upper.strap.front.max_edge | 134–149, 151–164, 167–174, 176–178 | 137 | 0.033319 | 0.07001 | 0.015 |
| 188 | step | upper.strap.front.max_edge | 134–135, 150 | 135 | 2.9566e-05 | 0.018069 | 0.015 |
| 189 | change | upper.strap.front.span_y | 126–133, 151–165, 176–180 | 152 | 1.3379 | 1.0386 | 0.16054 |
| 190 | step | upper.strap.front.span_y | 126, 151 | 151 | 0.00043677 | -0.21974 | 0.16054 |
| 191 | change | upper.strap.front.span_z | 127–133, 151–166, 175–180, 188 | 155 | 0.80593 | 0.9876 | 0.096712 |
| 192 | change | upper.strap.rear.max_edge | 136 | 136 | 0.032499 | 0.049817 | 0.015 |
