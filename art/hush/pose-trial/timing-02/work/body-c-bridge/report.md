# Whole-body comparison

Frames 120–162 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\..\v6\context\bridge-context.blend

Candidate ..\..\bridge-context.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.elbow_z | 131–139, 146–148 | 136 | 2.1891 | 2.1052 | 0.05 |
| 2 | change | arm.L.wrist_z | 127–141, 143–152 | 136 | 2.0879 | 1.8514 | 0.05 |
| 3 | step | arm.L.wrist_z | 139–145 | 141 | 0.03456 | 0.09656 | 0.05956 |
| 4 | change | boot.L.sole.world_x | 127–142 | 138 | 0.79502 | 0.72883 | 0.015 |
| 5 | change | boot.L.sole.world_y | 131–140 | 138 | -0.13703 | -0.11424 | 0.015 |
| 6 | change | boot.R.sole.world_x | 127–142 | 138 | -0.8748 | -0.94099 | 0.015 |
| 7 | change | boot.R.sole.world_y | 131–140 | 138 | -0.13957 | -0.11678 | 0.015 |
| 8 | shared risk | upper.collar.intersects.tunic | 120–162 | 120 | 1 | 1 | 0.5 |
| 9 | change | upper.eye.L.center_x | 135–140 | 140 | 0.61332 | 0.65501 | 0.04 |
| 10 | change | upper.eye.L.center_y | 131, 139–143 | 141 | 0.82497 | 0.75625 | 0.04 |
| 11 | change | upper.eye.L.max_edge | 141 | 141 | 0.038275 | 0.053491 | 0.015 |
| 12 | change | upper.eye.L.span_x | 130–132, 139–144 | 141 | 0.3849 | 0.50134 | 0.046187 |
| 13 | change | upper.eye.L.span_y | 123–127, 129–133, 137–145 | 142 | 0.35618 | 0.054979 | 0.042742 |
| 14 | reversal | upper.eye.L.span_y | 123–125, 128–129 | 129 | -0.054209 | 0.090677 | 0.02 |
| 15 | step | upper.eye.L.span_y | 130–131, 139–140, 143–146 | 130 | -4.6496e-07 | 0.10364 | 0.02 |
| 16 | change | upper.eye.L.span_z | 130–132, 136–144 | 140 | 0.20822 | 0.28436 | 0.024986 |
| 17 | change | upper.eye.R.center_x | 135–140 | 136 | -0.61332 | -0.57164 | 0.04 |
| 18 | change | upper.eye.R.center_y | 131, 139–143 | 141 | 0.82497 | 0.75626 | 0.04 |
| 19 | change | upper.eye.R.span_x | 130–132, 139–144 | 142 | 0.38489 | 0.50071 | 0.046187 |
| 20 | change | upper.eye.R.span_y | 123–127, 129–133, 137–145 | 142 | 0.35618 | 0.055403 | 0.042742 |
| 21 | reversal | upper.eye.R.span_y | 123–125, 128–129 | 129 | -0.054227 | 0.090677 | 0.02 |
| 22 | step | upper.eye.R.span_y | 130–131, 139–140, 143–146 | 130 | -9.6655e-07 | 0.10364 | 0.02 |
| 23 | change | upper.eye.R.span_z | 130–132, 140–144 | 142 | 0.20822 | 0.26312 | 0.024987 |
| 24 | change | upper.scarf.high.center_z | 124–129, 132–135, 138–144, 147–150, 154–156 | 141 | 0.095647 | 0.24546 | 0.04 |
| 25 | step | upper.scarf.high.center_z | 124–125, 129–131, 137–139, 144–147 | 145 | -0.00096932 | -0.052302 | 0.04 |
| 26 | change | upper.scarf.high.intersects.hood | 133–144 | 133 | 1 | 0 | 0.5 |
| 27 | shared risk | upper.scarf.high.intersects.hood | 145–162 | 145 | 1 | 1 | 0.5 |
| 28 | step | upper.scarf.high.intersects.hood | 145 | 145 | 0 | 1 | 0.5 |
| 29 | change | upper.scarf.high.span_x | 125–129, 140–143 | 127 | 0.18561 | 0.23757 | 0.022273 |
| 30 | step | upper.scarf.high.span_x | 125–126, 140 | 125 | 0.00014729 | 0.028505 | 0.022234 |
| 31 | change | upper.scarf.high.span_z | 124–130, 132–137, 139, 142–145, 147–152, 155–157 | 134 | 0.57752 | 0.80872 | 0.069302 |
| 32 | step | upper.scarf.high.span_z | 124, 131–133, 137–139, 146–148, 152–153 | 147 | 0.0021776 | 0.14532 | 0.070036 |
| 33 | change | upper.scarf.low.center_z | 126–131, 135–138, 141–146, 150–152 | 144 | 0.080191 | 0.18846 | 0.04 |
| 34 | step | upper.scarf.low.span_x | 136 | 136 | 0.00039173 | 0.022928 | 0.02 |
| 35 | change | upper.scarf.low.span_x | 137–138 | 137 | 0.16158 | 0.18727 | 0.02 |
| 36 | change | upper.scarf.low.span_z | 127–130, 136–138, 142–145, 151–152 | 137 | 0.43869 | 0.547 | 0.052643 |
| 37 | step | upper.scarf.low.span_z | 136 | 136 | 7.3804e-05 | 0.056531 | 0.052641 |
