# Whole-body comparison

Frames 61–231 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\wake-060-quiet.blend

Candidate ..\..\route\wake-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 61–117 | 91 | 0.30214 | 0.37446 | 0.05 |
| 2 | change | arm.L.elbow_z | 61–172, 179–214 | 92 | 2.196 | 1.9624 | 0.05 |
| 3 | change | arm.L.shoulder_offset | 61–123, 183–209 | 92 | 3.7253e-09 | 0.12545 | 0.055 |
| 4 | change | arm.L.wrist_z | 61–172, 178–216 | 92 | 2.0147 | 1.7456 | 0.05 |
| 5 | change | arm.R.armhole_elbow_span | 61–123 | 92 | 0.29839 | 0.39859 | 0.05 |
| 6 | change | arm.R.elbow_z | 61–132, 139–172, 182–217 | 92 | 1.9654 | 1.7483 | 0.05 |
| 7 | change | arm.R.shoulder_offset | 61–126, 186–212 | 92 | 7.4506e-09 | 0.12545 | 0.055 |
| 8 | change | arm.R.wrist_z | 61–172, 180–218 | 92 | 1.6948 | 1.4506 | 0.05 |
| 9 | change | hips.hem.drop.front | 78–108 | 95 | 0.53132 | 0.4861 | 0.04 |
| 10 | change | hips.hem.drop.left_front | 61–116 | 92 | 0.52647 | 0.46266 | 0.04 |
| 11 | change | hips.hem.drop.right_front | 61–112 | 61 | 0.49167 | 0.4396 | 0.04 |
| 12 | change | hips.hem.off_center | 61–117 | 99 | 0.025576 | 0.097445 | 0.05 |
| 13 | change | hips.tunic.off_center | 61–111 | 84 | 0.011719 | 0.068936 | 0.05 |
| 14 | change | leg.R.calf.min_radius | 90–108 | 105 | 0.25886 | 0.22056 | 0.036241 |
| 15 | change | rig.Hem.L.socket | 61–79, 99–116 | 66 | 0.051801 | 0.13413 | 0.05 |
| 16 | change | rig.Hem.R.socket | 61–119 | 65 | 0.048191 | 0.13923 | 0.05 |
| 17 | change | rig.Neck.socket | 61–176 | 69 | 7.4506e-09 | 0.4031 | 0.05 |
| 18 | change | rig.Pelvis.socket | 61–117 | 81 | 0.018481 | 0.093481 | 0.05 |
| 19 | change | rig.Shoulder.L.socket | 61–124, 182–210 | 92 | 3.7253e-09 | 0.12545 | 0.05 |
| 20 | change | rig.Shoulder.R.socket | 61–127, 185–213 | 92 | 7.4506e-09 | 0.12545 | 0.05 |
| 21 | change | torso.pelvis_to_neck | 61–113 | 68 | 1.2699 | 1.5679 | 0.12699 |
| 22 | change | upper.collar.intersects.hood | 64–79, 174–183 | 64 | 1 | 0 | 0.5 |
| 23 | step | upper.collar.intersects.hood | 64, 80, 174, 184 | 64 | 0 | -1 | 0.5 |
| 24 | change | upper.collar.intersects.tunic | 182–210 | 182 | 0 | 1 | 0.5 |
| 25 | new risk | upper.collar.intersects.tunic | 182–210 | 182 | 0 | 1 | 0.5 |
| 26 | step | upper.collar.intersects.tunic | 182, 211 | 182 | 0 | 1 | 0.5 |
| 27 | change | upper.eye.L.center_x | 69–102, 187–219 | 188 | 0.56478 | 0.61867 | 0.04 |
| 28 | change | upper.eye.L.span_y | 61–129, 131–209 | 169 | 0.50707 | 0.093255 | 0.060848 |
| 29 | reversal | upper.eye.L.span_y | 131–132 | 132 | 0.1408 | -0.0064159 | 0.035489 |
| 30 | step | upper.eye.L.span_y | 203–204, 207–210 | 203 | 2.7793e-07 | -0.10719 | 0.060848 |
| 31 | change | upper.eye.L.span_z | 187–191, 204–207 | 188 | 0.21609 | 0.24619 | 0.025931 |
| 32 | change | upper.eye.R.center_x | 68–104, 147–164, 187–219 | 92 | -0.51732 | -0.59629 | 0.04 |
| 33 | change | upper.eye.R.span_y | 61–129, 131–209 | 141 | 0.51326 | 0.093809 | 0.061591 |
| 34 | reversal | upper.eye.R.span_y | 131–132 | 132 | 0.14417 | -0.0063708 | 0.036229 |
| 35 | step | upper.eye.R.span_y | 203–204, 207–210 | 203 | 1.3153e-05 | -0.10755 | 0.061031 |
| 36 | change | upper.eye.R.span_z | 70–97 | 70 | 0.2192 | 0.24774 | 0.026304 |
| 37 | change | upper.satchel.intersects.tunic | 61–86 | 61 | 0 | 1 | 0.5 |
| 38 | step | upper.satchel.intersects.tunic | 87 | 87 | 0 | -1 | 0.5 |
| 39 | change | upper.scarf.high.center_x | 61–118 | 103 | -0.00072756 | -0.072244 | 0.04 |
| 40 | change | upper.scarf.high.center_y | 61–118 | 106 | 0.79041 | 0.72963 | 0.04 |
| 41 | change | upper.scarf.low.center_x | 61–109 | 103 | -0.022543 | -0.066734 | 0.04 |
