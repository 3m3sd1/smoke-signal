# Whole-body comparison

Frames 120–162 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\..\v6\context\bridge-context.blend

Candidate ..\..\bridge-context.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.elbow_z | 130–138, 146–152 | 148 | 2.2949 | 2.3827 | 0.05 |
| 2 | change | arm.L.wrist_z | 125–141, 144–155 | 136 | 2.0879 | 1.8674 | 0.05 |
| 3 | step | arm.L.wrist_z | 138–147 | 143 | 0.035862 | 0.085268 | 0.060862 |
| 4 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 141–145 | 143 | 257.79 | 617.38 | 450 |
| 5 | angular speed (deg/s) | rig.Hand.L.turn_deg | 141–147 | 143 | 267.32 | 643.66 | 450 |
| 6 | shared risk | upper.collar.intersects.tunic | 120–162 | 120 | 1 | 1 | 0.5 |
| 7 | reversal | upper.eye.L.center_y | 128 | 128 | -0.015049 | 0.028868 | 0.04 |
| 8 | change | upper.eye.L.center_y | 129–131 | 129 | 0.77407 | 0.82478 | 0.04 |
| 9 | change | upper.eye.L.span_x | 128–132 | 130 | 0.50089 | 0.3849 | 0.060107 |
| 10 | reversal | upper.eye.L.span_x | 128 | 128 | 0.023449 | -0.066862 | 0.058109 |
| 11 | change | upper.eye.L.span_y | 125–133 | 130 | 0.055027 | 0.35612 | 0.02 |
| 12 | reversal | upper.eye.L.span_y | 125–129 | 128 | -0.112 | 0.18177 | 0.026549 |
| 13 | change | upper.eye.L.span_z | 128–132 | 130 | 0.2686 | 0.20822 | 0.032232 |
| 14 | reversal | upper.eye.L.span_z | 128 | 128 | 0.0095532 | -0.035127 | 0.031207 |
| 15 | reversal | upper.eye.R.center_y | 128 | 128 | -0.015026 | 0.028868 | 0.04 |
| 16 | change | upper.eye.R.center_y | 129–131 | 129 | 0.77407 | 0.82478 | 0.04 |
| 17 | change | upper.eye.R.span_x | 128–132 | 130 | 0.50089 | 0.3849 | 0.060107 |
| 18 | reversal | upper.eye.R.span_x | 128 | 128 | 0.02372 | -0.066862 | 0.058102 |
| 19 | change | upper.eye.R.span_y | 125–133 | 130 | 0.055021 | 0.35612 | 0.02 |
| 20 | reversal | upper.eye.R.span_y | 125–129 | 128 | -0.11215 | 0.18177 | 0.026568 |
| 21 | change | upper.eye.R.span_z | 128–132 | 130 | 0.2686 | 0.20823 | 0.032232 |
| 22 | reversal | upper.eye.R.span_z | 128 | 128 | 0.0096649 | -0.035127 | 0.031205 |
| 23 | change | upper.scarf.high.center_z | 124–129, 132–135, 138–144, 147–150, 154–156 | 141 | 0.095647 | 0.24546 | 0.04 |
| 24 | step | upper.scarf.high.center_z | 124–125, 129–131, 137–139, 144–147 | 145 | -0.00096932 | -0.052301 | 0.04 |
| 25 | change | upper.scarf.high.intersects.hood | 128–132 | 128 | 0 | 1 | 0.5 |
| 26 | new risk | upper.scarf.high.intersects.hood | 128–132 | 128 | 0 | 1 | 0.5 |
| 27 | step | upper.scarf.high.intersects.hood | 128 | 128 | 0 | 1 | 0.5 |
| 28 | shared risk | upper.scarf.high.intersects.hood | 133–162 | 133 | 1 | 1 | 0.5 |
| 29 | change | upper.scarf.high.span_x | 125–129, 140–143 | 127 | 0.18561 | 0.23757 | 0.022273 |
| 30 | step | upper.scarf.high.span_x | 125–126, 140 | 125 | 0.00014729 | 0.028505 | 0.022234 |
| 31 | change | upper.scarf.high.span_z | 124–130, 132–137, 139, 142–145, 147–152, 155–157 | 134 | 0.57752 | 0.80872 | 0.069302 |
| 32 | step | upper.scarf.high.span_z | 124, 131–133, 137–139, 146–148, 152–153 | 147 | 0.0021776 | 0.14532 | 0.070036 |
| 33 | change | upper.scarf.low.center_z | 126–131, 135–138, 141–146, 150–152 | 144 | 0.080191 | 0.18846 | 0.04 |
| 34 | step | upper.scarf.low.span_x | 136 | 136 | 0.00039173 | 0.022928 | 0.02 |
| 35 | change | upper.scarf.low.span_x | 137–138 | 137 | 0.16158 | 0.18727 | 0.02 |
| 36 | change | upper.scarf.low.span_z | 127–130, 136–138, 142–145, 151–152 | 137 | 0.43869 | 0.547 | 0.052643 |
| 37 | step | upper.scarf.low.span_z | 136 | 136 | 7.3804e-05 | 0.056531 | 0.052641 |
