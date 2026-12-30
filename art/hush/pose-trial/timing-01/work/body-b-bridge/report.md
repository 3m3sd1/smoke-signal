# Whole-body comparison

Frames 120–162 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\..\v6\context\bridge-context.blend

Candidate ..\..\bridge-context.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.elbow_z | 130–134, 149–152 | 133 | 2.1755 | 2.1145 | 0.05 |
| 2 | change | arm.L.wrist_z | 124–138, 145–155 | 133 | 2.0316 | 1.8544 | 0.05 |
| 3 | step | arm.L.wrist_z | 136–137 | 136 | 0.021231 | 0.05955 | 0.05 |
| 4 | shared risk | upper.collar.intersects.tunic | 120–162 | 120 | 1 | 1 | 0.5 |
| 5 | reversal | upper.eye.L.center_y | 128 | 128 | -0.015049 | 0.028868 | 0.04 |
| 6 | change | upper.eye.L.center_y | 129–131 | 129 | 0.77407 | 0.82478 | 0.04 |
| 7 | change | upper.eye.L.span_x | 128–132 | 130 | 0.50089 | 0.3849 | 0.060107 |
| 8 | reversal | upper.eye.L.span_x | 128 | 128 | 0.023449 | -0.066862 | 0.058109 |
| 9 | change | upper.eye.L.span_y | 125–133 | 130 | 0.055027 | 0.35612 | 0.02 |
| 10 | reversal | upper.eye.L.span_y | 125–129 | 128 | -0.112 | 0.18177 | 0.026549 |
| 11 | change | upper.eye.L.span_z | 128–132 | 130 | 0.2686 | 0.20822 | 0.032232 |
| 12 | reversal | upper.eye.L.span_z | 128 | 128 | 0.0095532 | -0.035127 | 0.031207 |
| 13 | reversal | upper.eye.R.center_y | 128 | 128 | -0.015026 | 0.028868 | 0.04 |
| 14 | change | upper.eye.R.center_y | 129–131 | 129 | 0.77407 | 0.82478 | 0.04 |
| 15 | change | upper.eye.R.span_x | 128–132 | 130 | 0.50089 | 0.3849 | 0.060107 |
| 16 | reversal | upper.eye.R.span_x | 128 | 128 | 0.02372 | -0.066862 | 0.058102 |
| 17 | change | upper.eye.R.span_y | 125–133 | 130 | 0.055021 | 0.35612 | 0.02 |
| 18 | reversal | upper.eye.R.span_y | 125–129 | 128 | -0.11215 | 0.18177 | 0.026568 |
| 19 | change | upper.eye.R.span_z | 128–132 | 130 | 0.2686 | 0.20823 | 0.032232 |
| 20 | reversal | upper.eye.R.span_z | 128 | 128 | 0.0096649 | -0.035127 | 0.031205 |
| 21 | change | upper.scarf.high.center_z | 124–129, 132–135, 138–144, 147–150, 154–156 | 141 | 0.095647 | 0.24546 | 0.04 |
| 22 | step | upper.scarf.high.center_z | 124–125, 129–131, 137–139, 144–147 | 145 | -0.00096932 | -0.052301 | 0.04 |
| 23 | change | upper.scarf.high.intersects.hood | 128–132 | 128 | 0 | 1 | 0.5 |
| 24 | new risk | upper.scarf.high.intersects.hood | 128–132 | 128 | 0 | 1 | 0.5 |
| 25 | step | upper.scarf.high.intersects.hood | 128 | 128 | 0 | 1 | 0.5 |
| 26 | shared risk | upper.scarf.high.intersects.hood | 133–162 | 133 | 1 | 1 | 0.5 |
| 27 | change | upper.scarf.high.span_x | 125–129, 140–143 | 127 | 0.18561 | 0.23757 | 0.022273 |
| 28 | step | upper.scarf.high.span_x | 125–126, 140 | 125 | 0.00014729 | 0.028505 | 0.022234 |
| 29 | change | upper.scarf.high.span_z | 124–130, 132–137, 139, 142–145, 147–152, 155–157 | 134 | 0.57752 | 0.80872 | 0.069302 |
| 30 | step | upper.scarf.high.span_z | 124, 131–133, 137–139, 146–148, 152–153 | 147 | 0.0021776 | 0.14532 | 0.070036 |
| 31 | change | upper.scarf.low.center_z | 126–131, 135–138, 141–146, 150–152 | 144 | 0.080191 | 0.18846 | 0.04 |
| 32 | step | upper.scarf.low.span_x | 136 | 136 | 0.00039173 | 0.022928 | 0.02 |
| 33 | change | upper.scarf.low.span_x | 137–138 | 137 | 0.16158 | 0.18727 | 0.02 |
| 34 | change | upper.scarf.low.span_z | 127–130, 136–138, 142–145, 151–152 | 137 | 0.43869 | 0.547 | 0.052643 |
| 35 | step | upper.scarf.low.span_z | 136 | 136 | 7.3804e-05 | 0.056531 | 0.052641 |
