# Whole-body comparison

Frames 157–256 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-156-quiet.blend

Candidate ..\..\route\quiet-landed-156.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 171–207 | 179 | 0.30234 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 172 | 172 | -1.447e-05 | 0.092978 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 188–208 | 198 | 156.29 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 188 | 188 | 2.9983 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 188 | 188 | -0.099943 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 163–203, 205–230 | 174 | 2.0124 | 2.8037 | 0.05 |
| 7 | step | arm.L.elbow_z | 163–164, 170–173, 187–188, 202–206, 210–213, 216–218, 224 | 188 | 0.0041757 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 164–165 | 164 | 0.79275 | 0.7127 | 0.079275 |
| 9 | change | arm.L.knuckle_crown_radius | 164–212 | 199 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 171–207 | 183 | 6.1439e-08 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 172–187 | 186 | 0.21869 | 0.26096 | 0.034991 |
| 12 | change | arm.L.sleeve_80_fallback | 196–201 | 196 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 196, 202 | 196 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 164–211 | 191 | 23.405 | 9.9932e-06 | 18 |
| 15 | change | arm.L.wrist_z | 162–169, 171–202, 204–232 | 174 | 1.7752 | 3.1403 | 0.05 |
| 16 | step | arm.L.wrist_z | 163–164, 170–173, 197, 199–200, 202–206, 209–213, 216–218 | 171 | -0.00078607 | 0.66884 | 0.05 |
| 17 | reversal | arm.L.wrist_z | 187–188 | 188 | 0.0054358 | -1.1657 | 0.05 |
| 18 | change | arm.R.elbow_z | 163–216, 218–223, 225–227, 231–236 | 208 | 2.0305 | 2.3693 | 0.05 |
| 19 | step | arm.R.elbow_z | 163–164, 188, 204–206, 210–213, 216–218, 224–225 | 204 | -0.0022719 | 0.21606 | 0.05 |
| 20 | change | arm.R.wrist_z | 163–216, 218–223, 230–240 | 208 | 1.7714 | 2.1324 | 0.05 |
| 21 | step | arm.R.wrist_z | 163–164, 203–206, 210–213, 216–218, 224–225 | 204 | -0.0027659 | 0.21917 | 0.05 |
| 22 | change | boot.L.sole.ground_z | 204–211, 218–223 | 208 | 1.1187e-07 | 0.37531 | 0.015 |
| 23 | step | boot.L.sole.ground_z | 204–207, 209–212, 218–220, 222–224 | 204 | -3.5763e-07 | 0.15014 | 0.015 |
| 24 | change | boot.L.sole.top_z | 204–211, 218–223 | 208 | 0.078443 | 0.45375 | 0.015 |
| 25 | step | boot.L.sole.top_z | 204–207, 209–212, 218–220, 222–224 | 204 | -3.5295e-07 | 0.15014 | 0.015 |
| 26 | change | boot.R.sole.ground_z | 204–211, 218–223 | 208 | 2.0235e-07 | 0.37531 | 0.015 |
| 27 | step | boot.R.sole.ground_z | 204–207, 209–212, 218–220, 222–224 | 204 | 5.9605e-08 | 0.15013 | 0.015 |
| 28 | change | boot.R.sole.top_z | 204–211, 218–223 | 208 | 0.078443 | 0.45375 | 0.015 |
| 29 | step | boot.R.sole.top_z | 204–207, 209–212, 218–220, 222–224 | 204 | 7.3632e-08 | 0.15013 | 0.015 |
| 30 | change | hips.hem.drop.back | 163–170, 188–203, 212–216 | 201 | 0.51221 | 0.42627 | 0.04 |
| 31 | step | hips.hem.drop.back | 163, 188 | 188 | -0.00025213 | -0.056891 | 0.04 |
| 32 | change | hips.hem.drop.front | 163–171, 187–229 | 201 | 0.51831 | 0.38405 | 0.04 |
| 33 | step | hips.hem.drop.front | 163, 171, 187–188, 212 | 163 | -0.00046588 | -0.088522 | 0.04 |
| 34 | step | hips.hem.drop.left | 163, 188 | 188 | 0.00025057 | -0.058713 | 0.04 |
| 35 | change | hips.hem.drop.left | 164–170, 188–203, 212–216 | 188 | 0.44302 | 0.36624 | 0.04 |
| 36 | change | hips.hem.drop.left_back | 163–170, 188–203, 212–216 | 201 | 0.51003 | 0.42777 | 0.04 |
| 37 | step | hips.hem.drop.left_back | 163, 188 | 188 | 0.00036077 | -0.059242 | 0.04 |
| 38 | change | hips.hem.drop.left_front | 163–170, 187–229 | 201 | 0.51079 | 0.31708 | 0.04 |
| 39 | step | hips.hem.drop.left_front | 163, 171–172, 187–188, 203–204, 212–213, 217 | 188 | 0.0012762 | -0.12753 | 0.04 |
| 40 | change | hips.hem.drop.right | 163–170, 188–203, 212–216 | 201 | 0.43782 | 0.33894 | 0.04 |
| 41 | step | hips.hem.drop.right | 163, 188 | 188 | -0.00034437 | -0.066612 | 0.04 |
| 42 | change | hips.hem.drop.right_back | 163–170, 188–203, 212–216 | 201 | 0.50237 | 0.40237 | 0.04 |
| 43 | step | hips.hem.drop.right_back | 163, 188 | 188 | -0.00033047 | -0.064912 | 0.04 |
| 44 | change | hips.hem.drop.right_front | 163–171, 187–204, 212–217, 224–229 | 201 | 0.4849 | 0.27593 | 0.04 |
| 45 | step | hips.hem.drop.right_front | 163–164, 170–172, 187–188, 203–204, 212–213, 217–218 | 163 | -0.00063866 | -0.14249 | 0.04 |
| 46 | change | hips.hem.min_radius | 188–196, 199–202, 213–215 | 201 | 0.65486 | 0.55414 | 0.091681 |
| 47 | change | hips.hem.off_center | 163–171, 187–229 | 201 | 0.038699 | 0.22595 | 0.05 |
| 48 | step | hips.hem.off_center | 163, 171–172, 187–188, 212, 217 | 163 | 0.0015021 | 0.1328 | 0.05 |
| 49 | change | hips.lining.depth | 188–195, 200–201 | 201 | 1.2084 | 1.0817 | 0.12084 |
| 50 | step | hips.lining.min_radius | 163 | 163 | -0.0018758 | -0.086874 | 0.082856 |
| 51 | change | hips.lining.min_radius | 164–169, 188–203, 212–216 | 201 | 0.59835 | 0.46994 | 0.08377 |
| 52 | change | hips.lining.off_center | 164–169, 188–202, 213–215 | 195 | 0.0061531 | 0.078427 | 0.05 |
| 53 | change | hips.tunic.off_center | 163–171, 187–221, 224–229 | 201 | 0.024728 | 0.19928 | 0.05 |
| 54 | step | hips.tunic.off_center | 163, 171, 187–188, 212, 217 | 163 | 0.0012563 | 0.11208 | 0.05 |
| 55 | change | leg.L.calf.min_radius | 163–170, 188–229 | 201 | 0.26844 | 0.098478 | 0.037582 |
| 56 | step | leg.L.calf.min_radius | 163, 171, 188, 204, 212, 217 | 188 | 0.00064159 | -0.11728 | 0.036573 |
| 57 | change | leg.L.calf.off_center | 163–170, 188–217, 224–228 | 201 | 0.082585 | 0.23972 | 0.05 |
| 58 | step | leg.L.calf.off_center | 163, 171, 188, 212, 217 | 188 | -0.00042913 | 0.114 | 0.05 |
| 59 | change | leg.L.cuff_overlap | 192–195, 200–202, 213–214 | 201 | 0.26122 | 0.32655 | 0.04 |
| 60 | step | leg.L.cuff_overlap | 203, 213 | 213 | -6.9278e-07 | 0.041687 | 0.04 |
| 61 | change | leg.L.knee.depth | 203–221, 224–228 | 212 | 0.7993 | 0.91747 | 0.07993 |
| 62 | change | leg.L.knee.off_center | 203–204, 212, 216–217, 225–227 | 212 | 0.10033 | 0.15674 | 0.05 |
| 63 | change | leg.L.thigh.depth | 164–169, 188–202, 213–215 | 193 | 0.74297 | 0.83636 | 0.074297 |
| 64 | step | leg.L.thigh.depth | 188, 204, 217 | 217 | 5.0714e-08 | -0.10759 | 0.074515 |
| 65 | change | leg.R.calf.depth | 213–215 | 213 | 0.72208 | 0.79564 | 0.072208 |
| 66 | change | leg.R.calf.min_radius | 163–170, 188–203, 212–216 | 188 | 0.28091 | 0.13792 | 0.039328 |
| 67 | step | leg.R.calf.min_radius | 163, 171, 188, 203 | 188 | -0.00036932 | -0.11097 | 0.039379 |
| 68 | change | leg.R.calf.off_center | 163–170, 188–203, 213–216 | 188 | 0.077696 | 0.21564 | 0.05 |
| 69 | step | leg.R.calf.off_center | 163, 171, 188 | 188 | 0.00024039 | 0.11811 | 0.05 |
| 70 | change | leg.R.knee.depth | 163–170, 188–203, 212–216 | 170 | 0.79508 | 0.91965 | 0.079508 |
| 71 | step | leg.R.knee.depth | 163 | 163 | -3.1147e-06 | 0.11441 | 0.079511 |
| 72 | change | leg.R.knee.off_center | 163–170, 196–198 | 170 | 0.098271 | 0.15764 | 0.05 |
| 73 | step | leg.R.knee.off_center | 163 | 163 | -1.3776e-06 | 0.054487 | 0.05 |
| 74 | step | leg.R.thigh.depth | 164, 188 | 188 | -9.5897e-05 | 0.076459 | 0.074523 |
| 75 | change | rig.Elbow.L.turn_deg | 171–173, 187–188, 212–213 | 188 | 0.31727 | 77.748 | 15 |
| 76 | new risk | rig.Elbow.L.turn_deg | 171–172, 188 | 188 | 0.31727 | 77.748 | 35 |
| 77 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 171–173, 187–188, 212–213 | 188 | 9.518 | 2332.5 | 450 |
| 78 | step | rig.Elbow.L.turn_deg | 171, 173–174, 187–189, 212, 214 | 189 | -0.0070123 | -77.475 | 15 |
| 79 | change | rig.Elbow.R.turn_deg | 188 | 188 | 0.18773 | 16.751 | 15 |
| 80 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 188 | 188 | 5.6318 | 502.54 | 450 |
| 81 | step | rig.Elbow.R.turn_deg | 189 | 189 | -0.0097294 | -16.588 | 15 |
| 82 | change | rig.Hand.L.turn_deg | 171–173, 187–188, 212–213 | 188 | 0.24841 | 77.748 | 15 |
| 83 | new risk | rig.Hand.L.turn_deg | 171–172, 188, 212–213 | 188 | 0.24841 | 77.748 | 35 |
| 84 | angular speed (deg/s) | rig.Hand.L.turn_deg | 171–173, 187–188, 212–213 | 188 | 7.4524 | 2332.5 | 450 |
| 85 | step | rig.Hand.L.turn_deg | 171, 173–174, 187–189, 212, 214 | 189 | -0.0012837 | -77.475 | 15 |
| 86 | change | rig.Hand.R.turn_deg | 188 | 188 | 0.23925 | 16.714 | 15 |
| 87 | angular speed (deg/s) | rig.Hand.R.turn_deg | 188 | 188 | 7.1775 | 501.41 | 450 |
| 88 | step | rig.Hand.R.turn_deg | 189 | 189 | -0.01671 | -16.529 | 15 |
| 89 | change | rig.Head.turn_deg | 171–172, 188, 213 | 188 | 0.52281 | 29.348 | 15 |
| 90 | angular speed (deg/s) | rig.Head.turn_deg | 171–172, 188, 213 | 188 | 15.684 | 880.45 | 450 |
| 91 | step | rig.Head.turn_deg | 188–189 | 189 | -0.064229 | -29.025 | 15 |
| 92 | change | rig.Hem.L.socket | 163–171, 187–229 | 200 | 0.028932 | 0.29436 | 0.05 |
| 93 | step | rig.Hem.L.socket | 163, 171–172, 187–188, 204, 212, 217, 230 | 163 | 0.0031682 | 0.16264 | 0.05 |
| 94 | change | rig.Hem.R.socket | 163–171, 187–219, 224–229 | 201 | 0.060784 | 0.34946 | 0.05 |
| 95 | step | rig.Hem.R.socket | 163–164, 171–172, 187–188, 203–204, 212–213, 217–218, 230 | 163 | 0.00028876 | 0.20179 | 0.05 |
| 96 | change | rig.Neck.turn_deg | 188 | 188 | 0.31908 | 16.8 | 15 |
| 97 | angular speed (deg/s) | rig.Neck.turn_deg | 188 | 188 | 9.5724 | 504.01 | 450 |
| 98 | step | rig.Neck.turn_deg | 189 | 189 | -0.0040552 | -16.526 | 15 |
| 99 | change | rig.Pelvis.socket | 163–171, 187–229 | 201 | 0.019694 | 0.34704 | 0.05 |
| 100 | step | rig.Pelvis.socket | 163–164, 170–172, 187–188, 203–204, 212–213, 216–218 | 188 | -0.00069106 | 0.23274 | 0.05 |
| 101 | change | rig.Scarf.high.turn_deg | 188 | 188 | 0.23883 | 16.818 | 15 |
| 102 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 188 | 188 | 7.1649 | 504.55 | 450 |
| 103 | step | rig.Scarf.high.turn_deg | 189 | 189 | -0.0061805 | -16.545 | 15 |
| 104 | change | rig.Scarf.low.turn_deg | 188 | 188 | 0.23883 | 16.818 | 15 |
| 105 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 188 | 188 | 7.1649 | 504.55 | 450 |
| 106 | step | rig.Scarf.low.turn_deg | 189 | 189 | -0.0061812 | -16.545 | 15 |
| 107 | change | rig.Shin.L.turn_deg | 163, 171, 188 | 188 | 0.48566 | 27.302 | 15 |
| 108 | angular speed (deg/s) | rig.Shin.L.turn_deg | 163, 171, 188 | 188 | 14.57 | 819.06 | 450 |
| 109 | step | rig.Shin.L.turn_deg | 163–164, 189 | 189 | 0.021351 | -26.784 | 15 |
| 110 | change | rig.Shin.R.turn_deg | 163, 187–188 | 163 | 0.34808 | 31.163 | 15 |
| 111 | angular speed (deg/s) | rig.Shin.R.turn_deg | 163, 187–188 | 163 | 10.442 | 934.89 | 450 |
| 112 | step | rig.Shin.R.turn_deg | 163–164, 187, 189 | 163 | -0.021404 | 30.016 | 15 |
| 113 | change | rig.Shoulder.L.socket | 171–207 | 183 | 6.1439e-08 | 0.149 | 0.05 |
| 114 | step | rig.Shoulder.L.socket | 172 | 172 | 4.2071e-07 | 0.052683 | 0.05 |
| 115 | change | rig.Shoulder.L.turn_deg | 171–173, 187–188, 212 | 188 | 0.33906 | 74.986 | 15 |
| 116 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 171–173, 187–188, 212 | 188 | 10.172 | 2249.6 | 450 |
| 117 | step | rig.Shoulder.L.turn_deg | 171, 173, 187–189, 212 | 189 | -0.011278 | -74.713 | 15 |
| 118 | new risk | rig.Shoulder.L.turn_deg | 172, 188 | 188 | 0.33906 | 74.986 | 35 |
| 119 | change | rig.Shoulder.R.turn_deg | 188 | 188 | 0.20564 | 16.751 | 15 |
| 120 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 188 | 188 | 6.1692 | 502.54 | 450 |
| 121 | step | rig.Shoulder.R.turn_deg | 189 | 189 | -0.0087744 | -16.579 | 15 |
| 122 | change | rig.Thigh.L.turn_deg | 163, 188 | 188 | 0.43425 | 18.644 | 15 |
| 123 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 163, 188 | 188 | 13.027 | 559.32 | 450 |
| 124 | step | rig.Thigh.L.turn_deg | 163, 189 | 189 | 0.018715 | -18.287 | 15 |
| 125 | change | rig.Thigh.R.turn_deg | 163, 188 | 163 | 0.34582 | 25.602 | 15 |
| 126 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 163, 188 | 163 | 10.375 | 768.06 | 450 |
| 127 | step | rig.Thigh.R.turn_deg | 163–164, 189 | 163 | -0.017828 | 24.666 | 15 |
| 128 | change | rig.Torso.turn_deg | 188 | 188 | 0.23883 | 16.818 | 15 |
| 129 | angular speed (deg/s) | rig.Torso.turn_deg | 188 | 188 | 7.1648 | 504.55 | 450 |
| 130 | step | rig.Torso.turn_deg | 189 | 189 | -0.0061737 | -16.545 | 15 |
| 131 | change | torso.waist.depth | 199–200 | 200 | 1.1575 | 1.3239 | 0.11575 |
| 132 | change | torso.waist.off_center | 164–169, 188–201, 213–215 | 200 | 0.0046808 | 0.13507 | 0.05 |
| 133 | step | torso.waist.off_center | 164, 188, 202, 213 | 188 | -2.6144e-05 | 0.085181 | 0.05 |
| 134 | change | upper.buckle.span_z | 208–230 | 215 | 0.15838 | 0.13387 | 0.02 |
| 135 | change | upper.collar.intersects.tunic | 171–187 | 171 | 0 | 1 | 0.5 |
| 136 | new risk | upper.collar.intersects.tunic | 171–187 | 171 | 0 | 1 | 0.5 |
| 137 | step | upper.collar.intersects.tunic | 171, 188 | 171 | 0 | 1 | 0.5 |
| 138 | change | upper.cuff.L.intersects.strap.front | 188–204 | 188 | 0 | 1 | 0.5 |
| 139 | new risk | upper.cuff.L.intersects.strap.front | 188–204 | 188 | 0 | 1 | 0.5 |
| 140 | step | upper.cuff.L.intersects.strap.front | 188, 205 | 188 | 0 | 1 | 0.5 |
| 141 | change | upper.eye.L.center_x | 177–181, 187–219, 255–256 | 189 | 0.56511 | 0.62888 | 0.04 |
| 142 | step | upper.eye.L.center_y | 172, 203 | 203 | 0.00027516 | 0.060625 | 0.04 |
| 143 | change | upper.eye.L.center_y | 189–190, 203–220, 244–246 | 246 | 0.7706 | 0.82876 | 0.04 |
| 144 | reversal | upper.eye.L.center_y | 248 | 248 | 0.0090457 | -0.041343 | 0.04 |
| 145 | change | upper.eye.L.max_edge | 203–246 | 203 | 0.045213 | 0.079579 | 0.015 |
| 146 | step | upper.eye.L.max_edge | 203, 247 | 203 | 1.1638e-05 | 0.031647 | 0.015 |
| 147 | change | upper.eye.L.span_x | 203–246 | 205 | 0.44156 | 0.59244 | 0.052987 |
| 148 | step | upper.eye.L.span_x | 203, 247 | 203 | -1.5423e-05 | 0.13304 | 0.052999 |
| 149 | change | upper.eye.L.span_y | 163–171, 200–251 | 169 | 0.50707 | 0.091763 | 0.060848 |
| 150 | step | upper.eye.L.span_y | 163–164, 172, 200, 203, 251–252 | 172 | -2.6834e-08 | 0.46926 | 0.060848 |
| 151 | reversal | upper.eye.L.span_y | 247–248 | 248 | 0.14033 | -0.11595 | 0.035371 |
| 152 | change | upper.eye.L.span_z | 200–246 | 203 | 0.21859 | 0.28933 | 0.026231 |
| 153 | step | upper.eye.L.span_z | 203, 247 | 203 | 0.0001713 | 0.04147 | 0.026231 |
| 154 | change | upper.eye.R.center_x | 169, 174–204, 213–219, 255–256 | 188 | -0.64844 | -0.53379 | 0.04 |
| 155 | step | upper.eye.R.center_y | 172, 203 | 203 | 0.00027331 | 0.060677 | 0.04 |
| 156 | change | upper.eye.R.center_y | 189–190, 203–220, 244–246 | 246 | 0.77047 | 0.82865 | 0.04 |
| 157 | reversal | upper.eye.R.center_y | 248 | 248 | 0.0088472 | -0.041343 | 0.04 |
| 158 | change | upper.eye.R.max_edge | 203–246 | 203 | 0.047029 | 0.079655 | 0.015 |
| 159 | step | upper.eye.R.max_edge | 203, 247 | 203 | -8.3487e-06 | 0.031767 | 0.015 |
| 160 | change | upper.eye.R.span_x | 203–246 | 205 | 0.44186 | 0.5923 | 0.053023 |
| 161 | step | upper.eye.R.span_x | 203, 247 | 203 | -3.2441e-05 | 0.134 | 0.05304 |
| 162 | change | upper.eye.R.span_y | 163–171, 188–190, 200–251 | 250 | 0.51251 | 0.093842 | 0.061501 |
| 163 | step | upper.eye.R.span_y | 163–164, 172, 200, 203, 251–252 | 172 | -4.9141e-05 | 0.47243 | 0.060939 |
| 164 | reversal | upper.eye.R.span_y | 247–248 | 248 | 0.14427 | -0.11484 | 0.036253 |
| 165 | step | upper.eye.R.span_z | 203, 247 | 203 | -0.00019051 | 0.04185 | 0.03119 |
| 166 | change | upper.eye.R.span_z | 219–246 | 242 | 0.23798 | 0.28946 | 0.028557 |
| 167 | change | upper.satchel.intersects.tunic | 163–171, 187–229 | 163 | 0 | 1 | 0.5 |
| 168 | step | upper.satchel.intersects.tunic | 163, 172, 187, 230 | 163 | 0 | 1 | 0.5 |
| 169 | change | upper.scarf.high.center_z | 169–173, 176–181, 184–187, 190–196, 199–202, 205–212, 214–217, 220–226, 229–232, 236–240 | 208 | 0.089302 | 0.25594 | 0.04 |
| 170 | step | upper.scarf.high.center_z | 174–175, 189–191, 196–198, 204–206, 211–214, 219–221, 227 | 212 | 0.00037804 | -0.051754 | 0.04 |
| 171 | change | upper.scarf.high.intersects.hood | 206–212 | 206 | 0 | 1 | 0.5 |
| 172 | new risk | upper.scarf.high.intersects.hood | 206–212 | 206 | 0 | 1 | 0.5 |
| 173 | step | upper.scarf.high.intersects.hood | 206, 213 | 206 | 0 | 1 | 0.5 |
| 174 | change | upper.scarf.high.span_x | 178–179, 192–195, 207–211, 222–225 | 209 | 0.18517 | 0.24226 | 0.02222 |
| 175 | step | upper.scarf.high.span_x | 192, 207, 212 | 207 | -6.0861e-05 | 0.024075 | 0.022243 |
| 176 | change | upper.scarf.high.span_z | 170–174, 176–182, 185–189, 191–197, 199–204, 206, 209–213, 215–219, 221–227, 230–233, 237–241 | 201 | 0.57698 | 0.8064 | 0.069237 |
| 177 | step | upper.scarf.high.span_z | 170, 174–176, 183–185, 189–191, 198–200, 204–205, 214–215, 219–221, 228–229 | 214 | -0.00048657 | 0.14617 | 0.070088 |
| 178 | change | upper.scarf.low.center_z | 172–175, 178–183, 187–190, 193–198, 202–204, 208–214, 217–219, 223–228 | 211 | 0.078193 | 0.19661 | 0.04 |
| 179 | step | upper.scarf.low.span_x | 173, 188, 203, 218 | 218 | -0.00010772 | 0.02469 | 0.02 |
| 180 | change | upper.scarf.low.span_x | 189–190, 204–205, 219–220 | 219 | 0.16004 | 0.19049 | 0.02 |
| 181 | change | upper.scarf.low.span_z | 173–175, 188–191, 194–197, 203–205, 208–212, 218–220, 224–226 | 189 | 0.43743 | 0.55477 | 0.052492 |
| 182 | step | upper.scarf.low.span_z | 173, 188, 203, 218 | 188 | -2.3994e-05 | 0.063926 | 0.052494 |
| 183 | change | upper.sheath.intersects.tunic | 173–176, 180–186 | 173 | 0 | 1 | 0.5 |
| 184 | step | upper.sheath.intersects.tunic | 173, 177, 180, 187 | 173 | 0 | 1 | 0.5 |
| 185 | change | upper.strap.front.center_x | 188–201, 213–216 | 200 | 0.13579 | 0.074815 | 0.04 |
| 186 | step | upper.strap.front.center_x | 188 | 188 | -0.00030406 | -0.053019 | 0.04 |
| 187 | change | upper.strap.front.center_y | 170 | 170 | 0.47823 | 0.52056 | 0.04 |
| 188 | change | upper.strap.front.intersects.buckle | 172–174, 204–211 | 172 | 1 | 0 | 0.5 |
| 189 | step | upper.strap.front.intersects.buckle | 172, 175, 204, 212 | 172 | 0 | -1 | 0.5 |
| 190 | change | upper.strap.front.max_edge | 171–186, 188–201, 204–211, 213–216 | 174 | 0.034117 | 0.069942 | 0.015 |
| 191 | step | upper.strap.front.max_edge | 172, 187 | 172 | 2.0512e-07 | 0.018148 | 0.015 |
| 192 | change | upper.strap.front.span_y | 164–170, 188–202, 213–216 | 200 | 1.2978 | 1.0321 | 0.15573 |
| 193 | step | upper.strap.front.span_y | 188 | 188 | -0.00030302 | -0.21972 | 0.15622 |
| 194 | change | upper.strap.front.span_z | 163–170, 188–202, 213–215 | 166 | 0.82916 | 0.98073 | 0.099499 |
| 195 | step | upper.strap.front.span_z | 163 | 163 | 0.0030967 | 0.1108 | 0.098405 |
