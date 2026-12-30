# Whole-body comparison

Frames 61–231 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\wake-060.blend

Candidate ..\..\route\wake-060-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 61–117 | 91 | 0.37446 | 0.30214 | 0.05 |
| 2 | change | arm.L.elbow_z | 61–172, 179–214 | 92 | 1.9624 | 2.196 | 0.05 |
| 3 | change | arm.L.shoulder_offset | 61–123, 183–209 | 92 | 0.12545 | 3.7253e-09 | 0.055 |
| 4 | change | arm.L.wrist_z | 61–172, 178–216 | 92 | 1.7456 | 2.0147 | 0.05 |
| 5 | change | arm.R.armhole_elbow_span | 61–123 | 92 | 0.39859 | 0.29839 | 0.05 |
| 6 | change | arm.R.elbow_z | 61–132, 139–172, 182–217 | 92 | 1.7483 | 1.9654 | 0.05 |
| 7 | change | arm.R.shoulder_offset | 61–126, 186–212 | 92 | 0.12545 | 7.4506e-09 | 0.055 |
| 8 | change | arm.R.wrist_z | 61–172, 180–218 | 92 | 1.4506 | 1.6948 | 0.05 |
| 9 | change | hips.hem.drop.front | 78–108 | 95 | 0.4861 | 0.53132 | 0.04 |
| 10 | change | hips.hem.drop.left_front | 61–116 | 92 | 0.46266 | 0.52647 | 0.04 |
| 11 | change | hips.hem.drop.right_front | 61–112 | 61 | 0.4396 | 0.49167 | 0.04 |
| 12 | change | hips.hem.off_center | 61–117 | 99 | 0.097445 | 0.025576 | 0.05 |
| 13 | change | hips.tunic.off_center | 61–111 | 84 | 0.068936 | 0.011719 | 0.05 |
| 14 | change | leg.L.calf.min_radius | 61–62 | 61 | 0.23148 | 0.26445 | 0.032408 |
| 15 | change | leg.R.calf.min_radius | 84–112 | 105 | 0.22056 | 0.25886 | 0.030878 |
| 16 | change | rig.Hem.L.socket | 61–79, 99–116 | 66 | 0.13413 | 0.051801 | 0.05 |
| 17 | change | rig.Hem.R.socket | 61–119 | 65 | 0.13923 | 0.048191 | 0.05 |
| 18 | change | rig.Neck.socket | 61–176 | 69 | 0.4031 | 7.4506e-09 | 0.05 |
| 19 | change | rig.Pelvis.socket | 61–117 | 81 | 0.093481 | 0.018481 | 0.05 |
| 20 | change | rig.Shoulder.L.socket | 61–124, 182–210 | 92 | 0.12545 | 3.7253e-09 | 0.05 |
| 21 | change | rig.Shoulder.R.socket | 61–127, 185–213 | 92 | 0.12545 | 7.4506e-09 | 0.05 |
| 22 | change | torso.pelvis_to_neck | 61–113 | 68 | 1.5679 | 1.2699 | 0.15679 |
| 23 | change | upper.collar.intersects.hood | 64–79, 174–183 | 64 | 0 | 1 | 0.5 |
| 24 | change | upper.collar.intersects.tunic | 182–210 | 182 | 1 | 0 | 0.5 |
| 25 | change | upper.eye.L.center_x | 69–102, 187–219 | 188 | 0.61867 | 0.56478 | 0.04 |
| 26 | change | upper.eye.L.span_y | 61–129, 131–209 | 169 | 0.093255 | 0.50707 | 0.02 |
| 27 | step | upper.eye.L.span_y | 127–129, 134 | 128 | -0.01708 | -0.19986 | 0.02708 |
| 28 | reversal | upper.eye.L.span_y | 131–133 | 132 | -0.0064159 | 0.1408 | 0.02 |
| 29 | change | upper.eye.L.span_z | 188 | 188 | 0.24619 | 0.21609 | 0.029543 |
| 30 | change | upper.eye.R.center_x | 68–104, 147–164, 187–219 | 92 | -0.59629 | -0.51732 | 0.04 |
| 31 | change | upper.eye.R.span_y | 61–129, 131–209 | 141 | 0.093809 | 0.51326 | 0.02 |
| 32 | step | upper.eye.R.span_y | 127–129, 134 | 128 | -0.017083 | -0.20138 | 0.027083 |
| 33 | reversal | upper.eye.R.span_y | 131–133 | 132 | -0.0063708 | 0.14417 | 0.02 |
| 34 | change | upper.satchel.intersects.tunic | 61–86 | 61 | 1 | 0 | 0.5 |
| 35 | change | upper.scarf.high.center_x | 61–118 | 103 | -0.072244 | -0.00072756 | 0.04 |
| 36 | change | upper.scarf.high.center_y | 61–118 | 106 | 0.72963 | 0.79041 | 0.04 |
| 37 | change | upper.scarf.low.center_x | 61–109 | 103 | -0.066734 | -0.022543 | 0.04 |
