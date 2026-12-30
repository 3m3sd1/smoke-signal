# Whole-body comparison

Frames 140–194 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-139.blend

Candidate ..\..\reach-working-attention-139.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 174–194 | 182 | 0.30235 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 151–152 | 151 | 0.070469 | 0.017898 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 153 | 153 | 0.00019039 | 0.062978 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 149–153, 179–194 | 150 | 129.12 | 155.92 | 15 |
| 5 | change | arm.L.elbow_z | 148–150, 152, 154–155, 173–194 | 182 | 2.0647 | 2.3464 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 151–153 | 151 | 0.063169 | -0.055983 | 0.05 |
| 7 | step | arm.L.elbow_z | 156 | 156 | -0.023399 | -0.059755 | 0.05 |
| 8 | reversal | arm.L.glove_length | 151 | 151 | 0.073906 | -0.025161 | 0.08284 |
| 9 | change | arm.L.shoulder_offset | 175–194 | 185 | 1.1944e-07 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 184–194 | 194 | 0.21853 | 0.25432 | 0.034965 |
| 11 | change | arm.L.sleeve_80_area | 152 | 152 | 0.17612 | 0.2095 | 0.028179 |
| 12 | step | arm.L.sleeve_80_area | 153 | 153 | -4.2425e-05 | -0.033293 | 0.028179 |
| 13 | change | arm.L.sleeve_80_fallback | 152 | 152 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 153 | 153 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 151 | 151 | 18.445 | -7.4596 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 152 | 152 | 31.1 | 5.6295 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 153 | 153 | 1.2708 | 28.711 | 18 |
| 18 | change | arm.L.wrist_z | 147–152, 154–155, 172–194 | 182 | 1.8496 | 2.645 | 0.05 |
| 19 | step | arm.L.wrist_z | 152–153, 156, 172–175 | 173 | -0.00028217 | 0.11041 | 0.05 |
| 20 | reversal | arm.L.wrist_z | 176–180 | 176 | -0.0091883 | 0.088889 | 0.05 |
| 21 | change | arm.R.elbow_angle_deg | 144–146 | 145 | 163.67 | 137.29 | 15 |
| 22 | reversal | arm.R.elbow_angle_deg | 175 | 175 | -7.1288 | 7.9148 | 15 |
| 23 | angular speed (deg/s) | arm.R.elbow_angle_deg | 176 | 176 | 275.8 | 505.03 | 450 |
| 24 | step | arm.R.elbow_angle_deg | 176 | 176 | 9.1932 | 16.834 | 16.693 |
| 25 | change | arm.R.elbow_z | 147–150, 175–178 | 176 | 1.7222 | 1.8427 | 0.05 |
| 26 | reversal | arm.R.elbow_z | 175 | 175 | -0.0057343 | 0.083469 | 0.05 |
| 27 | step | arm.R.elbow_z | 176 | 176 | 0.084765 | 0.12912 | 0.10977 |
| 28 | change | arm.R.sleeve_80_fallback | 173, 176 | 173 | 0 | 1 | 0.5 |
| 29 | step | arm.R.sleeve_80_fallback | 173, 176 | 173 | 0 | 1 | 0.5 |
| 30 | change | arm.R.wrist_z | 143–150, 180–181 | 148 | 2.4267 | 2.6514 | 0.05 |
| 31 | reversal | arm.R.wrist_z | 143, 150, 169, 175 | 143 | -0.039951 | 0.08217 | 0.05 |
| 32 | step | arm.R.wrist_z | 151, 167, 176 | 167 | -0.061027 | -0.099922 | 0.086027 |
| 33 | change | boot.L.sole.ground_z | 175–177 | 176 | 0.079834 | 0.031941 | 0.015 |
| 34 | step | boot.L.sole.ground_z | 175–176 | 175 | -0.008282 | -0.031084 | 0.015782 |
| 35 | change | boot.L.sole.top_z | 175–177 | 176 | 0.15828 | 0.11038 | 0.015 |
| 36 | step | boot.L.sole.top_z | 175–176 | 175 | -0.008282 | -0.031084 | 0.015782 |
| 37 | change | boot.L.sole.world_x | 175–177 | 176 | 0.74031 | 0.77764 | 0.015 |
| 38 | step | boot.L.sole.world_x | 175 | 175 | 0.0094519 | 0.031646 | 0.016952 |
| 39 | unverified | hips.hem.depth | 161–164 | 161 | unknown | unknown | unknown |
| 40 | change | hips.hem.drop.right_back | 151 | 151 | 0.43456 | 0.47701 | 0.04 |
| 41 | change | hips.hem.drop.right_front | 148–153 | 150 | 0.37706 | 0.46495 | 0.04 |
| 42 | step | hips.hem.drop.right_front | 153 | 153 | -0.02709 | -0.047408 | 0.04709 |
| 43 | unverified | hips.hem.min_radius | 161–164 | 161 | unknown | unknown | unknown |
| 44 | change | hips.hem.off_center | 148–150 | 149 | 0.10036 | 0.043309 | 0.05 |
| 45 | unverified | hips.hem.off_center | 161–164 | 161 | unknown | unknown | unknown |
| 46 | unverified | hips.hem.width | 161–164 | 161 | unknown | unknown | unknown |
| 47 | change | hips.lining.min_radius | 150 | 150 | 0.50233 | 0.57342 | 0.070326 |
| 48 | change | leg.L.calf.min_radius | 149–152 | 151 | 0.18801 | 0.23272 | 0.026321 |
| 49 | change | leg.R.calf.min_radius | 176–178 | 177 | 0.11011 | 0.1788 | 0.02 |
| 50 | step | leg.R.calf.min_radius | 176–177 | 177 | 0.034591 | 0.068934 | 0.044591 |
| 51 | change | leg.R.calf.off_center | 177–178 | 178 | 0.16974 | 0.10095 | 0.05 |
| 52 | step | leg.R.calf.off_center | 177 | 177 | -0.022334 | -0.052735 | 0.05 |
| 53 | change | leg.R.calf.width | 174 | 174 | 0.4333 | 0.63061 | 0.04333 |
| 54 | step | leg.R.calf.width | 174 | 174 | 0.00026166 | 0.19757 | 0.04333 |
| 55 | change | leg.R.cuff_overlap | 176–177 | 176 | 0.3764 | 0.3117 | 0.04 |
| 56 | step | leg.R.cuff_overlap | 176 | 176 | -0.020949 | -0.065253 | 0.040949 |
| 57 | reversal | leg.R.thigh.depth | 178 | 178 | -0.052833 | 0.037206 | 0.075528 |
| 58 | change | rig.Elbow.L.turn_deg | 151, 153, 172–173 | 172 | 0.21061 | 28.131 | 15 |
| 59 | new risk | rig.Elbow.L.turn_deg | 153 | 153 | 20.055 | 36.313 | 35 |
| 60 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 153–154, 163, 172–173, 175–177 | 153 | 601.66 | 1089.4 | 450 |
| 61 | reversal | rig.Elbow.L.turn_deg | 153 | 153 | -2.2383 | 24.593 | 15 |
| 62 | step | rig.Elbow.L.turn_deg | 172 | 172 | -0.21362 | 19.564 | 15 |
| 63 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 169, 175 | 169 | 272.76 | 499.21 | 450 |
| 64 | reversal | rig.Elbow.R.turn_deg | 170 | 170 | 7.8371 | -11.146 | 15 |
| 65 | angular speed (deg/s) | rig.Hand.L.turn_deg | 154, 172–173, 175–179 | 172 | 4.4415 | 938.66 | 450 |
| 66 | reversal | rig.Hand.L.turn_deg | 154 | 154 | -6.1207 | 14.52 | 15 |
| 67 | change | rig.Hand.L.turn_deg | 172–173, 175 | 172 | 0.14805 | 31.289 | 15 |
| 68 | step | rig.Hand.L.turn_deg | 172 | 172 | -0.16766 | 22.375 | 15 |
| 69 | angular speed (deg/s) | rig.Hand.R.turn_deg | 169, 176 | 176 | 397.15 | 500.43 | 450 |
| 70 | reversal | rig.Hand.R.turn_deg | 170 | 170 | 7.3382 | -9.9318 | 15 |
| 71 | change | rig.Hem.R.socket | 148–153 | 150 | 0.23031 | 0.10008 | 0.05 |
| 72 | step | rig.Hem.R.socket | 153 | 153 | 0.030686 | 0.056638 | 0.055686 |
| 73 | change | rig.Pelvis.socket | 175–179 | 177 | 0.37907 | 0.24226 | 0.05 |
| 74 | step | rig.Pelvis.socket | 175–176 | 175 | -0.022546 | -0.083051 | 0.05 |
| 75 | change | rig.Satchel.socket | 150–154, 175–177 | 176 | 0.48833 | 0.35074 | 0.05 |
| 76 | step | rig.Satchel.socket | 154, 175–176 | 175 | -0.021067 | -0.08727 | 0.05 |
| 77 | reversal | rig.Satchel.socket | 179 | 179 | -0.0302 | 0.03878 | 0.05 |
| 78 | angular speed (deg/s) | rig.Shin.L.turn_deg | 163 | 163 | 626.51 | 626.51 | 450 |
| 79 | angular speed (deg/s) | rig.Shin.R.turn_deg | 162–163, 176–179 | 177 | 516 | 569.92 | 450 |
| 80 | change | rig.Shoulder.L.socket | 175–194 | 185 | 1.1944e-07 | 0.14448 | 0.05 |
| 81 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 153–154, 161–163 | 153 | 564.99 | 723.75 | 450 |
| 82 | shared risk | upper.collar.intersects.tunic | 140–163 | 140 | 1 | 1 | 0.5 |
| 83 | change | upper.collar.intersects.tunic | 164, 175–194 | 164 | 1 | 0 | 0.5 |
| 84 | step | upper.collar.intersects.tunic | 164, 175 | 164 | 0 | -1 | 0.5 |
| 85 | new risk | upper.collar.intersects.tunic | 175–194 | 175 | 0 | 1 | 0.5 |
| 86 | shared risk | upper.cuff.R.intersects.hood | 160–162 | 160 | 1 | 1 | 0.5 |
| 87 | change | upper.eye.L.center_x | 160, 173, 188–194 | 160 | 0.50433 | 0.56265 | 0.04 |
| 88 | step | upper.eye.L.center_x | 161 | 161 | -0.012987 | -0.048483 | 0.04 |
| 89 | change | upper.eye.L.center_y | 142–148, 174–183 | 146 | 0.75043 | 0.82498 | 0.04 |
| 90 | change | upper.eye.L.span_y | 143–151, 169–173 | 171 | 0.50707 | 0.093702 | 0.060848 |
| 91 | step | upper.eye.L.span_y | 147–152, 169–174 | 173 | -4.6877e-07 | 0.1608 | 0.060848 |
| 92 | change | upper.eye.R.center_x | 142–150, 173, 176–178 | 148 | -0.51277 | -0.61332 | 0.04 |
| 93 | step | upper.eye.R.center_x | 142 | 142 | 0.00092024 | -0.040537 | 0.04 |
| 94 | reversal | upper.eye.R.center_x | 151–152 | 151 | -0.016441 | 0.030478 | 0.04 |
| 95 | change | upper.eye.R.center_y | 142–148, 174–183 | 146 | 0.74946 | 0.82498 | 0.04 |
| 96 | change | upper.eye.R.span_y | 147–151, 169–173 | 149 | 0.51322 | 0.093377 | 0.061586 |
| 97 | step | upper.eye.R.span_y | 147–152, 169–174 | 173 | -4.683e-07 | 0.16098 | 0.060848 |
| 98 | change | upper.grip.intersects.hood | 173–177 | 173 | 0 | 1 | 0.5 |
| 99 | new risk | upper.grip.intersects.hood | 173–177 | 173 | 0 | 1 | 0.5 |
| 100 | step | upper.grip.intersects.hood | 173, 178 | 173 | 0 | 1 | 0.5 |
| 101 | change | upper.guard.intersects.hood | 173–177 | 173 | 0 | 1 | 0.5 |
| 102 | new risk | upper.guard.intersects.hood | 173–177 | 173 | 0 | 1 | 0.5 |
| 103 | step | upper.guard.intersects.hood | 173, 178 | 173 | 0 | 1 | 0.5 |
| 104 | change | upper.neck.max_edge | 148 | 148 | 0.22616 | 0.28713 | 0.056541 |
| 105 | change | upper.satchel.intersects.tunic | 176, 178–179 | 176 | 1 | 0 | 0.5 |
| 106 | step | upper.satchel.intersects.tunic | 176, 178 | 176 | 0 | -1 | 0.5 |
| 107 | reversal | upper.satchel.intersects.tunic | 179 | 179 | 1 | -1 | 0.5 |
| 108 | change | upper.scarf.high.intersects.hood | 144–149, 179–191 | 144 | 0 | 1 | 0.5 |
| 109 | new risk | upper.scarf.high.intersects.hood | 144–149, 179–191 | 144 | 0 | 1 | 0.5 |
| 110 | step | upper.scarf.high.intersects.hood | 144, 150, 179, 192 | 144 | 0 | 1 | 0.5 |
| 111 | change | upper.strap.front.center_x | 153–154, 164, 174–176 | 175 | -0.0024042 | 0.071872 | 0.04 |
| 112 | step | upper.strap.front.center_x | 155, 159, 164 | 155 | -0.008139 | -0.064453 | 0.04 |
| 113 | reversal | upper.strap.front.center_x | 174, 177 | 177 | 0.065493 | -0.0074673 | 0.04 |
| 114 | change | upper.strap.front.center_y | 154, 164 | 164 | 0.65583 | 0.6122 | 0.04 |
| 115 | step | upper.strap.front.center_y | 155, 159 | 155 | -0.0092131 | -0.055708 | 0.04 |
| 116 | change | upper.strap.front.intersects.strap.rear | 148, 159, 161 | 148 | 0 | 1 | 0.5 |
| 117 | step | upper.strap.front.intersects.strap.rear | 149, 159–160, 162 | 149 | 0 | -1 | 0.5 |
| 118 | change | upper.strap.front.max_edge | 152, 154–155, 162–163 | 155 | 0.066644 | 0.122 | 0.016661 |
| 119 | reversal | upper.strap.front.max_edge | 154 | 154 | -0.063811 | 0.016795 | 0.034271 |
| 120 | step | upper.strap.front.max_edge | 156 | 156 | -0.0051341 | -0.058264 | 0.016661 |
| 121 | change | upper.strap.front.span_y | 177 | 177 | 0.9887 | 1.1175 | 0.11864 |
| 122 | change | upper.strap.rear.center_x | 176–177, 180–181 | 176 | -0.44473 | -0.30971 | 0.04 |
| 123 | step | upper.strap.rear.center_x | 176 | 176 | 0.015334 | 0.15373 | 0.04 |
| 124 | reversal | upper.strap.rear.center_y | 176 | 176 | -0.0057844 | 0.035777 | 0.04 |
| 125 | change | upper.strap.rear.center_z | 176–177 | 176 | 0.0021674 | -0.1043 | 0.04 |
| 126 | reversal | upper.strap.rear.center_z | 176, 178 | 176 | 0.052426 | -0.088862 | 0.04 |
| 127 | change | upper.strap.rear.max_edge | 175, 180–181 | 175 | 0.12124 | 0.082538 | 0.030309 |
| 128 | step | upper.strap.rear.max_edge | 175, 180 | 175 | -0.00066244 | -0.036945 | 0.030475 |
| 129 | change | upper.tip.intersects.hood | 173–176 | 173 | 0 | 1 | 0.5 |
| 130 | new risk | upper.tip.intersects.hood | 173–176 | 173 | 0 | 1 | 0.5 |
| 131 | step | upper.tip.intersects.hood | 173, 177 | 173 | 0 | 1 | 0.5 |
