# Whole-body comparison

Frames 210–264 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-attention-working-209.blend

Candidate ..\..\reach-quiet-working-209.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 210–214 | 211 | 0.47696 | 0.3024 | 0.057235 |
| 2 | change | arm.L.elbow_angle_deg | 210–215 | 214 | 117.55 | 155.69 | 15 |
| 3 | change | arm.L.elbow_z | 210–215 | 211 | 2.4497 | 2.1617 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 210–214 | 210 | 0.14448 | 6.0069e-08 | 0.055 |
| 5 | change | arm.L.wrist_z | 210–216 | 211 | 2.7556 | 1.9659 | 0.05 |
| 6 | unverified | hips.hem.depth | 220–244 | 220 | unknown | unknown | unknown |
| 7 | unverified | hips.hem.min_radius | 220–244 | 220 | unknown | unknown | unknown |
| 8 | unverified | hips.hem.off_center | 220–244 | 220 | unknown | unknown | unknown |
| 9 | unverified | hips.hem.width | 220–244 | 220 | unknown | unknown | unknown |
| 10 | change | rig.Elbow.L.turn_deg | 212–216 | 215 | 46.16 | 3.1119 | 15 |
| 11 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 234–235, 245–246 | 246 | 684.51 | 684.51 | 450 |
| 12 | change | rig.Hand.L.turn_deg | 212–216 | 214 | 45.916 | 2.3346 | 15 |
| 13 | angular speed (deg/s) | rig.Shin.L.turn_deg | 234 | 234 | 461.5 | 461.5 | 450 |
| 14 | change | rig.Shoulder.L.socket | 210–214 | 210 | 0.14448 | 6.0069e-08 | 0.05 |
| 15 | change | rig.Shoulder.L.turn_deg | 214 | 214 | 18.664 | 2.2731 | 15 |
| 16 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 234–236 | 235 | 692.04 | 692.04 | 450 |
| 17 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 233 | 233 | 452.69 | 452.69 | 450 |
| 18 | change | upper.collar.intersects.tunic | 210–213 | 210 | 1 | 0 | 0.5 |
| 19 | shared risk | upper.collar.intersects.tunic | 233–264 | 233 | 1 | 1 | 0.5 |
| 20 | change | upper.eye.L.center_x | 210–215 | 213 | 0.61332 | 0.54209 | 0.04 |
| 21 | change | upper.eye.L.center_y | 213 | 213 | 0.80905 | 0.76046 | 0.04 |
| 22 | change | upper.eye.L.span_y | 214–218 | 216 | 0.093432 | 0.50707 | 0.02 |
| 23 | change | upper.eye.L.span_z | 214 | 214 | 0.23624 | 0.20534 | 0.028349 |
| 24 | change | upper.eye.R.center_x | 211–215 | 213 | -0.61332 | -0.68456 | 0.04 |
| 25 | change | upper.eye.R.center_y | 213 | 213 | 0.80905 | 0.76045 | 0.04 |
| 26 | change | upper.eye.R.span_y | 214–218 | 216 | 0.093377 | 0.50707 | 0.02 |
| 27 | change | upper.eye.R.span_z | 212–214 | 213 | 0.23599 | 0.27123 | 0.028319 |
| 28 | change | upper.strap.front.max_edge | 211–218, 232 | 212 | 0.072642 | 0.03311 | 0.018161 |
| 29 | reversal | upper.strap.front.max_edge | 233 | 233 | -0.021264 | 0.013235 | 0.019293 |
