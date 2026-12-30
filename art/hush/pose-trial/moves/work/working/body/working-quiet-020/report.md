# Whole-body comparison

Frames 21–75 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-020.blend

Candidate ..\..\reach-working-quiet-020.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 55–75 | 63 | 0.47799 | 0.30215 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 33 | 33 | 0.029698 | 0.072126 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 30–34, 60–75 | 31 | 150.92 | 126.34 | 15 |
| 4 | change | arm.L.elbow_z | 29–31, 33, 35–36, 54–75 | 63 | 2.4111 | 2.1166 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 32–33, 35 | 33 | -0.030643 | 0.088427 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 56–75 | 67 | 0.14448 | 1.7882e-07 | 0.055 |
| 7 | step | arm.L.sleeve_80_area | 33 | 33 | -0.00063607 | -0.037605 | 0.033181 |
| 8 | change | arm.L.sleeve_80_fallback | 33 | 33 | 0 | 1 | 0.5 |
| 9 | step | arm.L.sleeve_80_fallback | 33 | 33 | 0 | 1 | 0.5 |
| 10 | change | arm.L.wrist_angle_deg | 33 | 33 | 6.9198 | 25.804 | 18 |
| 11 | change | arm.L.wrist_z | 28–33, 35–36, 53–75 | 63 | 2.7213 | 1.9195 | 0.05 |
| 12 | step | arm.L.wrist_z | 32, 35 | 35 | -0.0147 | -0.055132 | 0.05 |
| 13 | reversal | arm.L.wrist_z | 59–61 | 59 | 0.064096 | -0.0079389 | 0.05 |
| 14 | change | arm.R.elbow_angle_deg | 28 | 28 | 135.57 | 150.93 | 15 |
| 15 | angular speed (deg/s) | arm.R.elbow_angle_deg | 58 | 58 | 374.13 | 484.41 | 450 |
| 16 | change | arm.R.elbow_z | 34, 56–59 | 57 | 1.8057 | 1.7014 | 0.05 |
| 17 | reversal | arm.R.elbow_z | 56 | 56 | 0.067869 | -0.011165 | 0.05 |
| 18 | step | arm.R.elbow_z | 59–60 | 60 | 0.04292 | 0.078218 | 0.06792 |
| 19 | change | arm.R.sleeve_80_area | 57 | 57 | 0.21528 | 0.17613 | 0.034444 |
| 20 | reversal | arm.R.sleeve_80_area | 58 | 58 | -0.017941 | 0.025103 | 0.034444 |
| 21 | reversal | arm.R.sleeve_80_aspect | 58 | 58 | -0.15373 | 0.078179 | 0.21632 |
| 22 | change | arm.R.sleeve_80_fallback | 54, 57 | 54 | 1 | 0 | 0.5 |
| 23 | step | arm.R.sleeve_80_fallback | 55, 58 | 55 | 0 | 1 | 0.5 |
| 24 | change | arm.R.wrist_z | 24–27, 33–37, 48, 61–62 | 25 | 2.5321 | 2.4389 | 0.05 |
| 25 | reversal | arm.R.wrist_z | 50 | 50 | 0.0086925 | -0.043126 | 0.05 |
| 26 | step | arm.R.wrist_z | 59 | 59 | 0.02797 | 0.065845 | 0.05297 |
| 27 | change | boot.L.sole.ground_z | 56–58 | 58 | 0.0046053 | 0.04385 | 0.015 |
| 28 | step | boot.L.sole.ground_z | 59 | 59 | -0.0046051 | -0.038761 | 0.015 |
| 29 | change | boot.L.sole.top_z | 56–58 | 58 | 0.083048 | 0.12229 | 0.015 |
| 30 | step | boot.L.sole.top_z | 59 | 59 | -0.0046051 | -0.038761 | 0.015 |
| 31 | change | boot.L.sole.world_x | 56–58 | 57 | 0.76925 | 0.73599 | 0.015 |
| 32 | step | boot.L.sole.world_x | 58–59 | 59 | 0.0021284 | 0.02372 | 0.015 |
| 33 | unverified | hips.hem.depth | 43–46 | 43 | unknown | unknown | unknown |
| 34 | reversal | hips.hem.drop.left_front | 59 | 59 | -0.019843 | 0.021171 | 0.04 |
| 35 | change | hips.hem.drop.right_front | 29–34 | 32 | 0.43021 | 0.35021 | 0.04 |
| 36 | unverified | hips.hem.min_radius | 43–46 | 43 | unknown | unknown | unknown |
| 37 | unverified | hips.hem.off_center | 43–46 | 43 | unknown | unknown | unknown |
| 38 | unverified | hips.hem.width | 43–46 | 43 | unknown | unknown | unknown |
| 39 | change | leg.L.calf.min_radius | 30–32 | 31 | 0.23612 | 0.19457 | 0.033057 |
| 40 | change | leg.R.calf.min_radius | 57–59 | 59 | 0.22848 | 0.15951 | 0.031988 |
| 41 | step | leg.R.calf.min_radius | 60 | 60 | 0.033941 | 0.068979 | 0.052311 |
| 42 | change | leg.R.calf.off_center | 59 | 59 | 0.12044 | 0.18204 | 0.05 |
| 43 | step | leg.R.calf.off_center | 60 | 60 | -0.033134 | -0.061368 | 0.058134 |
| 44 | change | leg.R.cuff_overlap | 57–58 | 58 | 0.25941 | 0.3229 | 0.04 |
| 45 | step | leg.R.cuff_overlap | 59 | 59 | 2.016e-07 | -0.063492 | 0.04 |
| 46 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 32–34, 44 | 34 | 1040.7 | 888.77 | 450 |
| 47 | change | rig.Elbow.L.turn_deg | 33, 53–54 | 53 | 28.116 | 0.17503 | 15 |
| 48 | reversal | rig.Hand.L.turn_deg | 35 | 35 | 15.658 | -6.7893 | 15 |
| 49 | change | rig.Hand.L.turn_deg | 53–54, 56 | 53 | 31.024 | 0.22921 | 15 |
| 50 | angular speed (deg/s) | rig.Hand.R.turn_deg | 58 | 58 | 407.69 | 464.47 | 450 |
| 51 | change | rig.Hem.R.socket | 29–34 | 31 | 0.10393 | 0.22139 | 0.05 |
| 52 | change | rig.Pelvis.socket | 56–60 | 58 | 0.21481 | 0.33558 | 0.05 |
| 53 | step | rig.Pelvis.socket | 60–61 | 60 | -0.058656 | -0.10128 | 0.083656 |
| 54 | change | rig.Satchel.socket | 31–35, 56–58 | 57 | 0.37314 | 0.50925 | 0.05 |
| 55 | step | rig.Satchel.socket | 59 | 59 | -0.038695 | -0.12638 | 0.063695 |
| 56 | reversal | rig.Satchel.socket | 60 | 60 | 0.034671 | -0.040017 | 0.05 |
| 57 | angular speed (deg/s) | rig.Shin.L.turn_deg | 44, 60 | 44 | 677.81 | 677.81 | 450 |
| 58 | reversal | rig.Shin.L.turn_deg | 60 | 60 | -9.92 | 8.074 | 15 |
| 59 | angular speed (deg/s) | rig.Shin.R.turn_deg | 43–44, 59–60 | 44 | 542.45 | 542.45 | 450 |
| 60 | change | rig.Shoulder.L.socket | 56–75 | 67 | 0.14448 | 1.7882e-07 | 0.05 |
| 61 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 33–34, 43–45 | 34 | 674.14 | 831 | 450 |
| 62 | reversal | rig.Thigh.L.turn_deg | 60 | 60 | -8.7029 | 7.1192 | 15 |
| 63 | shared risk | upper.collar.intersects.tunic | 21–44 | 21 | 1 | 1 | 0.5 |
| 64 | change | upper.collar.intersects.tunic | 45, 56–75 | 45 | 0 | 1 | 0.5 |
| 65 | new risk | upper.collar.intersects.tunic | 45 | 45 | 0 | 1 | 0.5 |
| 66 | step | upper.collar.intersects.tunic | 46 | 46 | 0 | -1 | 0.5 |
| 67 | change | upper.cuff.R.intersects.hood | 41 | 41 | 0 | 1 | 0.5 |
| 68 | new risk | upper.cuff.R.intersects.hood | 41 | 41 | 0 | 1 | 0.5 |
| 69 | step | upper.cuff.R.intersects.hood | 41–42 | 41 | 0 | 1 | 0.5 |
| 70 | change | upper.eye.L.center_x | 24–26, 40–41, 54–55, 69–75 | 41 | 0.54874 | 0.4867 | 0.04 |
| 71 | change | upper.eye.L.center_y | 23–29, 55–64 | 27 | 0.82498 | 0.74778 | 0.04 |
| 72 | change | upper.eye.L.span_y | 28–32, 50–54 | 52 | 0.093689 | 0.50707 | 0.02 |
| 73 | change | upper.eye.R.center_x | 29–31, 54–55, 58, 68–75 | 75 | -0.61332 | -0.53016 | 0.04 |
| 74 | change | upper.eye.R.center_y | 23–29, 55–64 | 27 | 0.82498 | 0.74752 | 0.04 |
| 75 | change | upper.eye.R.span_y | 28–32, 50–54 | 30 | 0.093377 | 0.5109 | 0.02 |
| 76 | change | upper.grip.intersects.hood | 54–58 | 54 | 1 | 0 | 0.5 |
| 77 | change | upper.guard.intersects.hood | 54–57 | 54 | 1 | 0 | 0.5 |
| 78 | change | upper.satchel.intersects.tunic | 57 | 57 | 0 | 1 | 0.5 |
| 79 | step | upper.satchel.intersects.tunic | 58 | 58 | 0 | -1 | 0.5 |
| 80 | change | upper.scarf.high.intersects.hood | 24–30, 64–75 | 24 | 1 | 0 | 0.5 |
| 81 | step | upper.strap.front.center_x | 27, 34, 42, 46–47, 57–58 | 42 | 0.0046696 | 0.057927 | 0.04 |
| 82 | change | upper.strap.front.center_x | 29, 36, 41, 45, 54–70 | 56 | 0.12899 | 0.0071946 | 0.04 |
| 83 | reversal | upper.strap.front.center_x | 36 | 36 | -0.040519 | 0.029169 | 0.04 |
| 84 | change | upper.strap.front.center_y | 29–31, 36, 41, 62–66, 70 | 29 | 0.53529 | 0.58965 | 0.04 |
| 85 | step | upper.strap.front.center_y | 42, 46 | 42 | 0.012803 | 0.064731 | 0.04 |
| 86 | change | upper.strap.front.intersects.strap.rear | 40 | 40 | 0 | 1 | 0.5 |
| 87 | change | upper.strap.front.max_edge | 25, 34–35, 40, 58–74 | 25 | 0.033919 | 0.09452 | 0.015 |
| 88 | step | upper.strap.front.max_edge | 25 | 25 | 7.8282e-06 | 0.060608 | 0.015 |
| 89 | reversal | upper.strap.front.max_edge | 35, 40–41 | 41 | -0.02236 | 0.074483 | 0.035038 |
| 90 | change | upper.strap.rear.center_x | 55–58 | 57 | -0.32169 | -0.44389 | 0.04 |
| 91 | reversal | upper.strap.rear.center_x | 57 | 57 | 0.14291 | -0.019921 | 0.04 |
| 92 | step | upper.strap.rear.center_x | 58–59 | 58 | 0.065523 | 0.14487 | 0.085523 |
| 93 | reversal | upper.strap.rear.center_y | 57 | 57 | 0.036927 | -0.01495 | 0.04 |
| 94 | change | upper.strap.rear.center_z | 57–58 | 57 | -0.10562 | 0.0072996 | 0.04 |
| 95 | reversal | upper.strap.rear.center_z | 57, 59 | 57 | -0.10088 | 0.047803 | 0.04 |
| 96 | step | upper.strap.rear.center_z | 58 | 58 | -0.063248 | -0.13244 | 0.083248 |
| 97 | reversal | upper.strap.rear.max_edge | 37 | 37 | 0.012517 | -0.0059959 | 0.015035 |
| 98 | change | upper.strap.rear.max_edge | 55, 61 | 55 | 0.11041 | 0.14938 | 0.027602 |
| 99 | step | upper.strap.rear.max_edge | 56, 59 | 56 | -0.0036727 | -0.043122 | 0.027602 |
| 100 | change | upper.tip.intersects.hood | 54–57 | 54 | 1 | 0 | 0.5 |
