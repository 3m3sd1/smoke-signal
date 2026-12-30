# Whole-body comparison

Frames 61–95 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-060-quiet.blend

Candidate ..\..\route\attention-quiet-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 61–68 | 65 | 0.30216 | 0.478 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 68 | 68 | 5.7024e-06 | -0.079254 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 61–66, 73–76 | 64 | 157.6 | 137.58 | 15 |
| 4 | change | arm.L.elbow_z | 61–68, 70–76 | 65 | 2.1161 | 2.4255 | 0.05 |
| 5 | step | arm.L.elbow_z | 67–69 | 68 | 0.0039504 | -0.13331 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 61–67 | 64 | 5.9605e-08 | 0.14456 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 68 | 68 | -1.1875e-07 | -0.062393 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 61–66 | 61 | 0.21867 | 0.25432 | 0.034987 |
| 9 | change | arm.L.wrist_z | 61–68, 70–72 | 65 | 1.9077 | 2.7345 | 0.05 |
| 10 | step | arm.L.wrist_z | 67 | 67 | 0.0044564 | -0.17895 | 0.05 |
| 11 | reversal | arm.L.wrist_z | 68–70 | 68 | 0.0051392 | -0.35249 | 0.05 |
| 12 | change | arm.R.elbow_z | 71–76 | 74 | 2.019 | 1.964 | 0.05 |
| 13 | change | arm.R.wrist_z | 71–76 | 74 | 1.7583 | 1.7033 | 0.05 |
| 14 | change | boot.L.sole.ground_z | 63–65, 68–80 | 73 | 8.8673e-07 | -0.054999 | 0.015 |
| 15 | new risk | boot.L.sole.ground_z | 68–80 | 72 | -7.3358e-09 | -0.055 | 0.015 |
| 16 | step | boot.L.sole.ground_z | 68–69 | 68 | -4.1723e-07 | -0.018677 | 0.015 |
| 17 | change | boot.L.sole.top_z | 63–65, 68–80 | 73 | 0.078444 | 0.023444 | 0.015 |
| 18 | step | boot.L.sole.top_z | 68–69 | 68 | -4.0788e-07 | -0.018677 | 0.015 |
| 19 | change | boot.R.sole.ground_z | 63–65, 68–80 | 73 | 7.9839e-07 | -0.054999 | 0.015 |
| 20 | new risk | boot.R.sole.ground_z | 68–80 | 74 | 1.4274e-07 | -0.055 | 0.015 |
| 21 | step | boot.R.sole.ground_z | 68–69 | 68 | 3.5763e-07 | -0.018677 | 0.015 |
| 22 | change | boot.R.sole.top_z | 63–65, 68–80 | 73 | 0.078444 | 0.023444 | 0.015 |
| 23 | step | boot.R.sole.top_z | 68–69 | 68 | 3.249e-07 | -0.018677 | 0.015 |
| 24 | change | rig.Elbow.L.turn_deg | 63, 67–70 | 68 | 0.29894 | 46.037 | 15 |
| 25 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 63, 67–70 | 68 | 8.9681 | 1381.1 | 450 |
| 26 | step | rig.Elbow.L.turn_deg | 67–68, 70 | 68 | 0.040521 | 21.835 | 15 |
| 27 | new risk | rig.Elbow.L.turn_deg | 68–69 | 68 | 0.29894 | 46.037 | 35 |
| 28 | change | rig.Hand.L.turn_deg | 63, 67–70 | 68 | 0.29499 | 51.073 | 15 |
| 29 | angular speed (deg/s) | rig.Hand.L.turn_deg | 63, 67–70 | 68 | 8.8497 | 1532.2 | 450 |
| 30 | new risk | rig.Hand.L.turn_deg | 67–69 | 68 | 0.29499 | 51.073 | 35 |
| 31 | step | rig.Hand.L.turn_deg | 67, 70 | 67 | 0.043846 | 31.885 | 15 |
| 32 | change | rig.Shoulder.L.socket | 61–68 | 64 | 5.9605e-08 | 0.14456 | 0.05 |
| 33 | step | rig.Shoulder.L.socket | 68 | 68 | -1.1875e-07 | -0.062393 | 0.05 |
| 34 | change | rig.Shoulder.L.turn_deg | 68 | 68 | 0.24571 | 18.037 | 15 |
| 35 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 68 | 68 | 7.3713 | 541.11 | 450 |
| 36 | change | upper.collar.intersects.tunic | 61–67 | 61 | 0 | 1 | 0.5 |
| 37 | new risk | upper.collar.intersects.tunic | 61–67 | 61 | 0 | 1 | 0.5 |
| 38 | step | upper.collar.intersects.tunic | 68 | 68 | 0 | -1 | 0.5 |
| 39 | change | upper.eye.L.span_y | 67–71 | 69 | 0.50682 | 0.093374 | 0.060818 |
| 40 | step | upper.eye.L.span_y | 67–72 | 67 | 3.9082e-05 | -0.13923 | 0.060803 |
| 41 | change | upper.eye.R.center_x | 68–69 | 68 | -0.56045 | -0.60645 | 0.04 |
| 42 | change | upper.eye.R.span_y | 67–71 | 69 | 0.50992 | 0.093391 | 0.06119 |
| 43 | step | upper.eye.R.span_y | 67–72 | 71 | 4.7979e-05 | 0.13981 | 0.061193 |
| 44 | change | upper.scarf.high.intersects.hood | 61–67 | 61 | 0 | 1 | 0.5 |
| 45 | new risk | upper.scarf.high.intersects.hood | 61–67 | 61 | 0 | 1 | 0.5 |
| 46 | step | upper.scarf.high.intersects.hood | 68 | 68 | 0 | -1 | 0.5 |
