# Whole-body comparison

Frames 140–194 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-139.blend

Candidate ..\..\reach-working-quiet-139.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 174–194 | 182 | 0.47799 | 0.30235 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 151–152 | 151 | 0.017898 | 0.070469 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 151 | 151 | 0.010722 | 0.043412 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 149–153, 179–194 | 150 | 155.92 | 129.12 | 15 |
| 5 | change | arm.L.elbow_z | 148–150, 152, 154–155, 173–194 | 182 | 2.3464 | 2.0647 | 0.05 |
| 6 | step | arm.L.elbow_z | 149, 154 | 154 | -0.002723 | -0.067396 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 151–153 | 151 | -0.055983 | 0.063169 | 0.05 |
| 8 | reversal | arm.L.glove_length | 151 | 151 | -0.025161 | 0.073906 | 0.07818 |
| 9 | change | arm.L.shoulder_offset | 175–194 | 185 | 0.14448 | 1.1944e-07 | 0.055 |
| 10 | step | arm.L.sleeve_80_area | 152 | 152 | 0.00073755 | -0.049283 | 0.03352 |
| 11 | change | arm.L.sleeve_80_fallback | 152 | 152 | 0 | 1 | 0.5 |
| 12 | step | arm.L.sleeve_80_fallback | 152 | 152 | 0 | 1 | 0.5 |
| 13 | reversal | arm.L.wrist_angle_deg | 151 | 151 | -7.4596 | 18.445 | 18 |
| 14 | change | arm.L.wrist_angle_deg | 152 | 152 | 5.6295 | 31.1 | 18 |
| 15 | change | arm.L.wrist_z | 147–152, 154–155, 172–194 | 182 | 2.645 | 1.8496 | 0.05 |
| 16 | step | arm.L.wrist_z | 148, 154 | 148 | -0.010979 | -0.054858 | 0.05 |
| 17 | reversal | arm.L.wrist_z | 176–180 | 176 | 0.088889 | -0.0091883 | 0.05 |
| 18 | change | arm.R.elbow_angle_deg | 144–146 | 145 | 137.29 | 163.67 | 15 |
| 19 | reversal | arm.R.elbow_angle_deg | 175 | 175 | 7.9148 | -7.1288 | 15 |
| 20 | angular speed (deg/s) | arm.R.elbow_angle_deg | 177 | 177 | 357.18 | 527.94 | 450 |
| 21 | change | arm.R.elbow_z | 147–150, 175–178 | 176 | 1.8427 | 1.7222 | 0.05 |
| 22 | step | arm.R.elbow_z | 168, 178–179 | 179 | 0.045103 | 0.085147 | 0.070103 |
| 23 | reversal | arm.R.elbow_z | 175 | 175 | 0.083469 | -0.0057343 | 0.05 |
| 24 | change | arm.R.sleeve_80_fallback | 173, 176 | 173 | 1 | 0 | 0.5 |
| 25 | step | arm.R.sleeve_80_fallback | 174, 177 | 174 | 0 | 1 | 0.5 |
| 26 | change | arm.R.wrist_z | 143–150, 180–181 | 148 | 2.6514 | 2.4267 | 0.05 |
| 27 | reversal | arm.R.wrist_z | 143, 150, 169, 175 | 143 | 0.08217 | -0.039951 | 0.05 |
| 28 | step | arm.R.wrist_z | 178 | 178 | 0.036343 | 0.066944 | 0.061343 |
| 29 | change | boot.L.sole.ground_z | 175–177 | 176 | 0.031941 | 0.079834 | 0.015 |
| 30 | step | boot.L.sole.ground_z | 177–178 | 178 | 5.9604e-07 | -0.032111 | 0.015 |
| 31 | change | boot.L.sole.top_z | 175–177 | 176 | 0.11038 | 0.15828 | 0.015 |
| 32 | step | boot.L.sole.top_z | 177–178 | 178 | 5.5396e-07 | -0.032111 | 0.015 |
| 33 | change | boot.L.sole.world_x | 175–177 | 176 | 0.77764 | 0.74031 | 0.015 |
| 34 | step | boot.L.sole.world_x | 177–178 | 177 | 0.017383 | 0.037173 | 0.024883 |
| 35 | unverified | hips.hem.depth | 161–164 | 161 | unknown | unknown | unknown |
| 36 | change | hips.hem.drop.right_back | 151 | 151 | 0.47701 | 0.43456 | 0.04 |
| 37 | change | hips.hem.drop.right_front | 148–153 | 150 | 0.46495 | 0.37706 | 0.04 |
| 38 | unverified | hips.hem.min_radius | 161–164 | 161 | unknown | unknown | unknown |
| 39 | change | hips.hem.off_center | 148–150 | 149 | 0.043309 | 0.10036 | 0.05 |
| 40 | unverified | hips.hem.off_center | 161–164 | 161 | unknown | unknown | unknown |
| 41 | unverified | hips.hem.width | 161–164 | 161 | unknown | unknown | unknown |
| 42 | change | leg.L.calf.min_radius | 150–152 | 151 | 0.23272 | 0.18801 | 0.03258 |
| 43 | change | leg.R.calf.min_radius | 176–178 | 177 | 0.1788 | 0.11011 | 0.025032 |
| 44 | step | leg.R.calf.min_radius | 179 | 179 | 0.023506 | 0.06988 | 0.042573 |
| 45 | change | leg.R.calf.off_center | 177–178 | 178 | 0.10095 | 0.16974 | 0.05 |
| 46 | step | leg.R.calf.off_center | 179 | 179 | -0.019882 | -0.06882 | 0.05 |
| 47 | change | leg.R.calf.width | 174 | 174 | 0.63061 | 0.4333 | 0.063061 |
| 48 | step | leg.R.calf.width | 175 | 175 | -0.0019761 | 0.1974 | 0.063061 |
| 49 | change | leg.R.cuff_overlap | 176–177 | 176 | 0.3117 | 0.3764 | 0.04 |
| 50 | step | leg.R.cuff_overlap | 178 | 178 | 1.495e-07 | -0.051991 | 0.04 |
| 51 | reversal | leg.R.thigh.depth | 178 | 178 | 0.037206 | -0.052833 | 0.073966 |
| 52 | change | rig.Elbow.L.turn_deg | 151, 153, 172–173 | 172 | 28.131 | 0.21061 | 15 |
| 53 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 151–153 | 151 | 300.58 | 869.58 | 450 |
| 54 | step | rig.Elbow.L.turn_deg | 151 | 151 | 3.5901 | 21.149 | 15 |
| 55 | reversal | rig.Elbow.L.turn_deg | 153 | 153 | 24.593 | -2.2383 | 15 |
| 56 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 170, 176 | 170 | 164.82 | 507.87 | 450 |
| 57 | reversal | rig.Elbow.R.turn_deg | 170 | 170 | -11.146 | 7.8371 | 15 |
| 58 | angular speed (deg/s) | rig.Hand.L.turn_deg | 152 | 152 | 50.365 | 473.21 | 450 |
| 59 | reversal | rig.Hand.L.turn_deg | 154 | 154 | 14.52 | -6.1207 | 15 |
| 60 | change | rig.Hand.L.turn_deg | 172–173, 175 | 172 | 31.289 | 0.14805 | 15 |
| 61 | angular speed (deg/s) | rig.Hand.R.turn_deg | 170, 177 | 177 | 343.51 | 488.06 | 450 |
| 62 | reversal | rig.Hand.R.turn_deg | 170 | 170 | -9.9318 | 7.3382 | 15 |
| 63 | change | rig.Hem.R.socket | 148–153 | 150 | 0.10008 | 0.23031 | 0.05 |
| 64 | step | rig.Hem.R.socket | 149 | 149 | 0.019062 | 0.052651 | 0.05 |
| 65 | change | rig.Pelvis.socket | 175–179 | 177 | 0.24226 | 0.37907 | 0.05 |
| 66 | step | rig.Pelvis.socket | 179–180 | 179 | -0.06675 | -0.11452 | 0.09175 |
| 67 | change | rig.Satchel.socket | 150–154, 175–177 | 176 | 0.35074 | 0.48833 | 0.05 |
| 68 | step | rig.Satchel.socket | 178 | 178 | -0.028355 | -0.1226 | 0.053355 |
| 69 | reversal | rig.Satchel.socket | 179 | 179 | 0.03878 | -0.0302 | 0.05 |
| 70 | angular speed (deg/s) | rig.Shin.L.turn_deg | 163 | 163 | 626.51 | 626.51 | 450 |
| 71 | angular speed (deg/s) | rig.Shin.R.turn_deg | 162–163, 177–180 | 178 | 554.04 | 568.69 | 450 |
| 72 | change | rig.Shoulder.L.socket | 175–194 | 185 | 0.14448 | 1.1944e-07 | 0.05 |
| 73 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 151–153, 162–164 | 163 | 709.56 | 658.56 | 450 |
| 74 | shared risk | upper.collar.intersects.tunic | 140–163 | 140 | 1 | 1 | 0.5 |
| 75 | change | upper.collar.intersects.tunic | 164, 175–194 | 164 | 0 | 1 | 0.5 |
| 76 | new risk | upper.collar.intersects.tunic | 164 | 164 | 0 | 1 | 0.5 |
| 77 | step | upper.collar.intersects.tunic | 165 | 165 | 0 | -1 | 0.5 |
| 78 | shared risk | upper.cuff.R.intersects.hood | 160–162 | 160 | 1 | 1 | 0.5 |
| 79 | change | upper.eye.L.center_x | 160, 173, 188–194 | 160 | 0.56265 | 0.50433 | 0.04 |
| 80 | step | upper.eye.L.center_x | 160 | 160 | -0.036841 | -0.057918 | 0.056841 |
| 81 | change | upper.eye.L.center_y | 142–148, 174–183 | 146 | 0.82498 | 0.75043 | 0.04 |
| 82 | change | upper.eye.L.span_y | 147–151, 169–173 | 171 | 0.093702 | 0.50707 | 0.02 |
| 83 | reversal | upper.eye.L.span_y | 149 | 149 | -0.14553 | 0.0036335 | 0.028669 |
| 84 | change | upper.eye.R.center_x | 142–150, 173, 176–178 | 148 | -0.61332 | -0.51277 | 0.04 |
| 85 | reversal | upper.eye.R.center_x | 151–152 | 151 | 0.030478 | -0.016441 | 0.04 |
| 86 | step | upper.eye.R.center_x | 175 | 175 | -0.0013457 | 0.042177 | 0.04 |
| 87 | change | upper.eye.R.center_y | 142–148, 174–183 | 146 | 0.82498 | 0.74946 | 0.04 |
| 88 | change | upper.eye.R.span_y | 147–151, 169–173 | 149 | 0.093377 | 0.51322 | 0.02 |
| 89 | change | upper.grip.intersects.hood | 173–177 | 173 | 1 | 0 | 0.5 |
| 90 | change | upper.guard.intersects.hood | 173–177 | 173 | 1 | 0 | 0.5 |
| 91 | change | upper.satchel.intersects.tunic | 176, 178–179 | 176 | 0 | 1 | 0.5 |
| 92 | step | upper.satchel.intersects.tunic | 177, 180 | 177 | 0 | -1 | 0.5 |
| 93 | reversal | upper.satchel.intersects.tunic | 179 | 179 | -1 | 1 | 0.5 |
| 94 | change | upper.scarf.high.intersects.hood | 144–149, 179–191 | 144 | 1 | 0 | 0.5 |
| 95 | change | upper.strap.front.center_x | 153–154, 164, 174–176 | 175 | 0.071872 | -0.0024042 | 0.04 |
| 96 | step | upper.strap.front.center_x | 165 | 165 | -0.12095 | -0.14318 | 0.14095 |
| 97 | reversal | upper.strap.front.center_x | 174, 177 | 177 | -0.0074673 | 0.065493 | 0.04 |
| 98 | change | upper.strap.front.center_y | 154, 164 | 164 | 0.6122 | 0.65583 | 0.04 |
| 99 | change | upper.strap.front.intersects.strap.rear | 148, 159, 161 | 148 | 1 | 0 | 0.5 |
| 100 | step | upper.strap.front.intersects.strap.rear | 148, 161 | 148 | 0 | -1 | 0.5 |
| 101 | change | upper.strap.front.max_edge | 151–152, 154–155, 162–164 | 155 | 0.122 | 0.066644 | 0.0305 |
| 102 | reversal | upper.strap.front.max_edge | 154 | 154 | 0.016795 | -0.063811 | 0.03232 |
| 103 | step | upper.strap.front.max_edge | 164 | 164 | -0.015205 | -0.024862 | 0.022705 |
| 104 | change | upper.strap.rear.center_x | 176–177, 180–181 | 176 | -0.30971 | -0.44473 | 0.04 |
| 105 | step | upper.strap.rear.center_x | 177–178 | 178 | 0.0058079 | 0.098792 | 0.04 |
| 106 | reversal | upper.strap.rear.center_y | 176 | 176 | 0.035777 | -0.0057844 | 0.04 |
| 107 | change | upper.strap.rear.center_z | 176–177 | 176 | -0.1043 | 0.0021674 | 0.04 |
| 108 | reversal | upper.strap.rear.center_z | 176, 178 | 176 | -0.088862 | 0.052426 | 0.04 |
| 109 | step | upper.strap.rear.center_z | 177 | 177 | -0.077764 | -0.10826 | 0.097764 |
| 110 | change | upper.strap.rear.max_edge | 175–176, 180–181 | 175 | 0.082538 | 0.12124 | 0.020634 |
| 111 | step | upper.strap.rear.max_edge | 176–177, 184 | 176 | -0.017474 | -0.034934 | 0.025607 |
| 112 | change | upper.tip.intersects.hood | 173–176 | 173 | 1 | 0 | 0.5 |
