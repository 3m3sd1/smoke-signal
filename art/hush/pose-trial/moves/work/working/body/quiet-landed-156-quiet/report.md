# Whole-body comparison

Frames 157–256 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-156.blend

Candidate ..\..\route\quiet-landed-156-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 171–207 | 179 | 0.49765 | 0.30234 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 188–208 | 198 | 90.253 | 156.29 | 15 |
| 3 | change | arm.L.elbow_z | 163–203, 205–230 | 174 | 2.8037 | 2.0124 | 0.05 |
| 4 | change | arm.L.glove_length | 164–211 | 164 | 0.7127 | 0.79275 | 0.07127 |
| 5 | change | arm.L.knuckle_crown_radius | 164–211 | 199 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 171–207 | 183 | 0.149 | 6.1439e-08 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 173–186 | 186 | 0.26096 | 0.21869 | 0.041753 |
| 8 | change | arm.L.sleeve_80_fallback | 196–201 | 196 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 164–211 | 191 | 9.9932e-06 | 23.405 | 18 |
| 10 | change | arm.L.wrist_z | 162–169, 171–202, 204–232 | 174 | 3.1403 | 1.7752 | 0.05 |
| 11 | reversal | arm.L.wrist_z | 187–188 | 188 | -1.1657 | 0.0054358 | 0.05 |
| 12 | change | arm.R.elbow_z | 163–216, 218–223, 225–227, 231–236 | 208 | 2.3693 | 2.0305 | 0.05 |
| 13 | change | arm.R.wrist_z | 163–216, 218–223, 230–240 | 208 | 2.1324 | 1.7714 | 0.05 |
| 14 | change | boot.L.sole.ground_z | 204–211, 218–223 | 208 | 0.37531 | 1.1187e-07 | 0.015 |
| 15 | change | boot.L.sole.top_z | 204–211, 218–223 | 208 | 0.45375 | 0.078443 | 0.015 |
| 16 | change | boot.R.sole.ground_z | 204–211, 218–223 | 208 | 0.37531 | 2.0235e-07 | 0.015 |
| 17 | change | boot.R.sole.top_z | 204–211, 218–223 | 208 | 0.45375 | 0.078443 | 0.015 |
| 18 | change | hips.hem.drop.back | 163–170, 188–203, 212–216 | 201 | 0.42627 | 0.51221 | 0.04 |
| 19 | change | hips.hem.drop.front | 163–171, 187–229 | 201 | 0.38405 | 0.51831 | 0.04 |
| 20 | change | hips.hem.drop.left | 164–170, 188–203, 212–216 | 188 | 0.36624 | 0.44302 | 0.04 |
| 21 | change | hips.hem.drop.left_back | 163–170, 188–203, 212–216 | 201 | 0.42777 | 0.51003 | 0.04 |
| 22 | change | hips.hem.drop.left_front | 163–170, 187–229 | 201 | 0.31708 | 0.51079 | 0.04 |
| 23 | change | hips.hem.drop.right | 163–170, 188–203, 212–216 | 201 | 0.33894 | 0.43782 | 0.04 |
| 24 | change | hips.hem.drop.right_back | 163–170, 188–203, 212–216 | 201 | 0.40237 | 0.50237 | 0.04 |
| 25 | change | hips.hem.drop.right_front | 163–171, 187–204, 212–217, 224–229 | 201 | 0.27593 | 0.4849 | 0.04 |
| 26 | change | hips.hem.min_radius | 164–169, 188–202, 213–216 | 201 | 0.55414 | 0.65486 | 0.07758 |
| 27 | change | hips.hem.off_center | 163–171, 187–229 | 201 | 0.22595 | 0.038699 | 0.05 |
| 28 | change | hips.lining.depth | 164–166, 188–196, 199–202, 213–215 | 201 | 1.0817 | 1.2084 | 0.10817 |
| 29 | change | hips.lining.min_radius | 163–170, 188–203, 212–216 | 201 | 0.46994 | 0.59835 | 0.065792 |
| 30 | change | hips.lining.off_center | 164–169, 188–202, 213–215 | 195 | 0.078427 | 0.0061531 | 0.05 |
| 31 | change | hips.tunic.min_radius | 164–169, 188–196, 199–201 | 188 | 0.54169 | 0.62646 | 0.075837 |
| 32 | change | hips.tunic.off_center | 163–171, 187–221, 224–229 | 201 | 0.19928 | 0.024728 | 0.05 |
| 33 | change | leg.L.calf.min_radius | 163–170, 188–229 | 201 | 0.098478 | 0.26844 | 0.02 |
| 34 | change | leg.L.calf.off_center | 163–170, 188–217, 224–228 | 201 | 0.23972 | 0.082585 | 0.05 |
| 35 | change | leg.L.cuff_overlap | 192–195, 200–202, 213–214 | 201 | 0.32655 | 0.26122 | 0.04 |
| 36 | change | leg.L.knee.depth | 203–212, 216–217, 224–228 | 212 | 0.91747 | 0.7993 | 0.091747 |
| 37 | change | leg.L.knee.off_center | 203–204, 212, 216–217, 225–227 | 212 | 0.15674 | 0.10033 | 0.05 |
| 38 | change | leg.L.thigh.depth | 164–167, 188–202, 213–215 | 193 | 0.83636 | 0.74297 | 0.083636 |
| 39 | change | leg.R.calf.min_radius | 163–170, 188–203, 212–216 | 188 | 0.13792 | 0.28091 | 0.02 |
| 40 | change | leg.R.calf.off_center | 163–170, 188–203, 213–216 | 188 | 0.21564 | 0.077696 | 0.05 |
| 41 | change | leg.R.knee.depth | 163–170, 188–203, 213–215 | 170 | 0.91965 | 0.79508 | 0.091965 |
| 42 | change | leg.R.knee.off_center | 163–170, 196–198 | 170 | 0.15764 | 0.098271 | 0.05 |
| 43 | change | rig.Elbow.L.turn_deg | 171–173, 187–188, 212–213 | 188 | 77.748 | 0.31727 | 15 |
| 44 | change | rig.Elbow.R.turn_deg | 188 | 188 | 16.751 | 0.18773 | 15 |
| 45 | change | rig.Hand.L.turn_deg | 171–173, 187–188, 212–213 | 188 | 77.748 | 0.24841 | 15 |
| 46 | change | rig.Hand.R.turn_deg | 188 | 188 | 16.714 | 0.23925 | 15 |
| 47 | change | rig.Head.turn_deg | 171–172, 188, 213 | 188 | 29.348 | 0.52281 | 15 |
| 48 | change | rig.Hem.L.socket | 163–171, 187–229 | 200 | 0.29436 | 0.028932 | 0.05 |
| 49 | change | rig.Hem.R.socket | 163–171, 187–219, 224–229 | 201 | 0.34946 | 0.060784 | 0.05 |
| 50 | change | rig.Neck.turn_deg | 188 | 188 | 16.8 | 0.31908 | 15 |
| 51 | change | rig.Pelvis.socket | 163–171, 187–229 | 201 | 0.34704 | 0.019694 | 0.05 |
| 52 | change | rig.Scarf.high.turn_deg | 188 | 188 | 16.818 | 0.23883 | 15 |
| 53 | change | rig.Scarf.low.turn_deg | 188 | 188 | 16.818 | 0.23883 | 15 |
| 54 | change | rig.Shin.L.turn_deg | 163, 171, 188 | 188 | 27.302 | 0.48566 | 15 |
| 55 | change | rig.Shin.R.turn_deg | 163, 187–188 | 163 | 31.163 | 0.34808 | 15 |
| 56 | change | rig.Shoulder.L.socket | 171–207 | 183 | 0.149 | 6.1439e-08 | 0.05 |
| 57 | change | rig.Shoulder.L.turn_deg | 171–173, 187–188, 212 | 188 | 74.986 | 0.33906 | 15 |
| 58 | change | rig.Shoulder.R.turn_deg | 188 | 188 | 16.751 | 0.20564 | 15 |
| 59 | change | rig.Thigh.L.turn_deg | 163, 188 | 188 | 18.644 | 0.43425 | 15 |
| 60 | change | rig.Thigh.R.turn_deg | 163, 188 | 163 | 25.602 | 0.34582 | 15 |
| 61 | change | rig.Torso.turn_deg | 188 | 188 | 16.818 | 0.23883 | 15 |
| 62 | change | torso.waist.depth | 199–200 | 200 | 1.3239 | 1.1575 | 0.13239 |
| 63 | change | torso.waist.off_center | 164–169, 188–201, 213–215 | 200 | 0.13507 | 0.0046808 | 0.05 |
| 64 | change | upper.buckle.span_z | 208–230 | 215 | 0.13387 | 0.15838 | 0.02 |
| 65 | change | upper.collar.intersects.tunic | 171–187 | 171 | 1 | 0 | 0.5 |
| 66 | change | upper.cuff.L.intersects.strap.front | 188–204 | 188 | 1 | 0 | 0.5 |
| 67 | change | upper.eye.L.center_x | 177–181, 187–219, 255–256 | 189 | 0.62888 | 0.56511 | 0.04 |
| 68 | change | upper.eye.L.center_y | 189–190, 203–220, 244–246 | 246 | 0.82876 | 0.7706 | 0.04 |
| 69 | reversal | upper.eye.L.center_y | 248 | 248 | -0.041343 | 0.0090457 | 0.04 |
| 70 | change | upper.eye.L.max_edge | 203–246 | 203 | 0.079579 | 0.045213 | 0.019895 |
| 71 | change | upper.eye.L.span_x | 203–246 | 205 | 0.59244 | 0.44156 | 0.071093 |
| 72 | change | upper.eye.L.span_y | 163–171, 200–251 | 169 | 0.091763 | 0.50707 | 0.02 |
| 73 | step | upper.eye.L.span_y | 243–245, 249–250 | 244 | -5.1039e-07 | -0.19891 | 0.03555 |
| 74 | reversal | upper.eye.L.span_y | 247–248 | 248 | -0.11595 | 0.14033 | 0.025072 |
| 75 | change | upper.eye.L.span_z | 203–246 | 203 | 0.28933 | 0.21859 | 0.03472 |
| 76 | change | upper.eye.R.center_x | 169, 174–204, 213–219, 255–256 | 188 | -0.53379 | -0.64844 | 0.04 |
| 77 | change | upper.eye.R.center_y | 189–190, 203–220, 244–246 | 246 | 0.82865 | 0.77047 | 0.04 |
| 78 | reversal | upper.eye.R.center_y | 248 | 248 | -0.041343 | 0.0088472 | 0.04 |
| 79 | change | upper.eye.R.max_edge | 203–246 | 203 | 0.079655 | 0.047029 | 0.019914 |
| 80 | change | upper.eye.R.span_x | 203–246 | 205 | 0.5923 | 0.44186 | 0.071076 |
| 81 | change | upper.eye.R.span_y | 163–171, 200–251 | 250 | 0.093842 | 0.51251 | 0.02 |
| 82 | step | upper.eye.R.span_y | 243–245, 249–250 | 244 | -5.5108e-05 | -0.20169 | 0.035501 |
| 83 | reversal | upper.eye.R.span_y | 247–248 | 248 | -0.11484 | 0.14427 | 0.025029 |
| 84 | change | upper.eye.R.span_z | 220–246 | 242 | 0.28946 | 0.23798 | 0.034735 |
| 85 | change | upper.satchel.intersects.tunic | 163–171, 187–229 | 163 | 1 | 0 | 0.5 |
| 86 | change | upper.scarf.high.center_z | 169–173, 176–181, 184–187, 190–196, 199–202, 205–212, 214–217, 220–226, 229–232, 236–240 | 208 | 0.25594 | 0.089302 | 0.04 |
| 87 | change | upper.scarf.high.intersects.hood | 206–212 | 206 | 1 | 0 | 0.5 |
| 88 | change | upper.scarf.high.span_x | 192–195, 207–211, 222–225 | 209 | 0.24226 | 0.18517 | 0.029071 |
| 89 | change | upper.scarf.high.span_z | 170–174, 176–182, 185–189, 191–197, 199–204, 206–213, 215–219, 221–227, 230–233, 236–241 | 201 | 0.8064 | 0.57698 | 0.096768 |
| 90 | change | upper.scarf.low.center_z | 172–175, 178–183, 187–190, 193–198, 202–204, 208–214, 217–219, 223–228 | 211 | 0.19661 | 0.078193 | 0.04 |
| 91 | change | upper.scarf.low.span_x | 189–190, 204–205, 219–220 | 219 | 0.19049 | 0.16004 | 0.022859 |
| 92 | change | upper.scarf.low.span_z | 173–175, 188–190, 194–197, 203–205, 209–212, 218–220, 225 | 189 | 0.55477 | 0.43743 | 0.066572 |
| 93 | change | upper.sheath.intersects.tunic | 173–176, 180–186 | 173 | 1 | 0 | 0.5 |
| 94 | change | upper.strap.front.center_x | 188–201, 213–216 | 200 | 0.074815 | 0.13579 | 0.04 |
| 95 | change | upper.strap.front.center_y | 170 | 170 | 0.52056 | 0.47823 | 0.04 |
| 96 | change | upper.strap.front.intersects.buckle | 172–174, 204–211 | 172 | 0 | 1 | 0.5 |
| 97 | change | upper.strap.front.max_edge | 171–186, 188–201, 204–211, 213–216 | 174 | 0.069942 | 0.034117 | 0.017486 |
| 98 | change | upper.strap.front.span_y | 163–170, 188–202, 213–216 | 200 | 1.0321 | 1.2978 | 0.12385 |
| 99 | change | upper.strap.front.span_z | 163–170, 188–202 | 166 | 0.98073 | 0.82916 | 0.11769 |
| 100 | change | upper.strap.rear.span_y | 170–171 | 170 | 1.0302 | 1.163 | 0.12363 |
