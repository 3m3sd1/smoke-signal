# Whole-body comparison

Frames 197–231 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\attention-quiet-196-quiet.blend

Candidate ..\..\route\attention-quiet-196.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 197–204 | 201 | 0.30241 | 0.478 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 204 | 204 | -2.4391e-06 | -0.079324 | 0.05 |
| 3 | change | arm.L.cuff_glove_radial_offset | 200–201 | 201 | 0.0065739 | 0.042678 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 197–202, 209–212 | 200 | 156.01 | 137.58 | 15 |
| 5 | change | arm.L.elbow_z | 197–204, 206–212 | 201 | 2.1331 | 2.4437 | 0.05 |
| 6 | step | arm.L.elbow_z | 203–205 | 204 | 0.0031717 | -0.13508 | 0.05 |
| 7 | change | arm.L.shoulder_offset | 197–203 | 200 | 7.4506e-09 | 0.14456 | 0.055 |
| 8 | step | arm.L.shoulder_offset | 204 | 204 | 4.2054e-07 | -0.062393 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 197–202 | 197 | 0.21843 | 0.25432 | 0.034949 |
| 10 | change | arm.L.wrist_z | 197–204, 206–208 | 201 | 1.9287 | 2.7542 | 0.05 |
| 11 | step | arm.L.wrist_z | 203–206 | 204 | 0.0041745 | -0.35288 | 0.05 |
| 12 | change | arm.R.elbow_z | 207–212 | 209 | 2.0285 | 1.9735 | 0.05 |
| 13 | change | arm.R.wrist_z | 207–212 | 209 | 1.769 | 1.714 | 0.05 |
| 14 | change | boot.L.sole.ground_z | 199–201, 204–216 | 209 | 6.4831e-07 | -0.054999 | 0.015 |
| 15 | new risk | boot.L.sole.ground_z | 204–216 | 208 | 1.1187e-07 | -0.055 | 0.015 |
| 16 | step | boot.L.sole.ground_z | 204–205 | 204 | -3.5763e-07 | -0.018677 | 0.015 |
| 17 | change | boot.L.sole.top_z | 199–201, 204–216 | 209 | 0.078444 | 0.023444 | 0.015 |
| 18 | step | boot.L.sole.top_z | 204–205 | 204 | -3.5295e-07 | -0.018677 | 0.015 |
| 19 | change | boot.R.sole.ground_z | 199–201, 204–216 | 209 | 6.7918e-07 | -0.054999 | 0.015 |
| 20 | new risk | boot.R.sole.ground_z | 204–216 | 208 | 2.0235e-07 | -0.055 | 0.015 |
| 21 | step | boot.R.sole.ground_z | 204–205 | 204 | 5.9605e-08 | -0.018677 | 0.015 |
| 22 | change | boot.R.sole.top_z | 199–201, 204–216 | 209 | 0.078444 | 0.023444 | 0.015 |
| 23 | step | boot.R.sole.top_z | 204–205 | 204 | 7.3632e-08 | -0.018677 | 0.015 |
| 24 | change | rig.Elbow.L.turn_deg | 199, 203–206 | 204 | 0.1844 | 46.104 | 15 |
| 25 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 199, 203–206 | 204 | 5.532 | 1383.1 | 450 |
| 26 | step | rig.Elbow.L.turn_deg | 203–204, 206 | 204 | -0.0067997 | 21.898 | 15 |
| 27 | new risk | rig.Elbow.L.turn_deg | 204–205 | 204 | 0.1844 | 46.104 | 35 |
| 28 | change | rig.Hand.L.turn_deg | 199, 203–206 | 204 | 0.14608 | 51.017 | 15 |
| 29 | angular speed (deg/s) | rig.Hand.L.turn_deg | 199, 203–206 | 204 | 4.3824 | 1530.5 | 450 |
| 30 | new risk | rig.Hand.L.turn_deg | 203–205 | 204 | 0.14608 | 51.017 | 35 |
| 31 | step | rig.Hand.L.turn_deg | 203, 206 | 203 | -0.032875 | 31.873 | 15 |
| 32 | change | rig.Shoulder.L.socket | 197–204 | 200 | 7.4506e-09 | 0.14456 | 0.05 |
| 33 | step | rig.Shoulder.L.socket | 204 | 204 | 4.2054e-07 | -0.062393 | 0.05 |
| 34 | change | rig.Shoulder.L.turn_deg | 204 | 204 | 0.16763 | 18.2 | 15 |
| 35 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 204 | 204 | 5.0288 | 545.99 | 450 |
| 36 | change | upper.collar.intersects.tunic | 197–203 | 197 | 0 | 1 | 0.5 |
| 37 | new risk | upper.collar.intersects.tunic | 197–203 | 197 | 0 | 1 | 0.5 |
| 38 | step | upper.collar.intersects.tunic | 204 | 204 | 0 | -1 | 0.5 |
| 39 | change | upper.eye.L.center_x | 197–202 | 197 | 0.56791 | 0.61332 | 0.04 |
| 40 | change | upper.eye.L.span_y | 203–207 | 205 | 0.50707 | 0.093377 | 0.060848 |
| 41 | step | upper.eye.L.span_y | 203–208 | 203 | 2.7793e-07 | -0.13931 | 0.060848 |
| 42 | change | upper.eye.R.span_y | 203–207 | 205 | 0.50864 | 0.093378 | 0.061037 |
| 43 | step | upper.eye.R.span_y | 203–208 | 203 | 1.3153e-05 | -0.13931 | 0.061031 |
| 44 | change | upper.scarf.high.center_z | 200–204, 207–209, 212–216, 219–221, 224–226 | 214 | 0.091089 | 0.24089 | 0.04 |
| 45 | step | upper.scarf.high.center_z | 200–201, 204–207, 210–213, 216–219, 223 | 218 | -9.1228e-05 | -0.062851 | 0.04 |
| 46 | change | upper.scarf.high.span_x | 201–204, 213–216 | 214 | 0.18516 | 0.23381 | 0.022219 |
| 47 | step | upper.scarf.high.span_x | 201–202, 205, 213, 217 | 213 | 2.0612e-05 | 0.029489 | 0.022215 |
| 48 | change | upper.scarf.high.span_z | 201–205, 207–222, 225–226 | 209 | 0.58675 | 0.81866 | 0.070409 |
| 49 | step | upper.scarf.high.span_z | 206–208, 211–212, 218–220, 223–224 | 219 | 0.00018826 | 0.1701 | 0.070035 |
| 50 | change | upper.scarf.low.center_z | 202–206, 209–211, 214–218, 221–223 | 204 | 0.078501 | 0.18564 | 0.04 |
| 51 | step | upper.scarf.low.center_z | 202, 207–208, 213–214, 219–220 | 207 | -0.00015757 | -0.04415 | 0.04 |
| 52 | step | upper.scarf.low.span_x | 210 | 210 | 0.00012408 | 0.027241 | 0.02 |
| 53 | change | upper.scarf.low.span_x | 211 | 211 | 0.16057 | 0.18852 | 0.02 |
| 54 | change | upper.scarf.low.span_z | 203–205, 210–212, 215–217, 222–223 | 211 | 0.43732 | 0.54865 | 0.052478 |
| 55 | step | upper.scarf.low.span_z | 210, 213, 222 | 210 | 0.00010506 | 0.073137 | 0.052464 |
