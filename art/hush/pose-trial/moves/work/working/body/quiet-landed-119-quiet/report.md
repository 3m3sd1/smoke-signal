# Whole-body comparison

Frames 120–219 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-119.blend

Candidate ..\..\route\quiet-landed-119-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 134–170 | 136 | 0.49765 | 0.3025 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 151–171 | 161 | 90.253 | 156.94 | 15 |
| 3 | change | arm.L.elbow_z | 126–181, 187–192 | 137 | 2.8095 | 2.1322 | 0.05 |
| 4 | reversal | arm.L.elbow_z | 165 | 165 | 0.12819 | -0.0051107 | 0.05 |
| 5 | change | arm.L.glove_length | 126–174 | 133 | 0.71287 | 0.79558 | 0.071287 |
| 6 | change | arm.L.knuckle_crown_radius | 127–174 | 129 | 0.18099 | 0.14676 | 0.027148 |
| 7 | change | arm.L.shoulder_offset | 134–170 | 149 | 0.149 | 6.0643e-08 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 136–149 | 136 | 0.26096 | 0.21831 | 0.041753 |
| 9 | change | arm.L.sleeve_80_fallback | 159–164 | 159 | 1 | 0 | 0.5 |
| 10 | change | arm.L.wrist_angle_deg | 127–174 | 131 | 3.2712e-05 | 24.761 | 18 |
| 11 | change | arm.L.wrist_z | 126–160, 162–164, 166–182, 185–192 | 137 | 3.1474 | 1.9266 | 0.05 |
| 12 | reversal | arm.L.wrist_z | 159–160, 165–166 | 166 | 0.19194 | -0.0057518 | 0.05 |
| 13 | change | arm.R.elbow_z | 126–166, 168–173, 175–180, 182–185, 187–192 | 164 | 1.8382 | 2.1166 | 0.05 |
| 14 | change | arm.R.wrist_z | 126–166, 168–173, 175–180, 182–185, 187–192 | 164 | 1.5921 | 1.876 | 0.05 |
| 15 | change | boot.L.sole.ground_z | 167–174, 181–186 | 171 | 0.37531 | 1.304e-06 | 0.015 |
| 16 | change | boot.L.sole.top_z | 167–174, 181–186 | 171 | 0.45375 | 0.078444 | 0.015 |
| 17 | change | boot.R.sole.ground_z | 167–174, 181–186 | 171 | 0.37531 | 2.6195e-07 | 0.015 |
| 18 | change | boot.R.sole.top_z | 167–174, 181–186 | 171 | 0.45375 | 0.078443 | 0.015 |
| 19 | change | hips.hem.drop.back | 126–133, 151–166, 175–179 | 164 | 0.42627 | 0.51604 | 0.04 |
| 20 | change | hips.hem.drop.front | 126–133, 150–181, 187–191 | 158 | 0.38571 | 0.52385 | 0.04 |
| 21 | change | hips.hem.drop.left | 126–133, 151–165, 176–179 | 151 | 0.36624 | 0.44269 | 0.04 |
| 22 | change | hips.hem.drop.left_back | 126–133, 151–166, 176–179 | 151 | 0.42392 | 0.50594 | 0.04 |
| 23 | change | hips.hem.drop.left_front | 126–134, 150–167, 175–180, 187–192 | 151 | 0.31264 | 0.49491 | 0.04 |
| 24 | change | hips.hem.drop.right | 126–133, 151–166, 175–179, 188–190 | 164 | 0.33894 | 0.4406 | 0.04 |
| 25 | change | hips.hem.drop.right_back | 126–133, 151–166, 175–179, 188–190 | 164 | 0.40237 | 0.50919 | 0.04 |
| 26 | change | hips.hem.drop.right_front | 126–134, 150–192 | 164 | 0.27593 | 0.51409 | 0.04 |
| 27 | change | hips.hem.min_radius | 127–132, 151–165, 176–178 | 155 | 0.55612 | 0.66264 | 0.077856 |
| 28 | change | hips.hem.off_center | 126–134, 150–192 | 158 | 0.21896 | 0.022944 | 0.05 |
| 29 | change | hips.lining.depth | 131–132, 151–165, 178 | 156 | 1.0853 | 1.2145 | 0.10853 |
| 30 | change | hips.lining.min_radius | 126–133, 151–166, 175–179 | 155 | 0.47554 | 0.60468 | 0.066575 |
| 31 | change | hips.lining.off_center | 127–132, 151–165, 176–178 | 151 | 0.077019 | 0.011004 | 0.05 |
| 32 | change | hips.tunic.min_radius | 151–165, 176–178 | 158 | 0.54037 | 0.63278 | 0.075652 |
| 33 | change | hips.tunic.off_center | 126–134, 150–180, 187–192 | 164 | 0.19928 | 0.022763 | 0.05 |
| 34 | change | leg.L.calf.min_radius | 126–133, 150–180, 187–191 | 164 | 0.098478 | 0.25499 | 0.02 |
| 35 | change | leg.L.calf.off_center | 126–133, 151–167, 175–180, 187–191 | 158 | 0.23627 | 0.08667 | 0.05 |
| 36 | change | leg.L.cuff_overlap | 155–158, 163–165, 176–177 | 164 | 0.32655 | 0.26122 | 0.04 |
| 37 | change | leg.L.knee.depth | 126–133 | 133 | 0.91748 | 0.80462 | 0.091748 |
| 38 | change | leg.L.knee.off_center | 126–133 | 133 | 0.15697 | 0.10285 | 0.05 |
| 39 | change | leg.L.thigh.depth | 151–165, 176–178 | 176 | 0.83675 | 0.7405 | 0.083675 |
| 40 | change | leg.R.calf.min_radius | 126–133, 151–166, 175–179, 188–190 | 151 | 0.13792 | 0.27847 | 0.02 |
| 41 | change | leg.R.calf.off_center | 126–133, 151–166, 175–179 | 151 | 0.21564 | 0.078774 | 0.05 |
| 42 | change | leg.R.knee.depth | 133, 151–166, 175–179, 188–190 | 161 | 0.9194 | 0.79512 | 0.09194 |
| 43 | change | leg.R.knee.off_center | 158–166, 175–179 | 161 | 0.15738 | 0.098288 | 0.05 |
| 44 | change | rig.Elbow.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 77.748 | 0.32492 | 15 |
| 45 | change | rig.Elbow.R.turn_deg | 151 | 151 | 16.751 | 0.17963 | 15 |
| 46 | change | rig.Hand.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 77.748 | 0.26634 | 15 |
| 47 | change | rig.Hand.R.turn_deg | 151 | 151 | 16.714 | 0.19084 | 15 |
| 48 | change | rig.Head.turn_deg | 134–135, 151, 176 | 151 | 29.348 | 0.31153 | 15 |
| 49 | change | rig.Hem.L.socket | 126–134, 150–192 | 151 | 0.30176 | 0.042752 | 0.05 |
| 50 | change | rig.Hem.R.socket | 126–134, 150–192 | 164 | 0.34946 | 0.050638 | 0.05 |
| 51 | change | rig.Neck.turn_deg | 151 | 151 | 16.8 | 0.25848 | 15 |
| 52 | change | rig.Pelvis.socket | 126–134, 150–180, 187–192 | 163 | 0.34497 | 0.029969 | 0.05 |
| 53 | change | rig.Scarf.high.turn_deg | 151 | 151 | 16.818 | 0.25707 | 15 |
| 54 | change | rig.Scarf.low.turn_deg | 151 | 151 | 16.818 | 0.25708 | 15 |
| 55 | change | rig.Shin.L.turn_deg | 126, 134, 151 | 126 | 30.647 | 0.21072 | 15 |
| 56 | change | rig.Shin.R.turn_deg | 126, 134, 150–151 | 151 | 26.672 | 0.83058 | 15 |
| 57 | change | rig.Shoulder.L.socket | 134–170 | 149 | 0.149 | 6.0643e-08 | 0.05 |
| 58 | change | rig.Shoulder.L.turn_deg | 134–135, 150–151, 175 | 151 | 74.986 | 0.37142 | 15 |
| 59 | change | rig.Shoulder.R.turn_deg | 151 | 151 | 16.751 | 0.18211 | 15 |
| 60 | change | rig.Thigh.L.turn_deg | 126, 151 | 126 | 23.8 | 0.18309 | 15 |
| 61 | change | rig.Thigh.R.turn_deg | 126, 151 | 151 | 21.193 | 0.42384 | 15 |
| 62 | change | rig.Torso.turn_deg | 151 | 151 | 16.818 | 0.25708 | 15 |
| 63 | change | torso.waist.depth | 163 | 163 | 1.3239 | 1.1598 | 0.13239 |
| 64 | change | torso.waist.off_center | 135–138, 151–164, 176–178 | 163 | 0.13507 | 0.0052708 | 0.05 |
| 65 | change | upper.collar.intersects.tunic | 134–150 | 134 | 1 | 0 | 0.5 |
| 66 | change | upper.cuff.L.intersects.strap.front | 151–167 | 151 | 1 | 0 | 0.5 |
| 67 | change | upper.eye.L.center_x | 140–144, 187–219 | 188 | 0.61705 | 0.56478 | 0.04 |
| 68 | change | upper.eye.L.center_y | 187–209 | 189 | 0.82855 | 0.77787 | 0.04 |
| 69 | change | upper.eye.L.max_edge | 166–209 | 166 | 0.079579 | 0.046204 | 0.019895 |
| 70 | change | upper.eye.L.span_x | 166–209 | 166 | 0.59224 | 0.44245 | 0.071069 |
| 71 | change | upper.eye.L.span_y | 126–128, 131–134, 163–214 | 163 | 0.093047 | 0.50707 | 0.02 |
| 72 | step | upper.eye.L.span_y | 128–129, 131–134 | 128 | -0.00035407 | -0.19986 | 0.02 |
| 73 | change | upper.eye.L.span_z | 166–210 | 189 | 0.28932 | 0.21603 | 0.034718 |
| 74 | change | upper.eye.R.center_x | 187–205, 215–219 | 188 | -0.60129 | -0.64844 | 0.04 |
| 75 | change | upper.eye.R.center_y | 187–209 | 189 | 0.8285 | 0.77761 | 0.04 |
| 76 | change | upper.eye.R.max_edge | 166–209 | 166 | 0.079655 | 0.046155 | 0.019914 |
| 77 | change | upper.eye.R.span_x | 166–209 | 166 | 0.59203 | 0.4413 | 0.071043 |
| 78 | change | upper.eye.R.span_y | 126–128, 131–134, 163–214 | 134 | 0.093687 | 0.51217 | 0.02 |
| 79 | step | upper.eye.R.span_y | 128–129, 131–134 | 128 | 2.764e-05 | -0.20138 | 0.02 |
| 80 | change | upper.eye.R.span_z | 166–186 | 182 | 0.28952 | 0.2386 | 0.034743 |
| 81 | change | upper.satchel.intersects.tunic | 126–134, 150–192 | 126 | 1 | 0 | 0.5 |
| 82 | change | upper.scarf.high.center_z | 133–135, 138–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 192–195, 199–203 | 156 | 0.23748 | 0.087757 | 0.04 |
| 83 | change | upper.scarf.high.intersects.hood | 169–175 | 169 | 1 | 0 | 0.5 |
| 84 | change | upper.scarf.high.span_x | 141, 155–158, 170–174, 185–188 | 172 | 0.24226 | 0.18618 | 0.029071 |
| 85 | change | upper.scarf.high.span_z | 133–137, 139–145, 148–152, 154–161, 163–167, 169, 173–176, 178–182, 184–190, 193–196, 199–204 | 179 | 0.79606 | 0.56426 | 0.095527 |
| 86 | change | upper.scarf.low.center_z | 135–137, 141–146, 150–153, 156–161, 165–168, 171–176, 180–183, 186–191 | 159 | 0.18646 | 0.078307 | 0.04 |
| 87 | change | upper.scarf.low.span_x | 152–153, 167–168, 182–183 | 182 | 0.1905 | 0.15976 | 0.022859 |
| 88 | change | upper.scarf.low.span_z | 136–138, 151–154, 157–160, 166–168, 172–175, 181–183, 188 | 152 | 0.55477 | 0.43678 | 0.066573 |
| 89 | change | upper.sheath.intersects.tunic | 135–139, 143–149 | 135 | 1 | 0 | 0.5 |
| 90 | change | upper.strap.front.center_x | 151–164 | 163 | 0.074815 | 0.13302 | 0.04 |
| 91 | change | upper.strap.front.intersects.buckle | 167–174 | 167 | 0 | 1 | 0.5 |
| 92 | change | upper.strap.front.max_edge | 134–149, 151–164, 167–174, 176–178 | 137 | 0.07001 | 0.033319 | 0.017503 |
| 93 | change | upper.strap.front.span_y | 126–133, 151–165, 176–180 | 152 | 1.0386 | 1.3379 | 0.12463 |
| 94 | change | upper.strap.front.span_z | 127–132, 151–166, 175–179 | 155 | 0.9876 | 0.80593 | 0.11851 |
| 95 | change | upper.strap.rear.max_edge | 136 | 136 | 0.049817 | 0.032499 | 0.015 |
