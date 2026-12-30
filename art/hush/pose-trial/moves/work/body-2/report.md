# Whole-body comparison

Frames 105–235 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\quiet-context.blend

Candidate ..\landed-2.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 138–166 | 145 | 0.30276 | 0.47596 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 142–179 | 157 | 156.67 | 81.356 | 15 |
| 3 | change | arm.L.elbow_z | 129–136, 138–152, 154–166, 168–172, 175–181 | 157 | 2.072 | 1.5962 | 0.05 |
| 4 | step | arm.L.elbow_z | 138–143, 151–156, 166–168 | 154 | -0.0040817 | -0.16874 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 164–165 | 165 | -0.0051107 | 0.1015 | 0.05 |
| 6 | change | arm.L.glove_length | 139–144, 147–167, 172–174 | 141 | 0.79509 | 0.70511 | 0.079509 |
| 7 | change | arm.L.knuckle_crown_radius | 134–176 | 141 | 0.14676 | 0.18099 | 0.022014 |
| 8 | change | arm.L.shoulder_offset | 138–166 | 144 | 5.9866e-08 | 0.149 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 141–150 | 149 | 0.21837 | 0.25926 | 0.034939 |
| 10 | step | arm.L.sleeve_80_area | 175 | 175 | 8.3263e-07 | 0.034901 | 0.030932 |
| 11 | change | arm.L.sleeve_80_fallback | 154–174 | 154 | 0 | 1 | 0.5 |
| 12 | step | arm.L.sleeve_80_fallback | 154, 175 | 154 | 0 | 1 | 0.5 |
| 13 | change | arm.L.wrist_angle_deg | 141–174 | 152 | 24.432 | 1.2863e-05 | 18 |
| 14 | change | arm.L.wrist_z | 129–135, 137–154, 156–163, 165–175, 179–181 | 147 | 1.8993 | 2.8555 | 0.05 |
| 15 | step | arm.L.wrist_z | 136–143, 151–157, 167–168, 172–176 | 154 | -0.0054741 | -0.21992 | 0.05 |
| 16 | reversal | arm.L.wrist_z | 164–166 | 166 | -0.0057518 | 0.093879 | 0.05 |
| 17 | change | arm.R.elbow_z | 137–165, 169–171 | 157 | 2.1065 | 1.9527 | 0.05 |
| 18 | change | arm.R.wrist_z | 137–165, 169–171 | 149 | 1.8362 | 1.6666 | 0.05 |
| 19 | change | boot.L.sole.ground_z | 164–174 | 169 | 1.1251e-06 | 0.12 | 0.015 |
| 20 | step | boot.L.sole.ground_z | 164–168, 171–175 | 166 | 4.1723e-07 | 0.025543 | 0.015 |
| 21 | change | boot.L.sole.top_z | 164–174 | 169 | 0.078444 | 0.19844 | 0.015 |
| 22 | step | boot.L.sole.top_z | 164–168, 171–175 | 166 | 3.8918e-07 | 0.025543 | 0.015 |
| 23 | change | boot.R.sole.ground_z | 164–174 | 169 | 2.6195e-07 | 0.12 | 0.015 |
| 24 | step | boot.R.sole.ground_z | 164–168, 171–175 | 166 | 7.7486e-07 | 0.02554 | 0.015 |
| 25 | change | boot.R.sole.top_z | 164–174 | 169 | 0.078443 | 0.19844 | 0.015 |
| 26 | step | boot.R.sole.top_z | 164–168, 171–175 | 166 | 7.3745e-07 | 0.02554 | 0.015 |
| 27 | change | hips.hem.drop.back | 154–165 | 158 | 0.51741 | 0.45854 | 0.04 |
| 28 | change | hips.hem.drop.front | 152–168, 178 | 158 | 0.52385 | 0.41616 | 0.04 |
| 29 | change | hips.hem.drop.left | 155–163 | 156 | 0.4429 | 0.39505 | 0.04 |
| 30 | change | hips.hem.drop.left_back | 155–163 | 157 | 0.50506 | 0.45108 | 0.04 |
| 31 | change | hips.hem.drop.left_front | 130–137, 152–167 | 157 | 0.49045 | 0.36492 | 0.04 |
| 32 | change | hips.hem.drop.right | 154–165 | 158 | 0.44452 | 0.38303 | 0.04 |
| 33 | change | hips.hem.drop.right_back | 154–165 | 158 | 0.51098 | 0.44177 | 0.04 |
| 34 | change | hips.hem.drop.right_front | 131–136, 151–169, 175–182 | 158 | 0.51772 | 0.34925 | 0.04 |
| 35 | change | hips.hem.off_center | 131–137, 151–168, 176–181 | 157 | 0.021963 | 0.1809 | 0.05 |
| 36 | change | hips.lining.min_radius | 155–163 | 157 | 0.60187 | 0.49931 | 0.084261 |
| 37 | change | hips.tunic.off_center | 132–134, 152–168 | 158 | 0.015337 | 0.14954 | 0.05 |
| 38 | change | leg.L.calf.min_radius | 153–167 | 158 | 0.26339 | 0.14255 | 0.036874 |
| 39 | change | leg.L.calf.off_center | 153–167 | 158 | 0.08667 | 0.21251 | 0.05 |
| 40 | change | leg.L.knee.depth | 154–157 | 155 | 0.82714 | 0.9195 | 0.082714 |
| 41 | change | leg.R.calf.min_radius | 153–165 | 157 | 0.28114 | 0.19013 | 0.03936 |
| 42 | change | leg.R.calf.off_center | 154–164 | 157 | 0.07739 | 0.16397 | 0.05 |
| 43 | change | leg.R.knee.depth | 153–166 | 157 | 0.79574 | 0.91967 | 0.079574 |
| 44 | change | leg.R.knee.off_center | 155–164 | 157 | 0.09861 | 0.15767 | 0.05 |
| 45 | change | rig.Hem.L.socket | 130–139, 151–168, 178 | 157 | 0.048604 | 0.24113 | 0.05 |
| 46 | change | rig.Hem.R.socket | 130–139, 151–168, 176–181 | 158 | 0.048169 | 0.26512 | 0.05 |
| 47 | change | rig.Pelvis.socket | 131–137, 152–168 | 157 | 0.018318 | 0.23832 | 0.05 |
| 48 | change | rig.Shoulder.L.socket | 138–166 | 144 | 5.9866e-08 | 0.149 | 0.05 |
| 49 | change | torso.waist.off_center | 156–164 | 159 | 0.0035664 | 0.10439 | 0.05 |
| 50 | shared risk | upper.collar.intersects.tunic | 105–235 | 105 | 1 | 1 | 0.5 |
| 51 | change | upper.cuff.L.intersects.strap.front | 156–160 | 156 | 0 | 1 | 0.5 |
| 52 | new risk | upper.cuff.L.intersects.strap.front | 156–160 | 156 | 0 | 1 | 0.5 |
| 53 | step | upper.cuff.L.intersects.strap.front | 156, 161 | 156 | 0 | 1 | 0.5 |
| 54 | change | upper.eye.L.center_x | 187–219 | 188 | 0.56477 | 0.61645 | 0.04 |
| 55 | change | upper.eye.L.center_y | 189–195 | 189 | 0.77786 | 0.81915 | 0.04 |
| 56 | change | upper.eye.L.max_edge | 166–205 | 190 | 0.047918 | 0.066839 | 0.015 |
| 57 | change | upper.eye.L.span_x | 135–158 | 144 | 0.46046 | 0.371 | 0.055255 |
| 58 | step | upper.eye.L.span_y | 133–134 | 134 | 0.030213 | 0.062942 | 0.044601 |
| 59 | change | upper.eye.L.span_y | 134–158, 162–209 | 144 | 0.23618 | 0.36418 | 0.028341 |
| 60 | change | upper.eye.L.span_z | 136–157 | 144 | 0.24856 | 0.20419 | 0.029827 |
| 61 | change | upper.eye.R.center_x | 187–206 | 188 | -0.64848 | -0.60148 | 0.04 |
| 62 | change | upper.eye.R.center_y | 189–196 | 189 | 0.77773 | 0.81927 | 0.04 |
| 63 | change | upper.eye.R.max_edge | 166–204 | 185 | 0.049067 | 0.066653 | 0.015 |
| 64 | change | upper.eye.R.span_x | 135–157 | 144 | 0.4671 | 0.37429 | 0.056052 |
| 65 | change | upper.eye.R.span_y | 133–158, 162–209 | 144 | 0.2469 | 0.37435 | 0.029627 |
| 66 | step | upper.eye.R.span_y | 133–134 | 134 | 0.031645 | 0.06584 | 0.046419 |
| 67 | change | upper.eye.R.span_z | 137–156, 188–204 | 144 | 0.254 | 0.20661 | 0.030479 |
| 68 | change | upper.satchel.intersects.tunic | 132–136, 151–169, 175–181 | 132 | 0 | 1 | 0.5 |
| 69 | step | upper.satchel.intersects.tunic | 132, 137, 151, 170, 175, 182 | 132 | 0 | 1 | 0.5 |
| 70 | change | upper.scarf.high.center_z | 139–144, 147–150, 153–159, 162–165, 168–174, 177–180, 183–189, 193 | 171 | 0.10677 | 0.25594 | 0.04 |
| 71 | step | upper.scarf.high.center_z | 160–161, 167–169, 174–176 | 175 | -0.00066823 | -0.051557 | 0.04 |
| 72 | change | upper.scarf.high.span_x | 142, 155–158, 170–174 | 172 | 0.18618 | 0.24226 | 0.022342 |
| 73 | step | upper.scarf.high.span_x | 170, 175 | 170 | 0.00013392 | 0.024075 | 0.02231 |
| 74 | change | upper.scarf.high.span_z | 135–136, 139–145, 148–152, 154–160, 162–167, 173–182, 184–190, 193–196, 201–202 | 164 | 0.57424 | 0.80641 | 0.068909 |
| 75 | step | upper.scarf.high.span_z | 139, 146–148, 153–154, 161–163, 167–168, 176–178, 182–184, 191 | 177 | 0.0030198 | 0.1395 | 0.066838 |
| 76 | change | upper.scarf.low.center_z | 141–146, 150–152, 156–161, 165–168, 171–176, 180–182, 186–190 | 159 | 0.078307 | 0.18556 | 0.04 |
| 77 | step | upper.scarf.low.span_x | 166 | 166 | 0.00012093 | 0.023376 | 0.02 |
| 78 | change | upper.scarf.low.span_x | 167–168 | 167 | 0.16142 | 0.1879 | 0.02 |
| 79 | change | upper.scarf.low.span_z | 151–153, 157–160, 166–168, 172–175, 181–183 | 167 | 0.43992 | 0.5422 | 0.052791 |
| 80 | step | upper.scarf.low.span_z | 166 | 166 | 0.00033284 | 0.055472 | 0.052737 |
| 81 | change | upper.strap.front.center_x | 156–163 | 158 | 0.13574 | 0.083418 | 0.04 |
| 82 | change | upper.strap.front.max_edge | 144–150, 155–163 | 156 | 0.033617 | 0.054568 | 0.015 |
| 83 | change | upper.strap.front.span_y | 154–164 | 157 | 1.3342 | 1.0439 | 0.16011 |
| 84 | change | upper.strap.front.span_z | 153–166 | 157 | 0.80614 | 0.97237 | 0.096737 |
