# Whole-body comparison

Frames 120–162 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-119-quiet.blend

Candidate ..\..\route\quiet-attention-119.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 141–162 | 149 | 0.30281 | 0.47799 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 147–162 | 149 | 155.63 | 137.49 | 15 |
| 3 | change | arm.L.elbow_z | 140–162 | 162 | 2.0422 | 2.3028 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 142–162 | 153 | 5.9605e-08 | 0.14448 | 0.055 |
| 5 | change | arm.L.sleeve_50_area | 146–162 | 157 | 0.21855 | 0.25431 | 0.034969 |
| 6 | change | arm.L.wrist_z | 128–136, 139–162 | 162 | 1.8121 | 2.5773 | 0.05 |
| 7 | step | arm.L.wrist_z | 138–145 | 142 | -0.002068 | 0.09729 | 0.05 |
| 8 | change | boot.L.sole.world_x | 127–142 | 138 | 0.79502 | 0.72883 | 0.015 |
| 9 | change | boot.L.sole.world_y | 131–140 | 138 | -0.13703 | -0.11424 | 0.015 |
| 10 | change | boot.R.sole.world_x | 127–142 | 138 | -0.8748 | -0.94099 | 0.015 |
| 11 | change | boot.R.sole.world_y | 131–140 | 138 | -0.13957 | -0.11678 | 0.015 |
| 12 | change | rig.Shoulder.L.socket | 142–162 | 153 | 5.9605e-08 | 0.14448 | 0.05 |
| 13 | change | upper.collar.intersects.tunic | 142–162 | 142 | 0 | 1 | 0.5 |
| 14 | new risk | upper.collar.intersects.tunic | 142–162 | 142 | 0 | 1 | 0.5 |
| 15 | step | upper.collar.intersects.tunic | 142 | 142 | 0 | 1 | 0.5 |
| 16 | change | upper.eye.L.center_y | 130–132, 141 | 131 | 0.77472 | 0.82495 | 0.04 |
| 17 | change | upper.eye.L.span_y | 123–133, 139–144 | 131 | 0.15494 | 0.54786 | 0.02 |
| 18 | step | upper.eye.L.span_y | 123–125, 130–131, 139–141, 143–146 | 140 | -0.001034 | -0.19728 | 0.059142 |
| 19 | reversal | upper.eye.L.span_y | 128–129, 134 | 128 | -0.19986 | 0.079498 | 0.047789 |
| 20 | change | upper.eye.L.span_z | 140–141 | 140 | 0.23303 | 0.26555 | 0.027964 |
| 21 | change | upper.eye.R.center_x | 129–133, 142–156 | 143 | -0.54644 | -0.61332 | 0.04 |
| 22 | change | upper.eye.R.center_y | 130–132 | 131 | 0.77452 | 0.82495 | 0.04 |
| 23 | change | upper.eye.R.span_y | 123–133, 139–144 | 131 | 0.15774 | 0.54786 | 0.02 |
| 24 | step | upper.eye.R.span_y | 123–125, 130–131, 139–140, 143–146 | 140 | 0.00011513 | -0.19728 | 0.06158 |
| 25 | reversal | upper.eye.R.span_y | 128–129, 134 | 128 | -0.20138 | 0.079498 | 0.048236 |
| 26 | change | upper.scarf.high.center_z | 124–129, 132–135, 138–144, 147–150, 154–156 | 141 | 0.095647 | 0.24546 | 0.04 |
| 27 | step | upper.scarf.high.center_z | 124–125, 129–131, 137–139, 144–147 | 145 | -0.00096932 | -0.052302 | 0.04 |
| 28 | change | upper.scarf.high.intersects.hood | 145–162 | 145 | 0 | 1 | 0.5 |
| 29 | new risk | upper.scarf.high.intersects.hood | 145–162 | 145 | 0 | 1 | 0.5 |
| 30 | step | upper.scarf.high.intersects.hood | 145 | 145 | 0 | 1 | 0.5 |
| 31 | change | upper.scarf.high.span_x | 125–129, 140–143 | 127 | 0.18561 | 0.23757 | 0.022273 |
| 32 | step | upper.scarf.high.span_x | 125–126, 140 | 125 | 0.00014729 | 0.028505 | 0.022234 |
| 33 | change | upper.scarf.high.span_z | 124–130, 132–137, 139, 142–145, 147–152, 155–157 | 134 | 0.57686 | 0.80872 | 0.069223 |
| 34 | step | upper.scarf.high.span_z | 124, 131–133, 137–139, 146–148, 152–153 | 147 | 0.0021776 | 0.14532 | 0.070036 |
| 35 | change | upper.scarf.low.center_z | 126–131, 135–138, 141–146, 150–152 | 144 | 0.080191 | 0.18846 | 0.04 |
| 36 | step | upper.scarf.low.span_x | 136 | 136 | 0.00039173 | 0.022928 | 0.02 |
| 37 | change | upper.scarf.low.span_x | 137–138 | 137 | 0.16158 | 0.18727 | 0.02 |
| 38 | change | upper.scarf.low.span_z | 127–130, 136–138, 142–145, 151–152 | 137 | 0.43869 | 0.547 | 0.052643 |
| 39 | step | upper.scarf.low.span_z | 136 | 136 | 7.3804e-05 | 0.056531 | 0.052641 |
