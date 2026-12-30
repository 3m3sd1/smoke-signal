# Whole-body comparison

Frames 122–156 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-121-quiet.blend

Candidate ..\..\route\attention-quiet-121.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 122–129 | 126 | 0.30226 | 0.47801 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 129 | 129 | 1.8635e-05 | -0.079289 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 122–127, 134–138 | 126 | 156.78 | 137.49 | 15 |
| 4 | change | arm.L.elbow_z | 122–129, 131–137 | 126 | 2.1561 | 2.4706 | 0.05 |
| 5 | step | arm.L.elbow_z | 128–130 | 129 | -0.0016692 | -0.14087 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 122–128 | 123 | 6.0069e-08 | 0.14457 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 129 | 129 | -4.4966e-07 | -0.062395 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 122–127 | 122 | 0.21849 | 0.25432 | 0.034959 |
| 9 | change | arm.L.wrist_z | 122–129, 131–133 | 126 | 1.9568 | 2.7865 | 0.05 |
| 10 | step | arm.L.wrist_z | 128–131 | 129 | -0.0022813 | -0.36131 | 0.05 |
| 11 | change | arm.R.elbow_z | 132–137 | 133 | 2.0376 | 1.9826 | 0.05 |
| 12 | change | arm.R.wrist_z | 132–137 | 134 | 1.7811 | 1.7261 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 124–126, 129–141 | 133 | 1.7148e-07 | -0.055 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 129–141 | 135 | -4.8417e-07 | -0.055 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 129–130 | 129 | -5.9605e-08 | -0.018677 | 0.015 |
| 16 | change | boot.L.sole.top_z | 124–126, 129–141 | 133 | 0.078443 | 0.023443 | 0.015 |
| 17 | step | boot.L.sole.top_z | 129–130 | 129 | -7.3632e-08 | -0.018677 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 124–126, 129–141 | 133 | 2.6195e-07 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 129–141 | 133 | 2.6195e-07 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 129–130 | 129 | 5.9604e-08 | -0.018677 | 0.015 |
| 21 | change | boot.R.sole.top_z | 124–126, 129–141 | 133 | 0.078443 | 0.023443 | 0.015 |
| 22 | step | boot.R.sole.top_z | 129–130 | 129 | 5.4929e-08 | -0.018677 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 124, 128–131 | 129 | 0.28506 | 46.203 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 124, 128–131 | 129 | 8.5519 | 1386.1 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 128–129, 131 | 131 | -0.0056637 | -22.034 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 129–130 | 129 | 0.28506 | 46.203 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 124, 128–131 | 129 | 0.35731 | 51.24 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 124, 128–131 | 129 | 10.719 | 1537.2 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 128–130 | 129 | 0.35731 | 51.24 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 128, 131 | 128 | 0.02821 | 31.897 | 15 |
| 31 | change | rig.Shoulder.L.socket | 122–129 | 123 | 6.0069e-08 | 0.14457 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 129 | 129 | -4.4966e-07 | -0.062395 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 129 | 129 | 0.3594 | 18.46 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 129 | 129 | 10.782 | 553.81 | 450 |
| 35 | change | upper.collar.intersects.tunic | 122–128 | 122 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 122–128 | 122 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 129 | 129 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.R.center_x | 129–130 | 129 | -0.57232 | -0.61333 | 0.04 |
| 39 | change | upper.scarf.high.center_z | 125–129, 132–134, 137–141, 144–146, 149–151 | 139 | 0.095727 | 0.24554 | 0.04 |
| 40 | step | upper.scarf.high.center_z | 125–126, 129–132, 135–138, 141–144, 148 | 143 | -0.00043088 | -0.063193 | 0.04 |
| 41 | change | upper.scarf.high.intersects.hood | 122–128 | 122 | 0 | 1 | 0.5 |
| 42 | new risk | upper.scarf.high.intersects.hood | 122–128 | 122 | 0 | 1 | 0.5 |
| 43 | step | upper.scarf.high.intersects.hood | 129 | 129 | 0 | -1 | 0.5 |
| 44 | change | upper.scarf.high.span_x | 126–129, 138–141 | 127 | 0.18561 | 0.23409 | 0.022273 |
| 45 | step | upper.scarf.high.span_x | 126–127, 130, 138, 142 | 138 | -0.00011852 | 0.028789 | 0.022209 |
| 46 | change | upper.scarf.high.span_z | 126–130, 132–138, 140–147, 150–151 | 134 | 0.57686 | 0.80786 | 0.069223 |
| 47 | step | upper.scarf.high.span_z | 131–133, 136–137, 143–145, 148–149 | 144 | 0.0014146 | 0.17108 | 0.069284 |
| 48 | change | upper.scarf.low.center_z | 127–131, 134–136, 139–143, 146–148 | 129 | 0.079372 | 0.18652 | 0.04 |
| 49 | step | upper.scarf.low.center_z | 127, 132–133, 138–139, 144–145 | 145 | -0.00061015 | -0.044633 | 0.04 |
| 50 | step | upper.scarf.low.span_x | 135 | 135 | 0.00044541 | 0.026998 | 0.02 |
| 51 | change | upper.scarf.low.span_x | 136 | 136 | 0.16127 | 0.18777 | 0.02 |
| 52 | change | upper.scarf.low.span_z | 128–130, 135–137, 140–142, 147–148 | 136 | 0.43868 | 0.54247 | 0.052641 |
| 53 | step | upper.scarf.low.span_z | 135, 138, 147 | 135 | 0.00013634 | 0.073077 | 0.052632 |
