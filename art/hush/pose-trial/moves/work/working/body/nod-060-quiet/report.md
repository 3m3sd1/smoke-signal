# Whole-body comparison

Frames 61–298 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\nod-060.blend

Candidate ..\..\route\nod-060-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 270–298 | 298 | 0.38279 | 0.30228 | 0.05 |
| 2 | change | arm.L.elbow_z | 108–143, 176–233, 250–298 | 298 | 1.8657 | 2.0978 | 0.05 |
| 3 | change | arm.L.shoulder_offset | 188–226, 261–298 | 298 | 0.12446 | 5.9605e-08 | 0.055 |
| 4 | change | arm.L.wrist_z | 107–143, 175–236, 245–298 | 298 | 1.6159 | 1.8807 | 0.05 |
| 5 | change | arm.R.armhole_elbow_span | 268–298 | 298 | 0.39111 | 0.2983 | 0.05 |
| 6 | change | arm.R.elbow_z | 114–143, 184–233, 254–298 | 298 | 1.8589 | 2.0789 | 0.05 |
| 7 | change | arm.R.shoulder_offset | 191–229, 264–298 | 298 | 0.12446 | 1.1921e-07 | 0.055 |
| 8 | change | arm.R.wrist_z | 113–143, 184–233, 253–298 | 298 | 1.5792 | 1.8285 | 0.05 |
| 9 | change | hips.hem.drop.front | 274–280, 292–298 | 298 | 0.47573 | 0.51831 | 0.04 |
| 10 | change | hips.hem.drop.left_front | 261–298 | 275 | 0.45469 | 0.51496 | 0.04 |
| 11 | change | hips.hem.drop.right_front | 184–195, 270–298 | 298 | 0.44906 | 0.51089 | 0.04 |
| 12 | change | hips.hem.off_center | 262–298 | 298 | 0.098321 | 0.027416 | 0.05 |
| 13 | change | hips.tunic.off_center | 272–298 | 298 | 0.074622 | 0.01812 | 0.05 |
| 14 | change | leg.L.calf.min_radius | 294–298 | 298 | 0.23333 | 0.2674 | 0.032666 |
| 15 | change | leg.R.calf.min_radius | 271–279 | 275 | 0.2319 | 0.26678 | 0.032466 |
| 16 | change | rig.Hem.L.socket | 191–199, 260–298 | 292 | 0.12354 | 0.033921 | 0.05 |
| 17 | change | rig.Hem.R.socket | 186–222, 262–298 | 296 | 0.12613 | 0.042177 | 0.05 |
| 18 | change | rig.Neck.socket | 96–138, 162–298 | 280 | 0.40291 | 1.8626e-09 | 0.05 |
| 19 | change | rig.Pelvis.socket | 265–298 | 297 | 0.094219 | 0.019219 | 0.05 |
| 20 | change | rig.Shoulder.L.socket | 187–227, 260–298 | 298 | 0.12446 | 5.9605e-08 | 0.05 |
| 21 | change | rig.Shoulder.R.socket | 190–230, 263–298 | 298 | 0.12446 | 1.1921e-07 | 0.05 |
| 22 | change | torso.pelvis_to_neck | 176–219, 254–298 | 279 | 1.5625 | 1.27 | 0.15625 |
| 23 | change | upper.eye.L.center_x | 71–86, 187–219 | 188 | 0.62446 | 0.56478 | 0.04 |
| 24 | change | upper.eye.L.span_y | 70–130, 132–244, 247–298 | 125 | 0.088591 | 0.50664 | 0.02 |
| 25 | reversal | upper.eye.L.span_y | 127–129, 247–248 | 128 | 0.012357 | -0.19986 | 0.02 |
| 26 | step | upper.eye.L.span_y | 131–134, 243–245, 249–250 | 244 | -0.01215 | -0.19891 | 0.02215 |
| 27 | change | upper.eye.R.center_x | 71–86, 186–219 | 188 | -0.57112 | -0.64844 | 0.04 |
| 28 | change | upper.eye.R.span_y | 70–245, 247–298 | 265 | 0.093876 | 0.51389 | 0.02 |
| 29 | reversal | upper.eye.R.span_y | 127–129, 247–248 | 128 | 0.014235 | -0.20138 | 0.02 |
| 30 | step | upper.eye.R.span_y | 131–134, 243–245, 249–250 | 244 | -0.012382 | -0.20169 | 0.022382 |
| 31 | change | upper.satchel.intersects.tunic | 269–298 | 269 | 1 | 0 | 0.5 |
| 32 | change | upper.scarf.high.center_x | 184–224, 261–298 | 298 | -0.070011 | 0.00087152 | 0.04 |
| 33 | change | upper.scarf.high.center_y | 180–227, 263–298 | 201 | 0.71032 | 0.78995 | 0.04 |
| 34 | change | upper.scarf.high.center_z | 177–220 | 188 | 0.14774 | 0.090587 | 0.04 |
| 35 | change | upper.scarf.high.span_z | 176–189, 255–265 | 181 | 0.4984 | 0.57199 | 0.059807 |
| 36 | change | upper.scarf.low.center_x | 188–219, 270–298 | 195 | -0.065342 | -0.021512 | 0.04 |
| 37 | change | upper.scarf.low.center_y | 181–225 | 196 | 0.54767 | 0.61445 | 0.04 |
