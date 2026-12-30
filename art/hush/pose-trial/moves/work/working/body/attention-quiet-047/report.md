# Whole-body comparison

Frames 48–82 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-047-quiet.blend

Candidate ..\..\route\attention-quiet-047.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 48–55 | 52 | 0.30209 | 0.47799 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 55 | 55 | 5.3895e-06 | -0.079357 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 48–54 | 51 | 159.16 | 137.58 | 15 |
| 4 | change | arm.L.elbow_z | 48–55, 57–63 | 52 | 2.0765 | 2.3813 | 0.05 |
| 5 | step | arm.L.elbow_z | 54–56 | 55 | 0.0031047 | -0.13219 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 48–54 | 51 | 4.8056e-07 | 0.14455 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 55 | 55 | 0 | -0.062393 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 48–49 | 48 | 0.21896 | 0.25432 | 0.035033 |
| 9 | change | arm.L.wrist_z | 48–55, 57–59 | 52 | 1.8573 | 2.6833 | 0.05 |
| 10 | step | arm.L.wrist_z | 54–57 | 55 | 0.0040112 | -0.35272 | 0.05 |
| 11 | change | arm.R.elbow_z | 58–63 | 59 | 2.0515 | 1.9965 | 0.05 |
| 12 | change | arm.R.wrist_z | 58–63 | 59 | 1.7977 | 1.7427 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 50–52, 55–67 | 59 | 7.0792e-07 | -0.054999 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 55–67 | 61 | -7.3356e-09 | -0.055 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 55–56 | 55 | 1.7881e-07 | -0.018677 | 0.015 |
| 16 | change | boot.L.sole.top_z | 50–52, 55–67 | 59 | 0.078444 | 0.023444 | 0.015 |
| 17 | step | boot.L.sole.top_z | 55–56 | 55 | 1.6946e-07 | -0.018677 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 50–52, 55–67 | 61 | 8.3136e-08 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 55–67 | 59 | -3.937e-07 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 55–56 | 55 | 1.7881e-07 | -0.018677 | 0.015 |
| 21 | change | boot.R.sole.top_z | 50–52, 55–67 | 61 | 0.078443 | 0.023443 | 0.015 |
| 22 | step | boot.R.sole.top_z | 55–56 | 55 | 1.8349e-07 | -0.018677 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 50, 54–57 | 55 | 0.31368 | 46.127 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 50, 54–57 | 55 | 9.4105 | 1383.8 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 54–55, 57 | 57 | -0.011921 | -21.943 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 55–56 | 55 | 0.31368 | 46.127 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 50, 54–57 | 55 | 0.31573 | 51.181 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 50, 54–57 | 55 | 9.4719 | 1535.4 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 54–56 | 55 | 0.31573 | 51.181 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 54, 57 | 54 | -0.0056517 | 31.925 | 15 |
| 31 | change | rig.Shoulder.L.socket | 48–55 | 51 | 4.8056e-07 | 0.14455 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 55 | 55 | 0 | -0.062393 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 55 | 55 | 0.22293 | 18.187 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 55 | 55 | 6.6878 | 545.6 | 450 |
| 35 | change | upper.collar.intersects.tunic | 48–54 | 48 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 48–54 | 48 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 55 | 55 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.L.span_y | 54–58 | 56 | 0.50683 | 0.093374 | 0.06082 |
| 39 | step | upper.eye.L.span_y | 54–59 | 54 | 3.9601e-05 | -0.13931 | 0.060813 |
| 40 | change | upper.eye.R.span_y | 54–58 | 56 | 0.5099 | 0.093389 | 0.061188 |
| 41 | step | upper.eye.R.span_y | 54–59 | 58 | -5.5578e-06 | 0.13977 | 0.061187 |
| 42 | change | upper.scarf.high.center_z | 51–55, 58–60, 63–67, 70–72, 75–77 | 65 | 0.092668 | 0.24248 | 0.04 |
| 43 | step | upper.scarf.high.center_z | 51–52, 55–58, 61–64, 68–70, 74 | 69 | 0.0013853 | -0.061376 | 0.04 |
| 44 | change | upper.scarf.high.intersects.hood | 48–54 | 48 | 0 | 1 | 0.5 |
| 45 | new risk | upper.scarf.high.intersects.hood | 48–54 | 48 | 0 | 1 | 0.5 |
| 46 | step | upper.scarf.high.intersects.hood | 55 | 55 | 0 | -1 | 0.5 |
| 47 | step | upper.scarf.high.span_x | 52–53, 56, 64, 68 | 64 | -5.4673e-05 | 0.029161 | 0.022249 |
| 48 | change | upper.scarf.high.span_x | 53–55, 64–67 | 65 | 0.18533 | 0.23458 | 0.022239 |
| 49 | change | upper.scarf.high.span_z | 52–56, 58–74, 76–78 | 60 | 0.57825 | 0.80938 | 0.06939 |
| 50 | step | upper.scarf.high.span_z | 57–59, 62–63, 69–71, 74–75 | 70 | -0.002579 | 0.16644 | 0.068753 |
| 51 | change | upper.scarf.low.center_z | 53–57, 60–62, 65–69, 72–74 | 55 | 0.080543 | 0.18769 | 0.04 |
| 52 | step | upper.scarf.low.center_z | 53, 58–59, 64–65, 70–71 | 53 | 0.00022745 | 0.04471 | 0.04 |
| 53 | step | upper.scarf.low.span_x | 61 | 61 | 0.00013166 | 0.027847 | 0.02 |
| 54 | change | upper.scarf.low.span_x | 62–63 | 62 | 0.16037 | 0.18937 | 0.02 |
| 55 | change | upper.scarf.low.span_z | 54–56, 61–63, 66–68, 74 | 62 | 0.43806 | 0.54512 | 0.052567 |
| 56 | step | upper.scarf.low.span_z | 61, 64, 73 | 61 | -8.0076e-05 | 0.074026 | 0.05259 |
