# Whole-body comparison

Frames 122–156 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-121.blend

Candidate ..\..\route\attention-quiet-121-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 122–129 | 126 | 0.47801 | 0.30226 | 0.057361 |
| 2 | change | arm.L.elbow_angle_deg | 122–127, 134–138 | 126 | 137.49 | 156.78 | 15 |
| 3 | change | arm.L.elbow_z | 122–129, 131–137 | 126 | 2.4706 | 2.1561 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 122–128 | 123 | 0.14457 | 6.0069e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 122–129, 131–133 | 126 | 2.7865 | 1.9568 | 0.05 |
| 6 | change | arm.R.elbow_z | 132–137 | 133 | 1.9826 | 2.0376 | 0.05 |
| 7 | change | arm.R.wrist_z | 132–137 | 134 | 1.7261 | 1.7811 | 0.05 |
| 8 | change | boot.L.sole.ground_z | 124–126, 129–141 | 133 | -0.055 | 1.7148e-07 | 0.015 |
| 9 | change | boot.L.sole.top_z | 124–126, 129–141 | 133 | 0.023443 | 0.078443 | 0.015 |
| 10 | change | boot.R.sole.ground_z | 124–126, 129–141 | 133 | -0.055 | 2.6195e-07 | 0.015 |
| 11 | change | boot.R.sole.top_z | 124–126, 129–141 | 133 | 0.023443 | 0.078443 | 0.015 |
| 12 | change | rig.Elbow.L.turn_deg | 124, 128–131 | 129 | 46.203 | 0.28506 | 15 |
| 13 | change | rig.Hand.L.turn_deg | 124, 128–131 | 129 | 51.24 | 0.35731 | 15 |
| 14 | change | rig.Shoulder.L.socket | 122–129 | 123 | 0.14457 | 6.0069e-08 | 0.05 |
| 15 | change | rig.Shoulder.L.turn_deg | 129 | 129 | 18.46 | 0.3594 | 15 |
| 16 | change | upper.collar.intersects.tunic | 122–128 | 122 | 1 | 0 | 0.5 |
| 17 | change | upper.eye.R.center_x | 129–130 | 129 | -0.61333 | -0.57232 | 0.04 |
| 18 | change | upper.scarf.high.center_z | 125–129, 132–134, 137–141, 144–146, 149–151 | 139 | 0.24554 | 0.095727 | 0.04 |
| 19 | change | upper.scarf.high.intersects.hood | 122–128 | 122 | 1 | 0 | 0.5 |
| 20 | change | upper.scarf.high.span_x | 127–129, 138–141 | 127 | 0.23409 | 0.18561 | 0.02809 |
| 21 | change | upper.scarf.high.span_z | 126–130, 132–135, 137–147, 150–152 | 134 | 0.80786 | 0.57686 | 0.096944 |
| 22 | change | upper.scarf.low.center_z | 127–131, 134–136, 139–143, 146–148 | 129 | 0.18652 | 0.079372 | 0.04 |
| 23 | change | upper.scarf.low.span_x | 136 | 136 | 0.18777 | 0.16127 | 0.022533 |
| 24 | change | upper.scarf.low.span_z | 128–130, 135–137, 140–142, 147–148 | 136 | 0.54247 | 0.43868 | 0.065096 |
