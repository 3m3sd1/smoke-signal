# Whole-body comparison

Frames 210–264 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-quiet-working-209.blend

Candidate ..\..\reach-attention-working-209.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 210–214 | 211 | 0.3024 | 0.47696 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 214 | 214 | -3.8902e-06 | -0.056154 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 210–215 | 214 | 155.69 | 117.55 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 215–216 | 216 | 1.93 | 538.4 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 215–216 | 216 | 0.064334 | 17.947 | 15 |
| 6 | change | arm.L.elbow_z | 210–215 | 211 | 2.1617 | 2.4497 | 0.05 |
| 7 | step | arm.L.elbow_z | 213–214 | 214 | -0.0025582 | -0.11086 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 210–214 | 210 | 6.0069e-08 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 210–212 | 210 | 0.21822 | 0.25432 | 0.034916 |
| 10 | change | arm.L.wrist_z | 210–216 | 211 | 1.9659 | 2.7556 | 0.05 |
| 11 | step | arm.L.wrist_z | 213–217 | 215 | -0.00553 | -0.2618 | 0.05 |
| 12 | unverified | hips.hem.depth | 220–244 | 220 | unknown | unknown | unknown |
| 13 | unverified | hips.hem.min_radius | 220–244 | 220 | unknown | unknown | unknown |
| 14 | unverified | hips.hem.off_center | 220–244 | 220 | unknown | unknown | unknown |
| 15 | unverified | hips.hem.width | 220–244 | 220 | unknown | unknown | unknown |
| 16 | change | rig.Elbow.L.turn_deg | 212–216 | 215 | 3.1119 | 46.16 | 15 |
| 17 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 212–216, 234–235, 245–246 | 215 | 93.357 | 1384.8 | 450 |
| 18 | new risk | rig.Elbow.L.turn_deg | 215 | 215 | 3.1119 | 46.16 | 35 |
| 19 | step | rig.Elbow.L.turn_deg | 217 | 217 | 0.19024 | -18.032 | 15 |
| 20 | change | rig.Hand.L.turn_deg | 212–216 | 214 | 2.3346 | 45.916 | 15 |
| 21 | angular speed (deg/s) | rig.Hand.L.turn_deg | 212–217 | 215 | 93.73 | 1397.6 | 450 |
| 22 | new risk | rig.Hand.L.turn_deg | 214–215 | 215 | 3.1243 | 46.586 | 35 |
| 23 | step | rig.Hand.L.turn_deg | 214, 217 | 214 | 0.98746 | 21.014 | 15 |
| 24 | angular speed (deg/s) | rig.Shin.L.turn_deg | 234 | 234 | 461.5 | 461.5 | 450 |
| 25 | change | rig.Shoulder.L.socket | 210–214 | 210 | 6.0069e-08 | 0.14448 | 0.05 |
| 26 | change | rig.Shoulder.L.turn_deg | 214 | 214 | 2.2731 | 18.664 | 15 |
| 27 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 214, 234–236 | 235 | 692.04 | 692.04 | 450 |
| 28 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 233 | 233 | 452.69 | 452.69 | 450 |
| 29 | change | upper.collar.intersects.tunic | 210–213 | 210 | 0 | 1 | 0.5 |
| 30 | new risk | upper.collar.intersects.tunic | 210–213 | 210 | 0 | 1 | 0.5 |
| 31 | step | upper.collar.intersects.tunic | 214 | 214 | 0 | -1 | 0.5 |
| 32 | shared risk | upper.collar.intersects.tunic | 233–264 | 233 | 1 | 1 | 0.5 |
| 33 | change | upper.eye.L.center_x | 210–215 | 213 | 0.54209 | 0.61332 | 0.04 |
| 34 | change | upper.eye.L.center_y | 213 | 213 | 0.76046 | 0.80905 | 0.04 |
| 35 | change | upper.eye.L.span_y | 214–218 | 216 | 0.50707 | 0.093432 | 0.060848 |
| 36 | step | upper.eye.L.span_y | 214–219 | 215 | -9.5851e-08 | -0.13921 | 0.060848 |
| 37 | change | upper.eye.L.span_z | 213–214 | 214 | 0.20534 | 0.23624 | 0.024641 |
| 38 | change | upper.eye.R.center_x | 211–215 | 213 | -0.68456 | -0.61332 | 0.04 |
| 39 | change | upper.eye.R.center_y | 213 | 213 | 0.76045 | 0.80905 | 0.04 |
| 40 | change | upper.eye.R.span_y | 214–218 | 216 | 0.50707 | 0.093377 | 0.060848 |
| 41 | step | upper.eye.R.span_y | 214–219 | 215 | -9.5031e-08 | -0.13921 | 0.060848 |
| 42 | change | upper.eye.R.span_z | 213 | 213 | 0.27123 | 0.23599 | 0.032548 |
| 43 | change | upper.strap.front.max_edge | 211–218, 232 | 212 | 0.03311 | 0.072642 | 0.015 |
| 44 | step | upper.strap.front.max_edge | 211 | 211 | -1.7123e-05 | 0.032968 | 0.015 |
| 45 | reversal | upper.strap.front.max_edge | 232–233 | 233 | 0.013235 | -0.021264 | 0.017474 |
