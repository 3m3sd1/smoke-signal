# Whole-body comparison

Frames 11–45 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-010-quiet.blend

Candidate ..\..\route\attention-quiet-010.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 11–18 | 15 | 0.30225 | 0.47798 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 18 | 18 | -5.5856e-06 | -0.079324 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 11–17 | 15 | 158.21 | 137.5 | 15 |
| 4 | change | arm.L.elbow_z | 11–18, 20–26 | 15 | 2.0492 | 2.3446 | 0.05 |
| 5 | step | arm.L.elbow_z | 17–19 | 18 | -0.0024781 | -0.13312 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 11–17 | 12 | 6.1439e-08 | 0.14454 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 18 | 18 | 4.6386e-10 | -0.062395 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 11–13 | 11 | 0.21871 | 0.25432 | 0.034993 |
| 9 | change | arm.L.wrist_z | 11–18, 20–22 | 15 | 1.8188 | 2.6383 | 0.05 |
| 10 | step | arm.L.wrist_z | 17–20 | 18 | -0.0030507 | -0.35827 | 0.05 |
| 11 | change | arm.R.elbow_z | 21–26 | 22 | 2.1057 | 2.0507 | 0.05 |
| 12 | change | arm.R.wrist_z | 21–26 | 23 | 1.8639 | 1.8089 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 13–15, 18–30 | 23 | 7.6752e-07 | -0.054999 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 18–30 | 24 | 4.099e-07 | -0.055 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 18–19 | 18 | -7.7486e-07 | -0.018677 | 0.015 |
| 16 | change | boot.L.sole.top_z | 13–15, 18–30 | 23 | 0.078444 | 0.023444 | 0.015 |
| 17 | step | boot.L.sole.top_z | 18–19 | 18 | -7.1875e-07 | -0.018677 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 13–15, 18–30 | 23 | 8.3136e-08 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 18–30 | 24 | -4.533e-07 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 18–19 | 18 | -1.7881e-07 | -0.018677 | 0.015 |
| 21 | change | boot.R.sole.top_z | 13–15, 18–30 | 23 | 0.078443 | 0.023443 | 0.015 |
| 22 | step | boot.R.sole.top_z | 18–19 | 18 | -1.8817e-07 | -0.018677 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 13, 17–20 | 18 | 0.11743 | 46.28 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 13, 17–20 | 18 | 3.5228 | 1388.4 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 17–18, 20 | 20 | -0.010899 | -22.003 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 18–19 | 18 | 0.11743 | 46.28 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 13, 17–20 | 18 | 0.072858 | 51.32 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 13, 17–20 | 18 | 2.1857 | 1539.6 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 17–19 | 18 | 0.072858 | 51.32 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 17, 20 | 17 | -0.030503 | 31.946 | 15 |
| 31 | change | rig.Shoulder.L.socket | 11–18 | 12 | 6.1439e-08 | 0.14454 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 18 | 18 | 4.6386e-10 | -0.062395 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 18 | 18 | 0.11094 | 18.388 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 18 | 18 | 3.3281 | 551.64 | 450 |
| 35 | change | upper.collar.intersects.tunic | 11–17 | 11 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 11–17 | 11 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 18 | 18 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.L.span_y | 17–21 | 19 | 0.50274 | 0.093369 | 0.060329 |
| 39 | step | upper.eye.L.span_y | 17–22 | 18 | -9.5666e-05 | -0.1396 | 0.060345 |
| 40 | change | upper.eye.R.center_x | 11–19 | 18 | -0.56837 | -0.61332 | 0.04 |
| 41 | change | upper.eye.R.span_y | 17–21 | 19 | 0.51137 | 0.093414 | 0.061364 |
| 42 | step | upper.eye.R.span_y | 17–22 | 21 | -2.5922e-05 | 0.14032 | 0.061363 |
| 43 | change | upper.scarf.high.center_z | 14–18, 21–23, 26–30, 33–35, 38–40 | 28 | 0.097404 | 0.24722 | 0.04 |
| 44 | step | upper.scarf.high.center_z | 14–15, 18–21, 24–27, 30–33, 37 | 32 | 3.1953e-05 | -0.062731 | 0.04 |
| 45 | change | upper.scarf.high.intersects.hood | 11–17 | 11 | 0 | 1 | 0.5 |
| 46 | new risk | upper.scarf.high.intersects.hood | 11–17 | 11 | 0 | 1 | 0.5 |
| 47 | step | upper.scarf.high.intersects.hood | 18 | 18 | 0 | -1 | 0.5 |
| 48 | step | upper.scarf.high.span_x | 15–16, 19, 27, 31 | 27 | 9.6746e-05 | 0.030007 | 0.022282 |
| 49 | change | upper.scarf.high.span_x | 16–18, 27–30 | 28 | 0.18576 | 0.23644 | 0.022291 |
| 50 | change | upper.scarf.high.span_z | 15–19, 21–26, 29–36, 39–40 | 23 | 0.57164 | 0.80215 | 0.068596 |
| 51 | step | upper.scarf.high.span_z | 20–22, 25–26, 32–34, 37–38 | 33 | 0.0004449 | 0.16967 | 0.068478 |
| 52 | change | upper.scarf.low.center_z | 16–20, 23–25, 28–32, 35–37 | 18 | 0.08101 | 0.18816 | 0.04 |
| 53 | step | upper.scarf.low.center_z | 16, 21–22, 27–28, 33–34 | 16 | 4.8656e-05 | 0.044531 | 0.04 |
| 54 | step | upper.scarf.low.span_x | 24 | 24 | -0.00024637 | 0.027572 | 0.02 |
| 55 | change | upper.scarf.low.span_x | 25–26 | 25 | 0.16099 | 0.18869 | 0.02 |
| 56 | change | upper.scarf.low.span_z | 17–19, 24–26, 29–31, 36–37 | 25 | 0.43917 | 0.54024 | 0.0527 |
| 57 | step | upper.scarf.low.span_z | 24, 27, 36 | 24 | 5.4921e-05 | 0.073283 | 0.052699 |
