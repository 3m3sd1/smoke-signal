# Whole-body comparison

Frames 85–119 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-084-quiet.blend

Candidate ..\..\route\attention-quiet-084.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 85–92 | 89 | 0.30216 | 0.47802 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 92 | 92 | -1.2076e-05 | -0.079261 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 85–90 | 89 | 156 | 137.48 | 15 |
| 4 | change | arm.L.elbow_z | 85–92, 94–100 | 89 | 2.1935 | 2.5167 | 0.05 |
| 5 | step | arm.L.elbow_z | 91–93 | 92 | 0.00074053 | -0.14262 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 85–91 | 88 | 4.9153e-07 | 0.14458 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 92 | 92 | -5.5879e-08 | -0.062394 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 85–90 | 85 | 0.21823 | 0.25432 | 0.034917 |
| 9 | change | arm.L.wrist_z | 85–92, 94–96 | 89 | 2.0128 | 2.8411 | 0.05 |
| 10 | step | arm.L.wrist_z | 91–94 | 92 | 0.00038695 | -0.35778 | 0.05 |
| 11 | change | arm.R.elbow_z | 95–100 | 98 | 1.9596 | 1.9046 | 0.05 |
| 12 | change | arm.R.wrist_z | 95–100 | 96 | 1.6871 | 1.6321 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 87–89, 92–104 | 98 | 1.1188e-07 | -0.055 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 92–104 | 98 | 1.1188e-07 | -0.055 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 92–93 | 92 | -1.7881e-07 | -0.018677 | 0.015 |
| 16 | change | boot.L.sole.top_z | 87–89, 92–104 | 98 | 0.078443 | 0.023443 | 0.015 |
| 17 | step | boot.L.sole.top_z | 92–93 | 92 | -1.5076e-07 | -0.018677 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 87–89, 92–104 | 96 | 6.7918e-07 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 92–104 | 97 | 5.5997e-07 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 92–93 | 92 | -1.7881e-07 | -0.018677 | 0.015 |
| 21 | change | boot.R.sole.top_z | 87–89, 92–104 | 96 | 0.078444 | 0.023444 | 0.015 |
| 22 | step | boot.R.sole.top_z | 92–93 | 92 | -1.8349e-07 | -0.018677 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 87, 91–94 | 92 | 0.29514 | 46.267 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 87, 91–94 | 92 | 8.8543 | 1388 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 91–92, 94 | 92 | 0.01482 | 21.857 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 92–93 | 92 | 0.29514 | 46.267 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 87, 91–94 | 92 | 0.27482 | 51.163 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 87, 91–94 | 92 | 8.2445 | 1534.9 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 91–93 | 92 | 0.27482 | 51.163 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 91, 94 | 91 | 0.018774 | 31.855 | 15 |
| 31 | change | rig.Shoulder.L.socket | 85–92 | 88 | 4.9153e-07 | 0.14458 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 92 | 92 | -5.5879e-08 | -0.062394 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 92 | 92 | 0.19615 | 18.203 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 92 | 92 | 5.8844 | 546.09 | 450 |
| 35 | change | upper.collar.intersects.tunic | 85–91 | 85 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 85–91 | 85 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 92 | 92 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.L.center_x | 85–92 | 85 | 0.66895 | 0.61332 | 0.04 |
| 39 | change | upper.eye.L.span_y | 91–95 | 93 | 0.49811 | 0.093362 | 0.059773 |
| 40 | step | upper.eye.L.span_y | 91–96 | 91 | 0.00045352 | -0.13924 | 0.059618 |
| 41 | change | upper.eye.R.center_x | 85–93 | 85 | -0.51268 | -0.61332 | 0.04 |
| 42 | change | upper.eye.R.span_y | 91–95 | 93 | 0.5123 | 0.093444 | 0.061476 |
| 43 | step | upper.eye.R.span_y | 91–96 | 95 | -0.00021222 | 0.14049 | 0.061456 |
| 44 | change | upper.scarf.high.center_z | 88–92, 95–97, 100–104, 107–109, 112–114 | 102 | 0.095404 | 0.24522 | 0.04 |
| 45 | step | upper.scarf.high.center_z | 88–89, 92–95, 98–101, 105–107, 111 | 106 | 0.00023548 | -0.062527 | 0.04 |
| 46 | change | upper.scarf.high.span_x | 89–92, 101–104 | 90 | 0.18526 | 0.23304 | 0.022231 |
| 47 | step | upper.scarf.high.span_x | 89–90, 93, 101, 105 | 101 | 1.7389e-06 | 0.029296 | 0.022178 |
| 48 | change | upper.scarf.high.span_z | 89–93, 95–101, 103–110, 113–114 | 97 | 0.58727 | 0.81923 | 0.070473 |
| 49 | step | upper.scarf.high.span_z | 94–96, 99–100, 106–108, 111–112 | 107 | 0.00038046 | 0.16955 | 0.068346 |
| 50 | change | upper.scarf.low.center_z | 90–94, 97–99, 102–106, 109–111 | 92 | 0.074892 | 0.18204 | 0.04 |
| 51 | step | upper.scarf.low.center_z | 90, 95–96, 101–102, 107–108 | 102 | 0.00073805 | 0.04456 | 0.04 |
| 52 | step | upper.scarf.low.span_x | 98 | 98 | 0.00033151 | 0.026606 | 0.02 |
| 53 | change | upper.scarf.low.span_x | 99 | 99 | 0.16122 | 0.18732 | 0.02 |
| 54 | change | upper.scarf.low.span_z | 91–93, 98–100, 103–105, 110–111 | 99 | 0.43759 | 0.54742 | 0.052511 |
| 55 | step | upper.scarf.low.span_z | 98, 101, 110 | 98 | 0.00029119 | 0.072199 | 0.052476 |
