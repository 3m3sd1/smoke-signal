# Whole-body comparison

Frames 160–194 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-159-quiet.blend

Candidate ..\..\route\attention-quiet-159.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 160–167 | 164 | 0.3025 | 0.47798 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 167 | 167 | -1.0173e-05 | -0.079173 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 160–165 | 164 | 157.35 | 137.5 | 15 |
| 4 | change | arm.L.elbow_z | 160–167, 169–175 | 163 | 2.0363 | 2.326 | 0.05 |
| 5 | step | arm.L.elbow_z | 166–168 | 167 | -0.0037677 | -0.13202 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 160–166 | 161 | 1.1944e-07 | 0.14454 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 167 | 167 | 4.6386e-10 | -0.062395 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 160–164 | 160 | 0.21859 | 0.25432 | 0.034974 |
| 9 | change | arm.L.wrist_z | 160–167, 169–171 | 164 | 1.7976 | 2.6098 | 0.05 |
| 10 | step | arm.L.wrist_z | 166–169 | 167 | -0.0048014 | -0.35868 | 0.05 |
| 11 | change | arm.R.elbow_z | 170–175 | 172 | 2.1149 | 2.0599 | 0.05 |
| 12 | change | arm.R.wrist_z | 170–175 | 171 | 1.8765 | 1.8215 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 162–164, 167–179 | 172 | 1.1848e-06 | -0.054999 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 167–179 | 173 | 4.695e-07 | -0.054999 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 167–168 | 167 | 4.4267e-13 | -0.018677 | 0.015 |
| 16 | change | boot.L.sole.top_z | 162–164, 167–179 | 172 | 0.078444 | 0.023444 | 0.015 |
| 17 | step | boot.L.sole.top_z | 167–168 | 167 | 9.3516e-09 | -0.018677 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 162–164, 167–179 | 172 | 2.6195e-07 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 167–179 | 172 | 2.6195e-07 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 167–168 | 167 | -1.1921e-07 | -0.018677 | 0.015 |
| 21 | change | boot.R.sole.top_z | 162–164, 167–179 | 172 | 0.078443 | 0.023443 | 0.015 |
| 22 | step | boot.R.sole.top_z | 167–168 | 167 | -1.3791e-07 | -0.018677 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 162, 166–169 | 167 | 0.40484 | 46.448 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 162, 166–169 | 167 | 12.145 | 1393.4 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 166–167, 169 | 169 | -0.071521 | -21.876 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 167–168 | 167 | 0.40484 | 46.448 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 162, 166–169 | 167 | 0.4907 | 51.433 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 162, 166–169 | 167 | 14.721 | 1543 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 166–168 | 167 | 0.4907 | 51.433 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 166, 169 | 166 | -0.012848 | 31.99 | 15 |
| 31 | change | rig.Shoulder.L.socket | 160–167 | 161 | 1.1944e-07 | 0.14454 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 167 | 167 | 4.6386e-10 | -0.062395 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 167 | 167 | 0.49475 | 18.214 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 167 | 167 | 14.843 | 546.41 | 450 |
| 35 | change | upper.collar.intersects.tunic | 160–166 | 160 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 160–166 | 160 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 167 | 167 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.L.span_y | 166–170 | 168 | 0.50707 | 0.093377 | 0.060848 |
| 39 | step | upper.eye.L.span_y | 166–171 | 167 | 7.2101e-08 | -0.1396 | 0.060848 |
| 40 | change | upper.eye.R.span_y | 166–170 | 168 | 0.50815 | 0.093377 | 0.060977 |
| 41 | step | upper.eye.R.span_y | 166–171 | 167 | -0.00022356 | -0.1396 | 0.061027 |
| 42 | change | upper.scarf.high.center_z | 163–167, 170–172, 175–179, 182–184, 187–189 | 177 | 0.10491 | 0.25472 | 0.04 |
| 43 | step | upper.scarf.high.center_z | 163–164, 167–170, 173–176, 179–182, 186 | 181 | -0.0019591 | -0.06472 | 0.04 |
| 44 | change | upper.scarf.high.intersects.hood | 160–167 | 160 | 0 | 1 | 0.5 |
| 45 | new risk | upper.scarf.high.intersects.hood | 160–167 | 160 | 0 | 1 | 0.5 |
| 46 | step | upper.scarf.high.intersects.hood | 168 | 168 | 0 | -1 | 0.5 |
| 47 | change | upper.scarf.high.span_x | 164–167, 176–179 | 177 | 0.18655 | 0.24004 | 0.022386 |
| 48 | step | upper.scarf.high.span_x | 164–165, 168, 176, 180 | 176 | 5.3047e-05 | 0.030072 | 0.022382 |
| 49 | step | upper.scarf.high.span_z | 163, 169–171, 174–175, 181–183, 186–187 | 182 | 0.0035127 | 0.17319 | 0.069061 |
| 50 | change | upper.scarf.high.span_z | 164, 166–168, 170–174, 178–185, 188–189 | 172 | 0.55111 | 0.77926 | 0.066134 |
| 51 | change | upper.scarf.low.center_z | 165–169, 172–174, 177–181, 184–186 | 167 | 0.084014 | 0.19116 | 0.04 |
| 52 | step | upper.scarf.low.center_z | 165, 170–171, 176–177, 182–183 | 165 | 0.00064519 | 0.045124 | 0.04 |
| 53 | step | upper.scarf.low.span_x | 173 | 173 | -0.00016212 | 0.028665 | 0.02 |
| 54 | change | upper.scarf.low.span_x | 174–175 | 174 | 0.16105 | 0.19024 | 0.02 |
| 55 | change | upper.scarf.low.span_z | 166–168, 173–175, 178–180, 185–186 | 179 | 0.44018 | 0.52583 | 0.052822 |
| 56 | step | upper.scarf.low.span_z | 173, 185 | 173 | 0.00014835 | 0.072684 | 0.053112 |
