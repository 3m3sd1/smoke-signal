# Whole-body comparison

Frames 105–235 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\quiet-context.blend

Candidate ..\landed-1.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 138–166 | 145 | 0.30276 | 0.47596 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 142–179 | 157 | 156.67 | 81.356 | 15 |
| 3 | change | arm.L.elbow_z | 129–135, 138–152, 154–166, 168–172, 175–180 | 148 | 2.1068 | 2.6149 | 0.05 |
| 4 | step | arm.L.elbow_z | 137–143, 151–156, 166–168 | 154 | -0.0040817 | -0.1838 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 164–165 | 165 | -0.0051107 | 0.11644 | 0.05 |
| 6 | change | arm.L.glove_length | 139–144, 147–167, 172–174 | 141 | 0.79509 | 0.70511 | 0.079509 |
| 7 | change | arm.L.knuckle_crown_radius | 134–176 | 146 | 0.14676 | 0.18099 | 0.022014 |
| 8 | change | arm.L.shoulder_offset | 138–166 | 144 | 5.9866e-08 | 0.149 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 141–150 | 149 | 0.21837 | 0.25926 | 0.034939 |
| 10 | step | arm.L.sleeve_80_area | 175 | 175 | 8.3263e-07 | 0.034901 | 0.030932 |
| 11 | change | arm.L.sleeve_80_fallback | 154–174 | 154 | 0 | 1 | 0.5 |
| 12 | step | arm.L.sleeve_80_fallback | 154, 175 | 154 | 0 | 1 | 0.5 |
| 13 | change | arm.L.wrist_angle_deg | 141–174 | 152 | 24.432 | 8.7068e-06 | 18 |
| 14 | change | arm.L.wrist_z | 129–135, 137–163, 165–175, 178–180 | 147 | 1.8993 | 2.9345 | 0.05 |
| 15 | step | arm.L.wrist_z | 136–144, 151–157, 167–168, 172–176 | 154 | -0.0054741 | -0.23498 | 0.05 |
| 16 | reversal | arm.L.wrist_z | 164–166 | 166 | -0.0057518 | 0.10781 | 0.05 |
| 17 | change | arm.R.elbow_z | 140–164, 167–172 | 157 | 2.1065 | 1.9527 | 0.05 |
| 18 | change | arm.R.wrist_z | 139–164, 167–172 | 157 | 1.8621 | 1.706 | 0.05 |
| 19 | change | boot.L.sole.ground_z | 143–150, 168–170 | 169 | 1.1251e-06 | 0.042721 | 0.015 |
| 20 | step | boot.L.sole.ground_z | 151, 168–169, 171 | 168 | 2.9802e-07 | 0.027281 | 0.015 |
| 21 | change | boot.L.sole.top_z | 143–150, 168–170 | 169 | 0.078444 | 0.12116 | 0.015 |
| 22 | step | boot.L.sole.top_z | 151, 168–169, 171 | 168 | 2.7464e-07 | 0.027281 | 0.015 |
| 23 | change | boot.R.sole.ground_z | 142–150, 167–173 | 169 | 2.6195e-07 | 0.11405 | 0.015 |
| 24 | step | boot.R.sole.ground_z | 151, 167–169, 171–174 | 167 | -1.1921e-07 | 0.056357 | 0.015 |
| 25 | change | boot.R.sole.top_z | 142–150, 167–173 | 169 | 0.078443 | 0.1925 | 0.015 |
| 26 | step | boot.R.sole.top_z | 151, 167–169, 171–174 | 167 | -1.3791e-07 | 0.056357 | 0.015 |
| 27 | change | boot.R.sole.world_x | 167–172 | 169 | -0.8748 | -0.84153 | 0.015 |
| 28 | step | boot.R.sole.world_x | 167 | 167 | -4.6124e-07 | 0.017246 | 0.015 |
| 29 | change | hips.hem.drop.back | 155–163 | 158 | 0.51741 | 0.45851 | 0.04 |
| 30 | change | hips.hem.drop.front | 153–165, 176–178 | 158 | 0.52385 | 0.41612 | 0.04 |
| 31 | step | hips.hem.drop.front | 166 | 166 | -0.00042349 | 0.058349 | 0.04 |
| 32 | change | hips.hem.drop.left | 156–162, 168–171 | 170 | 0.43682 | 0.48633 | 0.04 |
| 33 | change | hips.hem.drop.left_back | 155–163 | 157 | 0.50506 | 0.45108 | 0.04 |
| 34 | change | hips.hem.drop.left_front | 130–136, 148–150, 153–164, 167–172 | 157 | 0.49045 | 0.36492 | 0.04 |
| 35 | step | hips.hem.drop.left_front | 167 | 167 | -0.00087133 | 0.04494 | 0.04 |
| 36 | change | hips.hem.drop.right | 155–163 | 158 | 0.44452 | 0.38299 | 0.04 |
| 37 | change | hips.hem.drop.right_back | 154–164 | 158 | 0.51098 | 0.44173 | 0.04 |
| 38 | change | hips.hem.drop.right_front | 131–135, 141, 153–165, 175–180 | 158 | 0.51772 | 0.34918 | 0.04 |
| 39 | step | hips.hem.drop.right_front | 152–153, 165–166, 175 | 166 | -0.00057261 | 0.081719 | 0.04 |
| 40 | change | hips.hem.off_center | 131–135, 153–165, 176–179 | 157 | 0.021963 | 0.1809 | 0.05 |
| 41 | step | hips.hem.off_center | 166 | 166 | 0.001191 | -0.087764 | 0.05 |
| 42 | change | hips.lining.min_radius | 155–162 | 157 | 0.60187 | 0.49931 | 0.084261 |
| 43 | change | hips.tunic.off_center | 132–134, 153–165, 177–178 | 158 | 0.015337 | 0.14959 | 0.05 |
| 44 | step | hips.tunic.off_center | 166 | 166 | 0.00090618 | -0.068248 | 0.05 |
| 45 | change | leg.L.calf.min_radius | 154–164, 168–171 | 158 | 0.26339 | 0.14248 | 0.036874 |
| 46 | step | leg.L.calf.min_radius | 165–166 | 165 | -0.0014606 | 0.038165 | 0.035698 |
| 47 | change | leg.L.calf.off_center | 154–164 | 158 | 0.08667 | 0.21256 | 0.05 |
| 48 | change | leg.L.knee.depth | 155–157 | 155 | 0.82714 | 0.91932 | 0.082714 |
| 49 | change | leg.R.calf.min_radius | 154–164 | 157 | 0.28114 | 0.19013 | 0.03936 |
| 50 | change | leg.R.calf.off_center | 155–163 | 157 | 0.07739 | 0.16397 | 0.05 |
| 51 | change | leg.R.knee.depth | 154–164 | 158 | 0.7954 | 0.91931 | 0.07954 |
| 52 | change | leg.R.knee.off_center | 155–163 | 158 | 0.098432 | 0.1575 | 0.05 |
| 53 | change | rig.Hem.L.socket | 130–136, 147–150, 153–165, 176–178 | 157 | 0.048604 | 0.24113 | 0.05 |
| 54 | step | rig.Hem.L.socket | 151, 153, 166, 168, 172 | 172 | -0.00011454 | -0.090156 | 0.05 |
| 55 | change | rig.Hem.R.socket | 130–136, 141–150, 153–165, 176–180 | 158 | 0.048169 | 0.26521 | 0.05 |
| 56 | step | rig.Hem.R.socket | 141, 153–154, 165–166 | 153 | 0.001898 | 0.070411 | 0.05 |
| 57 | change | rig.Pelvis.socket | 131–135, 153–165, 176–178 | 157 | 0.018318 | 0.23832 | 0.05 |
| 58 | step | rig.Pelvis.socket | 153–154, 165–166 | 166 | 0.0018306 | -0.066678 | 0.05 |
| 59 | change | rig.Shin.R.turn_deg | 152, 166 | 166 | 0.30471 | 24.089 | 15 |
| 60 | angular speed (deg/s) | rig.Shin.R.turn_deg | 152, 166 | 166 | 9.1414 | 722.68 | 450 |
| 61 | step | rig.Shin.R.turn_deg | 152, 167 | 167 | -0.013491 | -23.078 | 15 |
| 62 | change | rig.Shoulder.L.socket | 138–166 | 144 | 5.9866e-08 | 0.149 | 0.05 |
| 63 | change | rig.Thigh.R.turn_deg | 166 | 166 | 0.30242 | 19.323 | 15 |
| 64 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 166 | 166 | 9.0725 | 579.68 | 450 |
| 65 | step | rig.Thigh.R.turn_deg | 167 | 167 | -0.014528 | -18.312 | 15 |
| 66 | change | torso.waist.off_center | 156–163 | 159 | 0.0035664 | 0.10449 | 0.05 |
| 67 | shared risk | upper.collar.intersects.tunic | 105–235 | 105 | 1 | 1 | 0.5 |
| 68 | change | upper.cuff.L.intersects.strap.front | 156–160 | 156 | 0 | 1 | 0.5 |
| 69 | new risk | upper.cuff.L.intersects.strap.front | 156–160 | 156 | 0 | 1 | 0.5 |
| 70 | step | upper.cuff.L.intersects.strap.front | 156, 161 | 156 | 0 | 1 | 0.5 |
| 71 | change | upper.eye.L.center_x | 187–219 | 188 | 0.56477 | 0.61645 | 0.04 |
| 72 | change | upper.eye.L.center_y | 189–195 | 189 | 0.77786 | 0.81915 | 0.04 |
| 73 | change | upper.eye.L.max_edge | 166–205 | 190 | 0.047918 | 0.066839 | 0.015 |
| 74 | change | upper.eye.L.span_x | 135–158 | 144 | 0.46046 | 0.371 | 0.055255 |
| 75 | step | upper.eye.L.span_y | 133–134 | 134 | 0.030213 | 0.062942 | 0.044601 |
| 76 | change | upper.eye.L.span_y | 134–158, 162–209 | 144 | 0.23618 | 0.36418 | 0.028341 |
| 77 | change | upper.eye.L.span_z | 136–157 | 144 | 0.24856 | 0.20419 | 0.029827 |
| 78 | change | upper.eye.R.center_x | 187–206 | 188 | -0.64848 | -0.60148 | 0.04 |
| 79 | change | upper.eye.R.center_y | 189–196 | 189 | 0.77773 | 0.81927 | 0.04 |
| 80 | change | upper.eye.R.max_edge | 166–204 | 185 | 0.049067 | 0.066653 | 0.015 |
| 81 | change | upper.eye.R.span_x | 135–157 | 144 | 0.4671 | 0.37429 | 0.056052 |
| 82 | change | upper.eye.R.span_y | 133–158, 162–209 | 144 | 0.2469 | 0.37435 | 0.029627 |
| 83 | step | upper.eye.R.span_y | 133–134 | 134 | 0.031645 | 0.06584 | 0.046419 |
| 84 | change | upper.eye.R.span_z | 137–156, 188–204 | 144 | 0.254 | 0.20661 | 0.030479 |
| 85 | change | upper.satchel.intersects.tunic | 132–134, 153–165, 176–180 | 132 | 0 | 1 | 0.5 |
| 86 | step | upper.satchel.intersects.tunic | 132, 135, 153, 166, 176, 181 | 132 | 0 | 1 | 0.5 |
| 87 | change | upper.scarf.high.center_z | 139–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 193 | 171 | 0.10677 | 0.25594 | 0.04 |
| 88 | step | upper.scarf.high.center_z | 160–161, 167–169, 174–176 | 175 | -0.00066823 | -0.051557 | 0.04 |
| 89 | change | upper.scarf.high.span_x | 142, 155–158, 170–174 | 172 | 0.18618 | 0.24226 | 0.022342 |
| 90 | step | upper.scarf.high.span_x | 170, 175 | 170 | 0.00013392 | 0.024075 | 0.02231 |
| 91 | change | upper.scarf.high.span_z | 135–136, 139–145, 148–152, 154–160, 162–167, 173–182, 184–190, 193–196, 201–202 | 164 | 0.57424 | 0.80641 | 0.068909 |
| 92 | step | upper.scarf.high.span_z | 139, 146–148, 153–154, 161–163, 167–168, 176–178, 182–184, 191 | 177 | 0.0030198 | 0.1395 | 0.066838 |
| 93 | change | upper.scarf.low.center_z | 141–146, 150–152, 156–161, 165–168, 171–176, 180–182, 186–190 | 159 | 0.078307 | 0.18556 | 0.04 |
| 94 | step | upper.scarf.low.span_x | 166 | 166 | 0.00012093 | 0.023376 | 0.02 |
| 95 | change | upper.scarf.low.span_x | 167–168 | 167 | 0.16142 | 0.1879 | 0.02 |
| 96 | change | upper.scarf.low.span_z | 151–153, 157–160, 166–168, 172–175, 181–183 | 167 | 0.43992 | 0.5422 | 0.052791 |
| 97 | step | upper.scarf.low.span_z | 166 | 166 | 0.00033284 | 0.055472 | 0.052737 |
| 98 | change | upper.sheath.intersects.tunic | 141–151 | 141 | 0 | 1 | 0.5 |
| 99 | step | upper.sheath.intersects.tunic | 141, 152 | 141 | 0 | 1 | 0.5 |
| 100 | change | upper.strap.front.center_x | 156–162 | 158 | 0.13574 | 0.083417 | 0.04 |
| 101 | change | upper.strap.front.max_edge | 144–150, 155–163 | 160 | 0.033878 | 0.054747 | 0.015 |
| 102 | change | upper.strap.front.span_y | 154–164 | 157 | 1.3342 | 1.0439 | 0.16011 |
| 103 | change | upper.strap.front.span_z | 154–164 | 157 | 0.80614 | 0.97237 | 0.096737 |
| 104 | step | upper.strap.front.span_z | 166 | 166 | 0.0028826 | -0.099872 | 0.099499 |
