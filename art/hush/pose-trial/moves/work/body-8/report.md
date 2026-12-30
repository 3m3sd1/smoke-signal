# Whole-body comparison

Frames 105–235 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\quiet-context.blend

Candidate ..\landed-8.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 137–170 | 140 | 0.30261 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 138 | 138 | 2.856e-05 | 0.056475 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 151–171 | 161 | 156.94 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 153 | 153 | 4.4688 | 464.83 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 153 | 153 | 0.14896 | -15.494 | 15 |
| 6 | change | arm.L.elbow_z | 127–133, 135–181, 187–192 | 147 | 2.1096 | 2.7359 | 0.05 |
| 7 | step | arm.L.elbow_z | 127–128, 133–139, 149–154, 166–169, 173–176, 179–181, 187 | 175 | 0.0027699 | -0.28116 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 165 | 165 | -0.0051107 | 0.12819 | 0.05 |
| 9 | change | arm.L.glove_length | 127–167 | 128 | 0.79526 | 0.70858 | 0.079526 |
| 10 | change | arm.L.knuckle_crown_radius | 127–177 | 146 | 0.14676 | 0.18099 | 0.022014 |
| 11 | change | arm.L.shoulder_offset | 137–170 | 143 | 1.1934e-07 | 0.149 | 0.055 |
| 12 | change | arm.L.sleeve_50_area | 138–151 | 146 | 0.21835 | 0.26096 | 0.034935 |
| 13 | change | arm.L.sleeve_80_fallback | 159–164 | 159 | 0 | 1 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 159, 165 | 159 | 0 | 1 | 0.5 |
| 15 | change | arm.L.wrist_angle_deg | 127–177 | 131 | 24.761 | 2.716e-05 | 18 |
| 16 | change | arm.L.wrist_z | 127–160, 162–164, 166–174, 176–182, 185–192 | 147 | 1.8993 | 3.0591 | 0.05 |
| 17 | step | arm.L.wrist_z | 127–128, 133–139, 149–154, 162–163, 167–169, 172–176, 180–181 | 151 | -0.0041035 | -0.3318 | 0.05 |
| 18 | reversal | arm.L.wrist_z | 159–160, 165–166, 177 | 166 | -0.0057518 | 0.19194 | 0.05 |
| 19 | change | arm.R.elbow_z | 127–166, 168–180, 182–185, 187–192 | 164 | 2.1166 | 1.8382 | 0.05 |
| 20 | step | arm.R.elbow_z | 127–128, 151, 167–169, 173–177, 179–181, 187–188 | 167 | -6.2943e-05 | 0.21606 | 0.05 |
| 21 | change | arm.R.wrist_z | 127–166, 168–180, 182–185, 187–192 | 164 | 1.876 | 1.5921 | 0.05 |
| 22 | step | arm.R.wrist_z | 127–128, 151, 166–169, 173–177, 179–181, 187–188 | 167 | 0.00014043 | 0.21917 | 0.05 |
| 23 | change | boot.L.sole.ground_z | 167–174, 181–186 | 171 | 1.304e-06 | 0.37531 | 0.015 |
| 24 | step | boot.L.sole.ground_z | 167–170, 172–175, 181–183, 185–187 | 167 | 4.4267e-13 | 0.15014 | 0.015 |
| 25 | change | boot.L.sole.top_z | 167–174, 181–186 | 171 | 0.078444 | 0.45375 | 0.015 |
| 26 | step | boot.L.sole.top_z | 167–170, 172–175, 181–183, 185–187 | 167 | 9.3516e-09 | 0.15014 | 0.015 |
| 27 | change | boot.R.sole.ground_z | 167–174, 181–186 | 171 | 2.6195e-07 | 0.37531 | 0.015 |
| 28 | step | boot.R.sole.ground_z | 167–170, 172–175, 181–183, 185–187 | 167 | -1.1921e-07 | 0.15013 | 0.015 |
| 29 | change | boot.R.sole.top_z | 167–174, 181–186 | 171 | 0.078443 | 0.45375 | 0.015 |
| 30 | step | boot.R.sole.top_z | 167–170, 172–175, 181–183, 185–187 | 167 | -1.3791e-07 | 0.15013 | 0.015 |
| 31 | change | hips.hem.drop.back | 128–133, 150–166, 176–179 | 164 | 0.51604 | 0.42627 | 0.04 |
| 32 | change | hips.hem.drop.front | 127–134, 150–181, 187–191 | 158 | 0.52385 | 0.38571 | 0.04 |
| 33 | step | hips.hem.drop.front | 150 | 150 | 0.00091781 | -0.046333 | 0.04 |
| 34 | change | hips.hem.drop.left | 128–133, 151–165, 176–179 | 152 | 0.44264 | 0.36713 | 0.04 |
| 35 | change | hips.hem.drop.left_back | 128–133, 150–166, 176–179 | 152 | 0.50589 | 0.42473 | 0.04 |
| 36 | change | hips.hem.drop.left_front | 127–135, 149–167, 175–180, 187–192 | 152 | 0.49444 | 0.31398 | 0.04 |
| 37 | step | hips.hem.drop.left_front | 127–128, 134–135, 150–151, 166–167, 176, 180 | 150 | -0.00042509 | -0.060393 | 0.04 |
| 38 | change | hips.hem.drop.right | 128–133, 150–166, 176–179, 188–190 | 164 | 0.4406 | 0.33894 | 0.04 |
| 39 | change | hips.hem.drop.right_back | 128–133, 150–166, 176–179, 188–190 | 164 | 0.50919 | 0.40237 | 0.04 |
| 40 | change | hips.hem.drop.right_front | 127–134, 149–192 | 164 | 0.51409 | 0.27593 | 0.04 |
| 41 | step | hips.hem.drop.right_front | 127–128, 134–135, 150–151, 166–167, 175–176, 180–181 | 180 | 0.00025448 | 0.07199 | 0.04 |
| 42 | change | hips.hem.min_radius | 151–160, 162–165 | 155 | 0.66264 | 0.55612 | 0.09277 |
| 43 | change | hips.hem.off_center | 127–134, 149–192 | 158 | 0.022944 | 0.21896 | 0.05 |
| 44 | step | hips.hem.off_center | 127, 135, 150, 180 | 150 | -0.00062988 | 0.065391 | 0.05 |
| 45 | change | hips.lining.depth | 152–158, 163–164 | 156 | 1.2145 | 1.0853 | 0.12145 |
| 46 | change | hips.lining.min_radius | 128–133, 150–165, 176–179 | 155 | 0.60468 | 0.47554 | 0.084655 |
| 47 | change | hips.lining.off_center | 129–132, 151–165, 177–178 | 152 | 0.011723 | 0.076691 | 0.05 |
| 48 | change | hips.tunic.min_radius | 152–158, 163–164 | 158 | 0.63278 | 0.54037 | 0.08859 |
| 49 | change | hips.tunic.off_center | 127–134, 150–180, 187–192 | 164 | 0.022763 | 0.19928 | 0.05 |
| 50 | step | hips.tunic.off_center | 150, 180 | 150 | -0.00037692 | 0.054662 | 0.05 |
| 51 | change | leg.L.calf.min_radius | 127–134, 150–167, 170–180, 187–191 | 164 | 0.25499 | 0.098478 | 0.035698 |
| 52 | step | leg.L.calf.min_radius | 128, 134, 150–151, 167, 176, 180–181 | 150 | -0.00046543 | -0.062265 | 0.037731 |
| 53 | change | leg.L.calf.off_center | 128–133, 150–167, 175–180, 187–191 | 158 | 0.08667 | 0.23627 | 0.05 |
| 54 | step | leg.L.calf.off_center | 150–151, 180 | 150 | 0.0003048 | 0.069604 | 0.05 |
| 55 | change | leg.L.cuff_overlap | 155–158, 163–165, 177 | 164 | 0.26122 | 0.32655 | 0.04 |
| 56 | step | leg.L.cuff_overlap | 166 | 166 | -2.3342e-07 | -0.041642 | 0.04 |
| 57 | change | leg.L.knee.depth | 127–134, 150–151 | 129 | 0.80358 | 0.91947 | 0.080358 |
| 58 | change | leg.L.knee.off_center | 128–133 | 129 | 0.10236 | 0.15783 | 0.05 |
| 59 | change | leg.L.thigh.depth | 151–165, 176–178 | 177 | 0.74062 | 0.83645 | 0.074062 |
| 60 | step | leg.L.thigh.depth | 151, 167, 176, 180 | 151 | -9.4384e-05 | 0.1105 | 0.074345 |
| 61 | change | leg.R.calf.min_radius | 127–134, 150–166, 176–179, 188–190 | 152 | 0.279 | 0.14008 | 0.03906 |
| 62 | step | leg.R.calf.min_radius | 127–128, 134–135, 150–151 | 151 | 0.000554 | -0.050439 | 0.038986 |
| 63 | change | leg.R.calf.off_center | 127–134, 150–166, 176–179 | 152 | 0.078504 | 0.2139 | 0.05 |
| 64 | step | leg.R.calf.off_center | 150–151 | 150 | -0.000299 | 0.054668 | 0.05 |
| 65 | change | leg.R.knee.depth | 128–134, 150–166, 175–179, 188–191 | 161 | 0.79512 | 0.9194 | 0.079512 |
| 66 | change | leg.R.knee.off_center | 150–151, 158–166, 176–179 | 161 | 0.098288 | 0.15738 | 0.05 |
| 67 | step | leg.R.thigh.depth | 151 | 151 | 9.8847e-05 | 0.0857 | 0.074499 |
| 68 | change | rig.Elbow.L.turn_deg | 137–139, 150–153 | 151 | 0.32492 | 26.137 | 15 |
| 69 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 137–139, 150–153 | 151 | 9.7477 | 784.12 | 450 |
| 70 | step | rig.Elbow.L.turn_deg | 140 | 140 | -0.04034 | -18.568 | 15 |
| 71 | change | rig.Hand.L.turn_deg | 137–139, 150–153 | 151 | 0.26634 | 26.137 | 15 |
| 72 | angular speed (deg/s) | rig.Hand.L.turn_deg | 137–139, 150–153 | 151 | 7.9903 | 784.12 | 450 |
| 73 | step | rig.Hand.L.turn_deg | 140 | 140 | -0.047274 | -18.568 | 15 |
| 74 | change | rig.Hem.L.socket | 127–135, 149–192 | 152 | 0.043112 | 0.30012 | 0.05 |
| 75 | step | rig.Hem.L.socket | 127–128, 134–135, 149–151, 167, 176, 180, 193 | 150 | 0.00027358 | 0.090667 | 0.05 |
| 76 | change | rig.Hem.R.socket | 127–135, 149–192 | 164 | 0.050638 | 0.34946 | 0.05 |
| 77 | step | rig.Hem.R.socket | 127–128, 134–135, 149–151, 166–167, 175–176, 180–181, 193 | 150 | 0.0011823 | 0.10155 | 0.05 |
| 78 | change | rig.Pelvis.socket | 127–134, 149–180, 187–192 | 163 | 0.029969 | 0.34497 | 0.05 |
| 79 | step | rig.Pelvis.socket | 127–128, 134–135, 150–151, 166–167, 175–177, 179–181 | 151 | 0.00023639 | 0.10439 | 0.05 |
| 80 | change | rig.Shoulder.L.socket | 136–170 | 143 | 1.1934e-07 | 0.149 | 0.05 |
| 81 | change | rig.Shoulder.L.turn_deg | 137–139, 151–153 | 151 | 0.37142 | 24.375 | 15 |
| 82 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 137–139, 150–153 | 151 | 11.142 | 731.25 | 450 |
| 83 | step | rig.Shoulder.L.turn_deg | 140 | 140 | -0.032922 | -16.944 | 15 |
| 84 | change | torso.waist.depth | 162–163 | 163 | 1.1598 | 1.3239 | 0.11598 |
| 85 | change | torso.waist.off_center | 151–164, 176–178 | 163 | 0.0052708 | 0.13507 | 0.05 |
| 86 | step | torso.waist.off_center | 165 | 165 | 0.00049094 | -0.081908 | 0.05 |
| 87 | shared risk | upper.collar.intersects.tunic | 105–235 | 105 | 1 | 1 | 0.5 |
| 88 | change | upper.cuff.L.intersects.strap.front | 153–167 | 153 | 0 | 1 | 0.5 |
| 89 | new risk | upper.cuff.L.intersects.strap.front | 153–167 | 153 | 0 | 1 | 0.5 |
| 90 | step | upper.cuff.L.intersects.strap.front | 153, 168 | 153 | 0 | 1 | 0.5 |
| 91 | change | upper.eye.L.center_x | 140–144, 187–219 | 188 | 0.56477 | 0.61624 | 0.04 |
| 92 | change | upper.eye.L.center_y | 140–144, 166–209 | 189 | 0.77786 | 0.83858 | 0.04 |
| 93 | step | upper.eye.L.center_y | 163, 166 | 166 | 4.1168e-07 | 0.072138 | 0.04 |
| 94 | change | upper.eye.L.center_z | 166–169 | 168 | 1.1439 | 1.1914 | 0.04 |
| 95 | change | upper.eye.L.intersects.face | 135–144, 151–162, 165–211 | 135 | 1 | 0 | 0.5 |
| 96 | step | upper.eye.L.intersects.face | 135, 145, 151, 163, 165, 212 | 135 | 0 | -1 | 0.5 |
| 97 | change | upper.eye.L.max_edge | 166–210 | 168 | 0.049254 | 0.10251 | 0.015 |
| 98 | step | upper.eye.L.max_edge | 166, 210 | 166 | 2.5202e-05 | 0.044426 | 0.015 |
| 99 | step | upper.eye.L.span_x | 163, 165 | 165 | 0.00062646 | 0.07711 | 0.057438 |
| 100 | change | upper.eye.L.span_x | 165–211 | 166 | 0.47917 | 0.58807 | 0.057501 |
| 101 | change | upper.eye.L.span_y | 126–128, 131–145, 150–214 | 136 | 0.23874 | 0.53574 | 0.028649 |
| 102 | step | upper.eye.L.span_y | 126–127, 135–136, 145–146, 150–151, 163, 166, 210–211, 214–215 | 163 | 9.2923e-07 | -0.43319 | 0.029254 |
| 103 | change | upper.eye.L.span_z | 136–139, 150–162 | 154 | 0.25232 | 0.20081 | 0.030279 |
| 104 | step | upper.eye.L.span_z | 136, 163 | 163 | 0.00018616 | 0.061089 | 0.030591 |
| 105 | change | upper.eye.R.center_x | 187–207 | 188 | -0.64848 | -0.60048 | 0.04 |
| 106 | change | upper.eye.R.center_y | 140–144, 166–209 | 189 | 0.77773 | 0.83859 | 0.04 |
| 107 | step | upper.eye.R.center_y | 163, 166 | 166 | 1.8261e-05 | 0.072158 | 0.04 |
| 108 | change | upper.eye.R.center_z | 166–169, 186–210 | 189 | 1.117 | 1.1835 | 0.04 |
| 109 | change | upper.eye.R.intersects.face | 135–144, 151–162, 165–211 | 135 | 1 | 0 | 0.5 |
| 110 | step | upper.eye.R.intersects.face | 135, 145, 151, 163, 165, 212 | 135 | 0 | -1 | 0.5 |
| 111 | change | upper.eye.R.max_edge | 166–209 | 168 | 0.04918 | 0.10226 | 0.015 |
| 112 | step | upper.eye.R.max_edge | 166, 210 | 166 | 1.7002e-05 | 0.044165 | 0.015 |
| 113 | step | upper.eye.R.span_x | 163, 165 | 165 | 0.00052213 | 0.076296 | 0.057289 |
| 114 | change | upper.eye.R.span_x | 165–211 | 167 | 0.47838 | 0.58735 | 0.057406 |
| 115 | change | upper.eye.R.span_y | 126–128, 131–145, 150–214 | 154 | 0.24595 | 0.54474 | 0.029514 |
| 116 | step | upper.eye.R.span_y | 126–127, 135–136, 145–146, 150–151, 163, 166, 210–211, 214–215 | 163 | -0.00010922 | -0.43763 | 0.029396 |
| 117 | change | upper.eye.R.span_z | 136–145, 150–162, 188–204 | 143 | 0.254 | 0.19147 | 0.03048 |
| 118 | step | upper.eye.R.span_z | 136, 163 | 163 | 5.4229e-05 | 0.060773 | 0.030561 |
| 119 | change | upper.satchel.intersects.tunic | 127–134, 149–192 | 127 | 0 | 1 | 0.5 |
| 120 | step | upper.satchel.intersects.tunic | 127, 135, 149, 193 | 127 | 0 | 1 | 0.5 |
| 121 | change | upper.scarf.high.center_z | 133–135, 138–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 192–195, 199–203 | 156 | 0.087757 | 0.23748 | 0.04 |
| 122 | step | upper.scarf.high.center_z | 137–138, 152–154, 159–161, 167–169, 174–177, 182–184, 190 | 175 | -0.00066823 | -0.051755 | 0.04 |
| 123 | change | upper.scarf.high.intersects.hood | 169–176 | 169 | 0 | 1 | 0.5 |
| 124 | new risk | upper.scarf.high.intersects.hood | 169–176 | 169 | 0 | 1 | 0.5 |
| 125 | step | upper.scarf.high.intersects.hood | 169, 177 | 169 | 0 | 1 | 0.5 |
| 126 | change | upper.scarf.high.span_x | 141–142, 155–158, 170–174, 185–188 | 172 | 0.18618 | 0.24226 | 0.022342 |
| 127 | step | upper.scarf.high.span_x | 155, 170, 175 | 170 | 0.00013392 | 0.024075 | 0.02231 |
| 128 | change | upper.scarf.high.span_z | 133–137, 139–145, 148–152, 154–160, 162–167, 173–182, 184–190, 193–196, 200–204 | 179 | 0.56426 | 0.79606 | 0.067711 |
| 129 | step | upper.scarf.high.span_z | 133, 137–139, 146–148, 152–154, 161–163, 167–168, 176–178, 182–184, 191–192 | 177 | 0.0030198 | 0.14617 | 0.066838 |
| 130 | change | upper.scarf.low.center_z | 135–137, 141–146, 150–153, 156–161, 165–168, 171–176, 180–183, 186–191 | 159 | 0.078307 | 0.18646 | 0.04 |
| 131 | step | upper.scarf.low.span_x | 136, 151, 166, 181 | 181 | -3.2866e-05 | 0.024691 | 0.02 |
| 132 | change | upper.scarf.low.span_x | 152–153, 167–168, 182–183 | 182 | 0.15976 | 0.1905 | 0.02 |
| 133 | change | upper.scarf.low.span_z | 136–138, 151–154, 157–160, 166–168, 172–175, 181–183, 187–189 | 152 | 0.43678 | 0.55477 | 0.052414 |
| 134 | step | upper.scarf.low.span_z | 136, 151, 166, 181 | 151 | -4.8862e-05 | 0.063925 | 0.052423 |
| 135 | change | upper.sheath.intersects.tunic | 147 | 147 | 0 | 1 | 0.5 |
| 136 | step | upper.sheath.intersects.tunic | 147–148 | 147 | 0 | 1 | 0.5 |
| 137 | change | upper.strap.front.center_x | 151–164 | 163 | 0.13302 | 0.074815 | 0.04 |
| 138 | change | upper.strap.front.intersects.buckle | 167–173 | 167 | 1 | 0 | 0.5 |
| 139 | step | upper.strap.front.intersects.buckle | 167, 174 | 167 | 0 | -1 | 0.5 |
| 140 | change | upper.strap.front.max_edge | 135–148, 151–164, 167–173, 177–178 | 147 | 0.033444 | 0.060104 | 0.015 |
| 141 | step | upper.strap.front.max_edge | 135, 149 | 149 | 7.3914e-06 | -0.016189 | 0.015 |
| 142 | change | upper.strap.front.span_y | 128–133, 150–165, 176–180 | 152 | 1.3379 | 1.0386 | 0.16054 |
| 143 | change | upper.strap.front.span_z | 128–133, 150–166, 175–180, 188 | 155 | 0.80593 | 0.9876 | 0.096712 |
