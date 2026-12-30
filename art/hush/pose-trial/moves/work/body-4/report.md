# Whole-body comparison

Frames 105–235 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\quiet-context.blend

Candidate ..\landed-4.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 136–170 | 142 | 0.30267 | 0.47328 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 138–172 | 161 | 156.94 | 77.371 | 15 |
| 3 | change | arm.L.elbow_z | 123–130, 132–166, 168–181, 187–192 | 163 | 2.0363 | 1.4521 | 0.05 |
| 4 | step | arm.L.elbow_z | 123–124, 129–132, 149–157, 162–163, 166–170, 173–176, 179–181, 187 | 167 | -0.0037677 | 0.28448 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 165 | 165 | -0.0051107 | 0.12324 | 0.05 |
| 6 | change | arm.L.glove_length | 137–167 | 139 | 0.79517 | 0.70517 | 0.079517 |
| 7 | change | arm.L.knuckle_crown_radius | 127–177 | 129 | 0.14676 | 0.18099 | 0.022014 |
| 8 | change | arm.L.shoulder_offset | 136–170 | 149 | 6.0643e-08 | 0.148 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 140–151 | 146 | 0.21835 | 0.25791 | 0.034935 |
| 10 | step | arm.L.sleeve_80_area | 155 | 155 | -5.0867e-05 | -0.031193 | 0.031023 |
| 11 | change | arm.L.sleeve_80_fallback | 155–168 | 155 | 0 | 1 | 0.5 |
| 12 | step | arm.L.sleeve_80_fallback | 155, 169 | 155 | 0 | 1 | 0.5 |
| 13 | change | arm.L.wrist_angle_deg | 139–178 | 142 | 24.513 | 1.2892e-05 | 18 |
| 14 | change | arm.L.wrist_z | 122–153, 155–174, 176–181, 185–192 | 147 | 1.8993 | 2.8921 | 0.05 |
| 15 | step | arm.L.wrist_z | 122–125, 129–132, 134–141, 148–157, 162–163, 167–169, 173–176, 180–181 | 175 | 0.0034933 | -0.32712 | 0.05 |
| 16 | reversal | arm.L.wrist_z | 159–161, 165–166, 177, 187 | 166 | -0.0057518 | 0.1908 | 0.05 |
| 17 | change | arm.R.elbow_z | 123–149, 152–166, 168–180, 182–185, 187–192 | 164 | 2.1166 | 1.8132 | 0.05 |
| 18 | step | arm.R.elbow_z | 149–150, 152–153, 166–169, 173–177, 179–181, 187–188 | 167 | -6.2943e-05 | 0.22465 | 0.05 |
| 19 | change | arm.R.wrist_z | 123–149, 152–166, 168–180, 182–185, 187–192 | 164 | 1.876 | 1.5671 | 0.05 |
| 20 | step | arm.R.wrist_z | 149–150, 152–153, 166–169, 173–177, 179–181, 187–188 | 167 | 0.00014043 | 0.22777 | 0.05 |
| 21 | change | boot.L.sole.ground_z | 167–174, 181–186 | 171 | 1.304e-06 | 0.37531 | 0.015 |
| 22 | step | boot.L.sole.ground_z | 167–170, 172–175, 181–183, 185–187 | 167 | 4.4267e-13 | 0.15014 | 0.015 |
| 23 | change | boot.L.sole.top_z | 167–174, 181–186 | 171 | 0.078444 | 0.45375 | 0.015 |
| 24 | step | boot.L.sole.top_z | 167–170, 172–175, 181–183, 185–187 | 167 | 9.3516e-09 | 0.15014 | 0.015 |
| 25 | change | boot.R.sole.ground_z | 167–174, 181–186 | 171 | 2.6195e-07 | 0.37531 | 0.015 |
| 26 | step | boot.R.sole.ground_z | 167–170, 172–175, 181–183, 185–187 | 167 | -1.1921e-07 | 0.15013 | 0.015 |
| 27 | change | boot.R.sole.top_z | 167–174, 181–186 | 171 | 0.078443 | 0.45375 | 0.015 |
| 28 | step | boot.R.sole.top_z | 167–170, 172–175, 181–183, 185–187 | 167 | -1.3791e-07 | 0.15013 | 0.015 |
| 29 | change | hips.hem.drop.back | 125–128, 152–166, 176–179 | 164 | 0.51604 | 0.41899 | 0.04 |
| 30 | change | hips.hem.drop.front | 123–130, 152–181, 187–191 | 157 | 0.52385 | 0.37846 | 0.04 |
| 31 | step | hips.hem.drop.front | 152 | 152 | 0.0007668 | -0.048788 | 0.04 |
| 32 | change | hips.hem.drop.left | 125–128, 153–166, 176–179 | 154 | 0.44278 | 0.36186 | 0.04 |
| 33 | change | hips.hem.drop.left_back | 124–129, 152–166, 176–179 | 154 | 0.50574 | 0.41989 | 0.04 |
| 34 | change | hips.hem.drop.left_front | 123–130, 151–167, 175–180, 187–192 | 154 | 0.49329 | 0.30478 | 0.04 |
| 35 | step | hips.hem.drop.left_front | 123–124, 131, 152–153, 166–167, 176, 180 | 152 | -0.00046618 | -0.063796 | 0.04 |
| 36 | change | hips.hem.drop.right | 124–129, 152–166, 176–179, 188–190 | 157 | 0.4449 | 0.34062 | 0.04 |
| 37 | change | hips.hem.drop.right_back | 124–129, 152–166, 176–179, 188–190 | 164 | 0.50919 | 0.39349 | 0.04 |
| 38 | change | hips.hem.drop.right_front | 123–130, 151–192 | 164 | 0.51409 | 0.25992 | 0.04 |
| 39 | step | hips.hem.drop.right_front | 123, 131, 151–153, 166–167, 175–176, 180–181 | 152 | 0.00087021 | -0.073557 | 0.04 |
| 40 | change | hips.hem.min_radius | 153–165 | 155 | 0.66264 | 0.55244 | 0.09277 |
| 41 | change | hips.hem.off_center | 123–130, 151–192 | 157 | 0.021963 | 0.22643 | 0.05 |
| 42 | step | hips.hem.off_center | 152, 180 | 152 | -0.00038471 | 0.068726 | 0.05 |
| 43 | change | hips.lining.depth | 153–158, 162–164 | 156 | 1.2145 | 1.0797 | 0.12145 |
| 44 | change | hips.lining.min_radius | 125–128, 152–166, 176–179 | 155 | 0.60468 | 0.47 | 0.084655 |
| 45 | change | hips.lining.off_center | 153–165, 177–178 | 163 | 0.017209 | 0.086026 | 0.05 |
| 46 | change | hips.tunic.min_radius | 154–158, 162–164 | 157 | 0.63308 | 0.53746 | 0.088632 |
| 47 | change | hips.tunic.off_center | 123–130, 151–180, 187–192 | 164 | 0.022763 | 0.21026 | 0.05 |
| 48 | step | hips.tunic.off_center | 152, 180 | 152 | -0.00020608 | 0.058259 | 0.05 |
| 49 | change | leg.L.calf.min_radius | 123–130, 152–167, 170–180, 187–191 | 164 | 0.25499 | 0.088994 | 0.035698 |
| 50 | step | leg.L.calf.min_radius | 124, 130, 152–153, 167, 176, 180–181 | 152 | -0.00049601 | -0.067309 | 0.037598 |
| 51 | change | leg.L.calf.off_center | 124–129, 152–167, 175–180, 187–191 | 156 | 0.085543 | 0.23757 | 0.05 |
| 52 | step | leg.L.calf.off_center | 152, 167, 180 | 152 | 0.00034919 | 0.075055 | 0.05 |
| 53 | change | leg.L.cuff_overlap | 154–158, 162–165, 177 | 164 | 0.26122 | 0.34264 | 0.04 |
| 54 | step | leg.L.cuff_overlap | 166 | 166 | -2.3342e-07 | -0.05584 | 0.04 |
| 55 | change | leg.L.knee.depth | 124–129, 152 | 125 | 0.80288 | 0.91782 | 0.080288 |
| 56 | change | leg.L.knee.off_center | 124–129 | 125 | 0.10204 | 0.15713 | 0.05 |
| 57 | change | leg.L.thigh.depth | 153–165, 176–178 | 177 | 0.74062 | 0.83645 | 0.074062 |
| 58 | step | leg.L.thigh.depth | 153, 167, 176, 180 | 180 | 0.0001758 | -0.10759 | 0.074109 |
| 59 | step | leg.L.thigh.off_center | 153 | 153 | -5.2015e-05 | 0.052598 | 0.05 |
| 60 | change | leg.R.calf.min_radius | 123–130, 152–166, 176–179, 188–190 | 154 | 0.27997 | 0.13541 | 0.039196 |
| 61 | step | leg.R.calf.min_radius | 124, 130, 152–153, 166 | 153 | 0.00049963 | -0.052113 | 0.03913 |
| 62 | change | leg.R.calf.off_center | 123–129, 152–166, 176–179 | 154 | 0.078006 | 0.2173 | 0.05 |
| 63 | step | leg.R.calf.off_center | 152–153 | 152 | -0.0002696 | 0.058462 | 0.05 |
| 64 | change | leg.R.knee.depth | 124–129, 152–166, 175–179, 188–191 | 177 | 0.79508 | 0.91879 | 0.079508 |
| 65 | change | leg.R.knee.off_center | 152–153, 159–162, 165–166, 176–179 | 177 | 0.098271 | 0.15705 | 0.05 |
| 66 | step | leg.R.thigh.depth | 153, 166 | 153 | 8.7876e-05 | 0.093566 | 0.074517 |
| 67 | change | rig.Hem.L.socket | 123–130, 151–192 | 154 | 0.044307 | 0.31014 | 0.05 |
| 68 | step | rig.Hem.L.socket | 123–124, 130–131, 151–153, 166–167, 176, 180, 193 | 152 | 0.00035988 | 0.094283 | 0.05 |
| 69 | change | rig.Hem.R.socket | 123–131, 151–192 | 164 | 0.050638 | 0.36662 | 0.05 |
| 70 | step | rig.Hem.R.socket | 123–124, 130–131, 151–153, 166–167, 175–176, 180–181, 193 | 152 | 0.0017308 | 0.10894 | 0.05 |
| 71 | change | rig.Pelvis.socket | 123–130, 151–180, 187–192 | 156 | 0.017093 | 0.35709 | 0.05 |
| 72 | step | rig.Pelvis.socket | 123–124, 130–131, 151–154, 166–167, 175–177, 179–181 | 153 | 0.00050545 | 0.11326 | 0.05 |
| 73 | angular speed (deg/s) | rig.Shin.L.turn_deg | 152 | 152 | 17.461 | 455.67 | 450 |
| 74 | angular speed (deg/s) | rig.Shin.R.turn_deg | 152 | 152 | 24.676 | 458.93 | 450 |
| 75 | change | rig.Shoulder.L.socket | 136–170 | 149 | 6.0643e-08 | 0.148 | 0.05 |
| 76 | change | torso.waist.depth | 162–163 | 163 | 1.1598 | 1.3426 | 0.11598 |
| 77 | change | torso.waist.off_center | 153–164, 176–178 | 163 | 0.0052708 | 0.14307 | 0.05 |
| 78 | step | torso.waist.off_center | 153, 165 | 165 | 0.00049094 | -0.10217 | 0.05 |
| 79 | shared risk | upper.collar.intersects.tunic | 105–235 | 105 | 1 | 1 | 0.5 |
| 80 | change | upper.cuff.L.intersects.strap.front | 156–167 | 156 | 0 | 1 | 0.5 |
| 81 | new risk | upper.cuff.L.intersects.strap.front | 156–167 | 156 | 0 | 1 | 0.5 |
| 82 | step | upper.cuff.L.intersects.strap.front | 156, 168 | 156 | 0 | 1 | 0.5 |
| 83 | change | upper.eye.L.center_x | 139–143, 187–219 | 188 | 0.56477 | 0.61624 | 0.04 |
| 84 | change | upper.eye.L.center_y | 136–143, 166–209 | 189 | 0.77786 | 0.83858 | 0.04 |
| 85 | step | upper.eye.L.center_y | 163, 166 | 166 | 4.1168e-07 | 0.072138 | 0.04 |
| 86 | change | upper.eye.L.max_edge | 166–210 | 168 | 0.049254 | 0.10251 | 0.015 |
| 87 | step | upper.eye.L.max_edge | 166, 210 | 166 | 2.5202e-05 | 0.044426 | 0.015 |
| 88 | step | upper.eye.L.span_x | 163, 165 | 165 | 0.00062646 | 0.077109 | 0.057438 |
| 89 | change | upper.eye.L.span_x | 165–211 | 166 | 0.47917 | 0.58807 | 0.057501 |
| 90 | change | upper.eye.L.span_y | 132–144, 151–214 | 134 | 0.2398 | 0.53202 | 0.028777 |
| 91 | step | upper.eye.L.span_y | 132–134, 144–145, 151–152, 163, 166, 210–211, 214–215 | 163 | 9.2923e-07 | -0.43319 | 0.029254 |
| 92 | change | upper.eye.L.span_z | 133–136, 151–162 | 154 | 0.25232 | 0.20081 | 0.030279 |
| 93 | step | upper.eye.L.span_z | 133, 163 | 163 | 0.00018616 | 0.061089 | 0.030591 |
| 94 | change | upper.eye.R.center_x | 187–207 | 188 | -0.64848 | -0.60048 | 0.04 |
| 95 | change | upper.eye.R.center_y | 136–143, 166–209 | 189 | 0.77773 | 0.8386 | 0.04 |
| 96 | step | upper.eye.R.center_y | 163, 166 | 166 | 1.8261e-05 | 0.072159 | 0.04 |
| 97 | change | upper.eye.R.max_edge | 166–209 | 168 | 0.04918 | 0.10226 | 0.015 |
| 98 | step | upper.eye.R.max_edge | 166, 210 | 166 | 1.7002e-05 | 0.044165 | 0.015 |
| 99 | step | upper.eye.R.span_x | 163, 165 | 165 | 0.00052213 | 0.076297 | 0.057289 |
| 100 | change | upper.eye.R.span_x | 165–211 | 167 | 0.47838 | 0.58735 | 0.057406 |
| 101 | change | upper.eye.R.span_y | 132–144, 151–214 | 154 | 0.24595 | 0.54474 | 0.029514 |
| 102 | step | upper.eye.R.span_y | 132–134, 144–145, 151–152, 163, 166, 210–211, 214–215 | 163 | -0.00010922 | -0.43763 | 0.029396 |
| 103 | change | upper.eye.R.span_z | 133–144, 151–162, 188–204 | 143 | 0.254 | 0.19147 | 0.03048 |
| 104 | step | upper.eye.R.span_z | 133, 163 | 163 | 5.4229e-05 | 0.060773 | 0.030561 |
| 105 | change | upper.hand.L.intersects.strap.front | 157–167 | 157 | 0 | 1 | 0.5 |
| 106 | new risk | upper.hand.L.intersects.strap.front | 157–167 | 157 | 0 | 1 | 0.5 |
| 107 | step | upper.hand.L.intersects.strap.front | 157, 168 | 157 | 0 | 1 | 0.5 |
| 108 | change | upper.satchel.intersects.tunic | 123–130, 151–192 | 123 | 0 | 1 | 0.5 |
| 109 | step | upper.satchel.intersects.tunic | 123, 131, 151, 193 | 123 | 0 | 1 | 0.5 |
| 110 | change | upper.scarf.high.center_z | 128–129, 132–135, 138–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 192–195, 199–203 | 156 | 0.087757 | 0.23748 | 0.04 |
| 111 | step | upper.scarf.high.center_z | 152–154, 159–161, 167–169, 174–177, 182–184, 190 | 175 | -0.00066823 | -0.051755 | 0.04 |
| 112 | change | upper.scarf.high.intersects.hood | 169–176 | 169 | 0 | 1 | 0.5 |
| 113 | new risk | upper.scarf.high.intersects.hood | 169–176 | 169 | 0 | 1 | 0.5 |
| 114 | step | upper.scarf.high.intersects.hood | 169, 177 | 169 | 0 | 1 | 0.5 |
| 115 | change | upper.scarf.high.span_x | 155–158, 170–174, 185–188 | 172 | 0.18618 | 0.24226 | 0.022342 |
| 116 | step | upper.scarf.high.span_x | 155, 170, 175 | 170 | 0.00013392 | 0.024075 | 0.02231 |
| 117 | change | upper.scarf.high.span_z | 127–130, 133–137, 139–145, 148–152, 154–160, 162–167, 173–182, 184–190, 193–196, 200–204 | 179 | 0.56426 | 0.79606 | 0.067711 |
| 118 | step | upper.scarf.high.span_z | 131–133, 138–139, 146–147, 153–154, 161–163, 167–168, 176–178, 182–184, 191–192 | 177 | 0.0030198 | 0.14617 | 0.066838 |
| 119 | change | upper.scarf.low.center_z | 128–131, 135–137, 141–146, 150–153, 156–161, 165–168, 171–176, 180–183, 186–191 | 159 | 0.078307 | 0.18646 | 0.04 |
| 120 | change | upper.scarf.low.span_x | 152–153, 167–168, 182–183 | 182 | 0.15976 | 0.1905 | 0.02 |
| 121 | step | upper.scarf.low.span_x | 166, 181 | 181 | -3.2866e-05 | 0.024691 | 0.02 |
| 122 | change | upper.scarf.low.span_z | 136–138, 151–154, 157–160, 166–168, 172–175, 181–183, 187–189 | 152 | 0.43678 | 0.54832 | 0.052414 |
| 123 | step | upper.scarf.low.span_z | 151, 166, 181 | 151 | -4.8862e-05 | 0.060417 | 0.052423 |
| 124 | change | upper.strap.front.center_x | 153–163 | 163 | 0.13302 | 0.086072 | 0.04 |
| 125 | change | upper.strap.front.intersects.buckle | 146–147, 167–173 | 146 | 1 | 0 | 0.5 |
| 126 | step | upper.strap.front.intersects.buckle | 146, 148, 167, 174 | 146 | 0 | -1 | 0.5 |
| 127 | change | upper.strap.front.max_edge | 145–147, 154–158 | 147 | 0.033444 | 0.05593 | 0.015 |
| 128 | change | upper.strap.front.span_y | 125–128, 151–165, 176–180 | 154 | 1.3371 | 1.0414 | 0.16045 |
| 129 | change | upper.strap.front.span_z | 125–128, 151–166, 175–180, 188 | 155 | 0.80593 | 0.99037 | 0.096712 |
| 130 | change | upper.strap.rear.center_z | 163 | 163 | -0.17514 | -0.13231 | 0.04 |
