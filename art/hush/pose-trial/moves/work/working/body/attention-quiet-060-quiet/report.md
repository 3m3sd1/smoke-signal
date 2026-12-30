# Whole-body comparison

Frames 61–95 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-060.blend

Candidate ..\..\route\attention-quiet-060-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 61–68 | 65 | 0.478 | 0.30216 | 0.05736 |
| 2 | change | arm.L.elbow_angle_deg | 61–66, 73–76 | 64 | 137.58 | 157.6 | 15 |
| 3 | change | arm.L.elbow_z | 61–68, 70–76 | 65 | 2.4255 | 2.1161 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 61–67 | 64 | 0.14456 | 5.9605e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 61–68, 70–72 | 65 | 2.7345 | 1.9077 | 0.05 |
| 6 | reversal | arm.L.wrist_z | 68–70 | 68 | -0.35249 | 0.0051392 | 0.05 |
| 7 | change | arm.R.elbow_z | 71–76 | 74 | 1.964 | 2.019 | 0.05 |
| 8 | change | arm.R.wrist_z | 71–76 | 74 | 1.7033 | 1.7583 | 0.05 |
| 9 | change | boot.L.sole.ground_z | 63–65, 68–80 | 73 | -0.054999 | 8.8673e-07 | 0.015 |
| 10 | change | boot.L.sole.top_z | 63–65, 68–80 | 73 | 0.023444 | 0.078444 | 0.015 |
| 11 | change | boot.R.sole.ground_z | 63–65, 68–80 | 73 | -0.054999 | 7.9839e-07 | 0.015 |
| 12 | change | boot.R.sole.top_z | 63–65, 68–80 | 73 | 0.023444 | 0.078444 | 0.015 |
| 13 | change | rig.Elbow.L.turn_deg | 63, 67–70 | 68 | 46.037 | 0.29894 | 15 |
| 14 | change | rig.Hand.L.turn_deg | 63, 67–70 | 68 | 51.073 | 0.29499 | 15 |
| 15 | change | rig.Shoulder.L.socket | 61–68 | 64 | 0.14456 | 5.9605e-08 | 0.05 |
| 16 | change | rig.Shoulder.L.turn_deg | 68 | 68 | 18.037 | 0.24571 | 15 |
| 17 | change | upper.collar.intersects.tunic | 61–67 | 61 | 1 | 0 | 0.5 |
| 18 | change | upper.eye.L.span_y | 67–71 | 69 | 0.093374 | 0.50682 | 0.02 |
| 19 | change | upper.eye.R.center_x | 68–69 | 68 | -0.60645 | -0.56045 | 0.04 |
| 20 | change | upper.eye.R.span_y | 67–71 | 69 | 0.093391 | 0.50992 | 0.02 |
| 21 | change | upper.scarf.high.intersects.hood | 61–67 | 61 | 1 | 0 | 0.5 |
