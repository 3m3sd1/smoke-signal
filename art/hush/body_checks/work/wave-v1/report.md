# Whole-body comparison

Frames 1–298 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\..\arm-rebuild\fit6\pump172\settle\lower\Motion.blend

Candidate ..\..\..\arm-rebuild\fit6\pump172\settle\lower\Wave.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.cuff_glove_radial_offset | 1–16, 21–136, 262–298 | 29 | 0.09385 | 0.013503 | 0.035 |
| 2 | change | arm.L.elbow_angle_deg | 1–134, 256–298 | 101 | 152.51 | 107.64 | 15 |
| 3 | change | arm.L.elbow_z | 1–136, 259–298 | 93 | 2.4958 | 2.2312 | 0.05 |
| 4 | change | arm.L.glove_length | 12–16, 21–27, 33–48, 269 | 36 | 0.85282 | 0.75681 | 0.085282 |
| 5 | change | arm.L.wrist_angle_deg | 1–135, 265–298 | 36 | 44.859 | 5.4062 | 18 |
| 6 | change | arm.L.wrist_z | 1–135, 140, 256–258, 265–298 | 93 | 2.7262 | 2.5142 | 0.05 |
| 7 | shared risk | upper.collar.intersects.tunic | 1–298 | 1 | 1 | 1 | 0.5 |
| 8 | shared risk | upper.grip.intersects.hood | 181–247 | 181 | 1 | 1 | 0.5 |
| 9 | shared risk | upper.guard.intersects.hood | 182–189, 235–245 | 182 | 1 | 1 | 0.5 |
| 10 | shared risk | upper.hand.L.intersects.tunic | 149–151 | 149 | 1 | 1 | 0.5 |
| 11 | shared risk | upper.scarf.high.intersects.hood | 1–81, 108–163, 256–298 | 1 | 1 | 1 | 0.5 |
| 12 | shared risk | upper.tip.intersects.hood | 185–188, 204–244 | 185 | 1 | 1 | 0.5 |
