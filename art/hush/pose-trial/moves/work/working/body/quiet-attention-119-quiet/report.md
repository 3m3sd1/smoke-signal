# Whole-body comparison

Frames 120–162 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-119.blend

Candidate ..\..\route\quiet-attention-119-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 141–162 | 149 | 0.47799 | 0.30281 | 0.057359 |
| 2 | change | arm.L.elbow_angle_deg | 147–162 | 149 | 137.49 | 155.63 | 15 |
| 3 | change | arm.L.elbow_z | 140–162 | 162 | 2.3028 | 2.0422 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 142–162 | 153 | 0.14448 | 5.9605e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 128–136, 139–162 | 162 | 2.5773 | 1.8121 | 0.05 |
| 6 | change | boot.L.sole.world_x | 127–142 | 138 | 0.72883 | 0.79502 | 0.015 |
| 7 | change | boot.L.sole.world_y | 131–140 | 138 | -0.11424 | -0.13703 | 0.015 |
| 8 | change | boot.R.sole.world_x | 127–142 | 138 | -0.94099 | -0.8748 | 0.015 |
| 9 | change | boot.R.sole.world_y | 131–140 | 138 | -0.11678 | -0.13957 | 0.015 |
| 10 | change | rig.Shoulder.L.socket | 142–162 | 153 | 0.14448 | 5.9605e-08 | 0.05 |
| 11 | change | upper.collar.intersects.tunic | 142–162 | 142 | 1 | 0 | 0.5 |
| 12 | change | upper.eye.L.center_y | 130–132, 141 | 131 | 0.82495 | 0.77472 | 0.04 |
| 13 | change | upper.eye.L.span_y | 123–133, 139–144 | 125 | 0.093323 | 0.50664 | 0.02 |
| 14 | step | upper.eye.L.span_y | 127, 132–133 | 127 | 1.503e-05 | -0.10803 | 0.02 |
| 15 | reversal | upper.eye.L.span_y | 128–129, 134 | 128 | 0.079498 | -0.19986 | 0.020745 |
| 16 | change | upper.eye.L.span_z | 140 | 140 | 0.26555 | 0.23303 | 0.031866 |
| 17 | change | upper.eye.R.center_x | 129–133, 142–156 | 143 | -0.61332 | -0.54644 | 0.04 |
| 18 | change | upper.eye.R.center_y | 130–132 | 131 | 0.82495 | 0.77452 | 0.04 |
| 19 | change | upper.eye.R.span_y | 123–133, 139–144 | 142 | 0.093377 | 0.51331 | 0.02 |
| 20 | step | upper.eye.R.span_y | 127, 132–133 | 127 | -6.5798e-05 | -0.1083 | 0.02 |
| 21 | reversal | upper.eye.R.span_y | 128–129, 134 | 128 | 0.079498 | -0.20138 | 0.020745 |
| 22 | change | upper.scarf.high.center_z | 124–129, 132–135, 138–144, 147–150, 154–156 | 141 | 0.24546 | 0.095647 | 0.04 |
| 23 | change | upper.scarf.high.intersects.hood | 145–162 | 145 | 1 | 0 | 0.5 |
| 24 | change | upper.scarf.high.span_x | 126–128, 140–143 | 127 | 0.23757 | 0.18561 | 0.028509 |
| 25 | change | upper.scarf.high.span_z | 124–131, 133–137, 139–146, 148–151, 154–157 | 134 | 0.80872 | 0.57686 | 0.097046 |
| 26 | change | upper.scarf.low.center_z | 126–131, 135–138, 141–146, 150–152 | 144 | 0.18846 | 0.080191 | 0.04 |
| 27 | change | upper.scarf.low.span_x | 137–138 | 137 | 0.18727 | 0.16158 | 0.022473 |
| 28 | change | upper.scarf.low.span_z | 127–130, 136–138, 142–145, 151–152 | 137 | 0.547 | 0.43869 | 0.06564 |
