# Whole-body comparison

Frames 105–235 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\quiet-context.blend

Candidate ..\landed-9.blend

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
| 15 | change | arm.L.wrist_angle_deg | 127–174 | 131 | 24.761 | 3.7264e-05 | 18 |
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
| 38 | step | hips.hem.drop.left_back | 126, 151 | 151 | -3.8119e-05 | -0.059242 | 0.04 |
| 39 | change | hips.hem.drop.left_front | 126–134, 150–167, 175–180, 187–192 | 151 | 0.49491 | 0.31264 | 0.04 |
| 40 | step | hips.hem.drop.left_front | 126–127, 134–135, 150–151, 166–167, 175–176, 180 | 151 | -0.00043415 | -0.12753 | 0.04 |
| 41 | change | hips.hem.drop.right | 126–133, 151–166, 175–179, 188–190 | 164 | 0.4406 | 0.33894 | 0.04 |
| 42 | step | hips.hem.drop.right | 126, 151 | 151 | 0.00042735 | -0.066612 | 0.04 |
| 43 | change | hips.hem.drop.right_back | 126–133, 151–166, 175–179, 188–190 | 164 | 0.50919 | 0.40237 | 0.04 |
| 44 | step | hips.hem.drop.right_back | 126, 151 | 151 | 0.00018539 | -0.064912 | 0.04 |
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
| 137 | shared risk | upper.collar.intersects.tunic | 105–235 | 105 | 1 | 1 | 0.5 |
| 138 | change | upper.cuff.L.intersects.strap.front | 151–167 | 151 | 0 | 1 | 0.5 |
| 139 | new risk | upper.cuff.L.intersects.strap.front | 151–167 | 151 | 0 | 1 | 0.5 |
| 140 | step | upper.cuff.L.intersects.strap.front | 151, 168 | 151 | 0 | 1 | 0.5 |
| 141 | change | upper.eye.L.center_x | 140–144, 187–219 | 188 | 0.56477 | 0.61624 | 0.04 |
| 142 | change | upper.eye.L.center_y | 140–144, 166–209 | 189 | 0.77786 | 0.83858 | 0.04 |
| 143 | step | upper.eye.L.center_y | 163, 166 | 166 | 4.1168e-07 | 0.072138 | 0.04 |
| 144 | change | upper.eye.L.center_z | 166–169 | 168 | 1.1439 | 1.1914 | 0.04 |
| 145 | change | upper.eye.L.intersects.face | 135–144, 151–162, 165–211 | 135 | 1 | 0 | 0.5 |
| 146 | step | upper.eye.L.intersects.face | 135, 145, 151, 163, 165, 212 | 135 | 0 | -1 | 0.5 |
| 147 | change | upper.eye.L.max_edge | 166–210 | 168 | 0.049254 | 0.10251 | 0.015 |
| 148 | step | upper.eye.L.max_edge | 166, 210 | 166 | 2.5202e-05 | 0.044426 | 0.015 |
| 149 | step | upper.eye.L.span_x | 163, 165 | 165 | 0.00062646 | 0.077109 | 0.057438 |
| 150 | change | upper.eye.L.span_x | 165–211 | 166 | 0.47917 | 0.58807 | 0.057501 |
| 151 | change | upper.eye.L.span_y | 126–128, 131–145, 150–214 | 136 | 0.23874 | 0.53027 | 0.028649 |
| 152 | step | upper.eye.L.span_y | 126–127, 135–136, 145–146, 150–151, 163, 166, 210–211, 214–215 | 163 | 9.2923e-07 | -0.43319 | 0.029254 |
| 153 | change | upper.eye.L.span_z | 136–139, 151–162 | 151 | 0.25101 | 0.1984 | 0.030121 |
| 154 | step | upper.eye.L.span_z | 136, 163 | 163 | 0.00018616 | 0.061089 | 0.030591 |
| 155 | change | upper.eye.R.center_x | 187–207 | 188 | -0.64848 | -0.60048 | 0.04 |
| 156 | change | upper.eye.R.center_y | 140–144, 166–209 | 189 | 0.77773 | 0.83859 | 0.04 |
| 157 | step | upper.eye.R.center_y | 163, 166 | 166 | 1.8261e-05 | 0.072158 | 0.04 |
| 158 | change | upper.eye.R.center_z | 166–169, 186–210 | 189 | 1.117 | 1.1835 | 0.04 |
| 159 | change | upper.eye.R.intersects.face | 135–144, 151–162, 165–211 | 135 | 1 | 0 | 0.5 |
| 160 | step | upper.eye.R.intersects.face | 135, 145, 151, 163, 165, 212 | 135 | 0 | -1 | 0.5 |
| 161 | change | upper.eye.R.max_edge | 166–209 | 168 | 0.04918 | 0.10226 | 0.015 |
| 162 | step | upper.eye.R.max_edge | 166, 210 | 166 | 1.7002e-05 | 0.044164 | 0.015 |
| 163 | step | upper.eye.R.span_x | 163, 165 | 165 | 0.00052213 | 0.076297 | 0.057289 |
| 164 | change | upper.eye.R.span_x | 165–211 | 167 | 0.47838 | 0.58735 | 0.057406 |
| 165 | change | upper.eye.R.span_y | 126–128, 131–145, 150–214 | 151 | 0.24636 | 0.54577 | 0.029563 |
| 166 | step | upper.eye.R.span_y | 126–127, 135–136, 145–146, 150–151, 163, 166, 210–211, 214–215 | 163 | -0.00010922 | -0.43763 | 0.029396 |
| 167 | change | upper.eye.R.span_z | 136–145, 150–162, 188–204 | 143 | 0.254 | 0.19147 | 0.03048 |
| 168 | step | upper.eye.R.span_z | 136, 163 | 163 | 5.4229e-05 | 0.060774 | 0.030561 |
| 169 | change | upper.satchel.intersects.tunic | 126–134, 150–192 | 126 | 0 | 1 | 0.5 |
| 170 | step | upper.satchel.intersects.tunic | 126, 135, 150, 193 | 126 | 0 | 1 | 0.5 |
| 171 | change | upper.scarf.high.center_z | 133–135, 138–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 192–195, 199–203 | 156 | 0.087757 | 0.23748 | 0.04 |
| 172 | step | upper.scarf.high.center_z | 137–138, 152–154, 159–161, 167–169, 174–177, 182–184, 190 | 175 | -0.00066823 | -0.051755 | 0.04 |
| 173 | change | upper.scarf.high.intersects.hood | 169–175 | 169 | 0 | 1 | 0.5 |
| 174 | new risk | upper.scarf.high.intersects.hood | 169–175 | 169 | 0 | 1 | 0.5 |
| 175 | step | upper.scarf.high.intersects.hood | 169, 176 | 169 | 0 | 1 | 0.5 |
| 176 | change | upper.scarf.high.span_x | 141–142, 155–158, 170–174, 185–188 | 172 | 0.18618 | 0.24226 | 0.022342 |
| 177 | step | upper.scarf.high.span_x | 155, 170, 175 | 170 | 0.00013392 | 0.024075 | 0.02231 |
| 178 | change | upper.scarf.high.span_z | 133–137, 139–145, 148–152, 154–160, 162–167, 173–182, 184–190, 193–196, 200–204 | 179 | 0.56426 | 0.79606 | 0.067711 |
| 179 | step | upper.scarf.high.span_z | 133, 137–139, 146–148, 152–154, 161–163, 167–168, 176–178, 182–184, 191–192 | 177 | 0.0030198 | 0.14617 | 0.066838 |
| 180 | change | upper.scarf.low.center_z | 135–137, 141–146, 150–153, 156–161, 165–168, 171–176, 180–183, 186–191 | 159 | 0.078307 | 0.18646 | 0.04 |
| 181 | step | upper.scarf.low.span_x | 136, 151, 166, 181 | 181 | -3.2866e-05 | 0.024691 | 0.02 |
| 182 | change | upper.scarf.low.span_x | 152–153, 167–168, 182–183 | 182 | 0.15976 | 0.1905 | 0.02 |
| 183 | change | upper.scarf.low.span_z | 136–138, 151–154, 157–160, 166–168, 172–175, 181–183, 187–189 | 152 | 0.43678 | 0.55477 | 0.052414 |
| 184 | step | upper.scarf.low.span_z | 136, 151, 166, 181 | 151 | -4.8862e-05 | 0.063925 | 0.052423 |
| 185 | change | upper.sheath.intersects.tunic | 135–139, 143–149 | 135 | 0 | 1 | 0.5 |
| 186 | step | upper.sheath.intersects.tunic | 135, 140, 143, 150 | 135 | 0 | 1 | 0.5 |
| 187 | change | upper.strap.front.center_x | 151–164 | 163 | 0.13302 | 0.074815 | 0.04 |
| 188 | step | upper.strap.front.center_x | 151 | 151 | -0.00038028 | -0.053006 | 0.04 |
| 189 | change | upper.strap.front.intersects.buckle | 167–174 | 167 | 1 | 0 | 0.5 |
| 190 | step | upper.strap.front.intersects.buckle | 167, 175 | 167 | 0 | -1 | 0.5 |
| 191 | change | upper.strap.front.max_edge | 134–149, 151–164, 167–174, 176–178 | 137 | 0.033319 | 0.07001 | 0.015 |
| 192 | step | upper.strap.front.max_edge | 134–135, 150 | 135 | 2.9566e-05 | 0.018069 | 0.015 |
| 193 | change | upper.strap.front.span_y | 126–133, 151–165, 176–180 | 152 | 1.3379 | 1.0386 | 0.16054 |
| 194 | step | upper.strap.front.span_y | 126, 151 | 151 | 0.00043677 | -0.21974 | 0.16054 |
| 195 | change | upper.strap.front.span_z | 127–133, 151–166, 175–180, 188 | 155 | 0.80593 | 0.9876 | 0.096712 |
| 196 | change | upper.strap.rear.max_edge | 136 | 136 | 0.032499 | 0.049817 | 0.015 |
