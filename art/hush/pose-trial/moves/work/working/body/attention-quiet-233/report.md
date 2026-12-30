# Whole-body comparison

Frames 234–268 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-233-quiet.blend

Candidate ..\..\route\attention-quiet-233.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 234–241 | 238 | 0.30211 | 0.47801 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 241 | 241 | 7.0732e-06 | -0.079264 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 234–240 | 238 | 158.76 | 137.49 | 15 |
| 4 | change | arm.L.elbow_z | 234–241, 243–250 | 238 | 2.1531 | 2.4679 | 0.05 |
| 5 | step | arm.L.elbow_z | 240–242 | 241 | -0.00055671 | -0.13845 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 234–240 | 235 | 5.9721e-08 | 0.14457 | 0.055 |
| 7 | step | arm.L.shoulder_offset | 241 | 241 | -1.1925e-07 | -0.062395 | 0.055 |
| 8 | change | arm.L.sleeve_50_area | 234–235 | 234 | 0.21873 | 0.25432 | 0.034997 |
| 9 | change | arm.L.wrist_z | 234–241, 243–245 | 238 | 1.9489 | 2.7843 | 0.05 |
| 10 | step | arm.L.wrist_z | 240–243 | 241 | -0.0011013 | -0.36244 | 0.05 |
| 11 | change | arm.R.elbow_z | 244–249 | 246 | 2.0026 | 1.9476 | 0.05 |
| 12 | change | arm.R.wrist_z | 244–249 | 246 | 1.7305 | 1.6755 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 236–238, 241–253 | 246 | -2.4575e-07 | -0.055 | 0.015 |
| 14 | new risk | boot.L.sole.ground_z | 241–253 | 246 | -2.4575e-07 | -0.055 | 0.015 |
| 15 | step | boot.L.sole.ground_z | 241–242 | 241 | -2.3842e-07 | -0.018677 | 0.015 |
| 16 | change | boot.L.sole.top_z | 236–238, 241–253 | 246 | 0.078443 | 0.023443 | 0.015 |
| 17 | step | boot.L.sole.top_z | 241–242 | 241 | -2.1972e-07 | -0.018677 | 0.015 |
| 18 | change | boot.R.sole.ground_z | 236–238, 241–253 | 247 | 8.5799e-07 | -0.055 | 0.015 |
| 19 | new risk | boot.R.sole.ground_z | 241–253 | 247 | 8.5799e-07 | -0.055 | 0.015 |
| 20 | step | boot.R.sole.ground_z | 241–242 | 241 | 1.1921e-07 | -0.018677 | 0.015 |
| 21 | change | boot.R.sole.top_z | 236–238, 241–253 | 247 | 0.078444 | 0.023444 | 0.015 |
| 22 | step | boot.R.sole.top_z | 241–242 | 241 | 1.3791e-07 | -0.018677 | 0.015 |
| 23 | change | rig.Elbow.L.turn_deg | 236, 240–243 | 241 | 0.13728 | 46.352 | 15 |
| 24 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 236, 240–243 | 241 | 4.1185 | 1390.6 | 450 |
| 25 | step | rig.Elbow.L.turn_deg | 240–241, 243 | 243 | -0.017951 | -21.962 | 15 |
| 26 | new risk | rig.Elbow.L.turn_deg | 241–242 | 241 | 0.13728 | 46.352 | 35 |
| 27 | change | rig.Hand.L.turn_deg | 236, 240–243 | 241 | 0.057568 | 51.264 | 15 |
| 28 | angular speed (deg/s) | rig.Hand.L.turn_deg | 236, 240–243 | 241 | 1.727 | 1537.9 | 450 |
| 29 | new risk | rig.Hand.L.turn_deg | 240–242 | 241 | 0.057568 | 51.264 | 35 |
| 30 | step | rig.Hand.L.turn_deg | 240, 243 | 240 | -0.035709 | 31.809 | 15 |
| 31 | change | rig.Shoulder.L.socket | 234–241 | 235 | 5.9721e-08 | 0.14457 | 0.05 |
| 32 | step | rig.Shoulder.L.socket | 241 | 241 | -1.1925e-07 | -0.062395 | 0.05 |
| 33 | change | rig.Shoulder.L.turn_deg | 241 | 241 | 0.12283 | 18.305 | 15 |
| 34 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 241 | 241 | 3.6849 | 549.15 | 450 |
| 35 | change | upper.collar.intersects.tunic | 234–240 | 234 | 0 | 1 | 0.5 |
| 36 | new risk | upper.collar.intersects.tunic | 234–240 | 234 | 0 | 1 | 0.5 |
| 37 | step | upper.collar.intersects.tunic | 241 | 241 | 0 | -1 | 0.5 |
| 38 | change | upper.eye.R.center_x | 239–241 | 241 | -0.57224 | -0.61332 | 0.04 |
| 39 | change | upper.scarf.high.center_z | 237–241, 244–246, 249–253, 256–258, 261–263 | 251 | 0.102 | 0.2518 | 0.04 |
| 40 | step | upper.scarf.high.center_z | 237–238, 241–244, 247–250, 253–256, 260 | 255 | -0.0010819 | -0.063842 | 0.04 |
| 41 | change | upper.scarf.high.intersects.hood | 234–240 | 234 | 0 | 1 | 0.5 |
| 42 | new risk | upper.scarf.high.intersects.hood | 234–240 | 234 | 0 | 1 | 0.5 |
| 43 | step | upper.scarf.high.intersects.hood | 241 | 241 | 0 | -1 | 0.5 |
| 44 | step | upper.scarf.high.span_x | 238–239, 242, 250, 254 | 250 | 8.463e-06 | 0.029432 | 0.022275 |
| 45 | change | upper.scarf.high.span_x | 239–241, 250–253 | 251 | 0.18558 | 0.23492 | 0.02227 |
| 46 | change | upper.scarf.high.span_z | 238–242, 244–249, 252–259, 262–263 | 246 | 0.57077 | 0.80122 | 0.068493 |
| 47 | step | upper.scarf.high.span_z | 243–245, 248–249, 255–257, 260–261 | 256 | 0.002718 | 0.172 | 0.068283 |
| 48 | change | upper.scarf.low.center_z | 239–243, 246–248, 251–255, 258–260 | 241 | 0.078867 | 0.18601 | 0.04 |
| 49 | step | upper.scarf.low.center_z | 239, 244–245, 250–251, 256–257 | 257 | -0.0010147 | -0.045037 | 0.04 |
| 50 | step | upper.scarf.low.span_x | 247 | 247 | -2.4537e-05 | 0.02778 | 0.02 |
| 51 | change | upper.scarf.low.span_x | 248 | 248 | 0.16102 | 0.18897 | 0.02 |
| 52 | change | upper.scarf.low.span_z | 240–242, 247–249, 252–254, 259–260 | 248 | 0.44004 | 0.5364 | 0.052805 |
| 53 | step | upper.scarf.low.span_z | 247, 259 | 247 | 0.00042069 | 0.07179 | 0.05276 |
