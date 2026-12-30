# Whole-body comparison

Frames 11–45 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-010.blend

Candidate ..\..\route\attention-quiet-010-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 11–18 | 15 | 0.47798 | 0.30225 | 0.057358 |
| 2 | change | arm.L.elbow_angle_deg | 11–17 | 15 | 137.5 | 158.21 | 15 |
| 3 | change | arm.L.elbow_z | 11–18, 20–26 | 15 | 2.3446 | 2.0492 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 11–17 | 12 | 0.14454 | 6.1439e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 11–18, 20–22 | 15 | 2.6383 | 1.8188 | 0.05 |
| 6 | change | arm.R.elbow_z | 21–26 | 22 | 2.0507 | 2.1057 | 0.05 |
| 7 | change | arm.R.wrist_z | 21–26 | 23 | 1.8089 | 1.8639 | 0.05 |
| 8 | change | boot.L.sole.ground_z | 13–15, 18–30 | 23 | -0.054999 | 7.6752e-07 | 0.015 |
| 9 | change | boot.L.sole.top_z | 13–15, 18–30 | 23 | 0.023444 | 0.078444 | 0.015 |
| 10 | change | boot.R.sole.ground_z | 13–15, 18–30 | 23 | -0.055 | 8.3136e-08 | 0.015 |
| 11 | change | boot.R.sole.top_z | 13–15, 18–30 | 23 | 0.023443 | 0.078443 | 0.015 |
| 12 | change | rig.Elbow.L.turn_deg | 13, 17–20 | 18 | 46.28 | 0.11743 | 15 |
| 13 | change | rig.Hand.L.turn_deg | 13, 17–20 | 18 | 51.32 | 0.072858 | 15 |
| 14 | change | rig.Shoulder.L.socket | 11–18 | 12 | 0.14454 | 6.1439e-08 | 0.05 |
| 15 | change | rig.Shoulder.L.turn_deg | 18 | 18 | 18.388 | 0.11094 | 15 |
| 16 | change | upper.collar.intersects.tunic | 11–17 | 11 | 1 | 0 | 0.5 |
| 17 | change | upper.eye.L.span_y | 17–21 | 19 | 0.093369 | 0.50274 | 0.02 |
| 18 | change | upper.eye.R.center_x | 11–19 | 18 | -0.61332 | -0.56837 | 0.04 |
| 19 | change | upper.eye.R.span_y | 17–21 | 19 | 0.093414 | 0.51137 | 0.02 |
| 20 | change | upper.scarf.high.center_z | 14–18, 21–23, 26–30, 33–35, 38–40 | 28 | 0.24722 | 0.097404 | 0.04 |
| 21 | change | upper.scarf.high.intersects.hood | 11–17 | 11 | 1 | 0 | 0.5 |
| 22 | change | upper.scarf.high.span_x | 16–17, 27–30 | 28 | 0.23644 | 0.18576 | 0.028373 |
| 23 | change | upper.scarf.high.span_z | 15–19, 21–24, 26–27, 29–36, 39–41 | 23 | 0.80215 | 0.57164 | 0.096257 |
| 24 | change | upper.scarf.low.center_z | 16–20, 23–25, 28–32, 35–37 | 18 | 0.18816 | 0.08101 | 0.04 |
| 25 | change | upper.scarf.low.span_x | 25 | 25 | 0.18869 | 0.16099 | 0.022643 |
| 26 | change | upper.scarf.low.span_z | 17–19, 24–26, 29–31, 37 | 25 | 0.54024 | 0.43917 | 0.064828 |
