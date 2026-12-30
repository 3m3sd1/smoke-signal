# Whole-body comparison

Frames 21–75 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-020.blend

Candidate ..\..\reach-working-attention-020.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 55–75 | 63 | 0.30215 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 33 | 33 | 0.072126 | 0.029698 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 34 | 34 | 0.014396 | 0.056841 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 30–34, 60–75 | 31 | 126.34 | 150.92 | 15 |
| 5 | change | arm.L.elbow_z | 29–31, 33, 35–36, 54–75 | 63 | 2.1166 | 2.4111 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 32–33, 35 | 33 | 0.088427 | -0.030643 | 0.05 |
| 7 | step | arm.L.elbow_z | 34, 37 | 34 | 0.0078647 | 0.077183 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 56–75 | 67 | 1.7882e-07 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 64–75 | 75 | 0.21833 | 0.25432 | 0.034933 |
| 10 | change | arm.L.sleeve_80_area | 33 | 33 | 0.17611 | 0.20675 | 0.028177 |
| 11 | step | arm.L.sleeve_80_area | 34 | 34 | -4.1352e-05 | -0.030545 | 0.028177 |
| 12 | change | arm.L.sleeve_80_fallback | 33 | 33 | 1 | 0 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 34 | 34 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 33 | 33 | 25.804 | 6.9198 | 18 |
| 15 | step | arm.L.wrist_angle_deg | 34 | 34 | 5.7748 | 23.623 | 18 |
| 16 | change | arm.L.wrist_z | 28–33, 35–36, 53–75 | 63 | 1.9195 | 2.7213 | 0.05 |
| 17 | step | arm.L.wrist_z | 33–34, 37, 53–58 | 57 | 0.0012966 | 0.11081 | 0.05 |
| 18 | reversal | arm.L.wrist_z | 59–61 | 59 | -0.0079389 | 0.064096 | 0.05 |
| 19 | change | arm.R.elbow_angle_deg | 28 | 28 | 150.93 | 135.57 | 15 |
| 20 | angular speed (deg/s) | arm.R.elbow_angle_deg | 57 | 57 | 166.72 | 470.88 | 450 |
| 21 | step | arm.R.elbow_angle_deg | 57 | 57 | 5.5572 | 15.696 | 15 |
| 22 | change | arm.R.elbow_z | 34, 56–59 | 57 | 1.7014 | 1.8057 | 0.05 |
| 23 | reversal | arm.R.elbow_z | 56 | 56 | -0.011165 | 0.067869 | 0.05 |
| 24 | step | arm.R.elbow_z | 57 | 57 | 0.067984 | 0.1114 | 0.092984 |
| 25 | change | arm.R.sleeve_80_area | 57 | 57 | 0.17613 | 0.21528 | 0.028181 |
| 26 | step | arm.R.sleeve_80_area | 57 | 57 | 4.357e-05 | 0.03918 | 0.028181 |
| 27 | reversal | arm.R.sleeve_80_area | 58 | 58 | 0.025103 | -0.017941 | 0.032198 |
| 28 | change | arm.R.sleeve_80_aspect | 57 | 57 | 1.0048 | 1.2018 | 0.18087 |
| 29 | step | arm.R.sleeve_80_aspect | 57 | 57 | -0.00026839 | 0.19671 | 0.18091 |
| 30 | reversal | arm.R.sleeve_80_aspect | 58 | 58 | 0.078179 | -0.15373 | 0.19494 |
| 31 | change | arm.R.sleeve_80_fallback | 54, 57 | 54 | 0 | 1 | 0.5 |
| 32 | step | arm.R.sleeve_80_fallback | 54, 57 | 54 | 0 | 1 | 0.5 |
| 33 | change | arm.R.wrist_z | 24–27, 33–37, 48, 61–62 | 25 | 2.4389 | 2.5321 | 0.05 |
| 34 | step | arm.R.wrist_z | 48 | 48 | -0.085548 | -0.12103 | 0.11055 |
| 35 | reversal | arm.R.wrist_z | 50 | 50 | -0.043126 | 0.0086925 | 0.05 |
| 36 | change | boot.L.sole.ground_z | 56–58 | 58 | 0.04385 | 0.0046053 | 0.015 |
| 37 | step | boot.L.sole.ground_z | 56–57 | 56 | -0.0064873 | -0.024976 | 0.015 |
| 38 | change | boot.L.sole.top_z | 56–58 | 58 | 0.12229 | 0.083048 | 0.015 |
| 39 | step | boot.L.sole.top_z | 56–57 | 56 | -0.0064873 | -0.024976 | 0.015 |
| 40 | change | boot.L.sole.world_x | 56–58 | 57 | 0.73599 | 0.76925 | 0.015 |
| 41 | step | boot.L.sole.world_x | 56 | 56 | 0.0077491 | 0.026896 | 0.015249 |
| 42 | unverified | hips.hem.depth | 43–46 | 43 | unknown | unknown | unknown |
| 43 | reversal | hips.hem.drop.left_front | 59 | 59 | 0.021171 | -0.019843 | 0.04 |
| 44 | change | hips.hem.drop.right_front | 29–34 | 32 | 0.35021 | 0.43021 | 0.04 |
| 45 | unverified | hips.hem.min_radius | 43–46 | 43 | unknown | unknown | unknown |
| 46 | unverified | hips.hem.off_center | 43–46 | 43 | unknown | unknown | unknown |
| 47 | unverified | hips.hem.width | 43–46 | 43 | unknown | unknown | unknown |
| 48 | change | leg.L.calf.min_radius | 30–32 | 31 | 0.19457 | 0.23612 | 0.02724 |
| 49 | change | leg.R.calf.min_radius | 57–60 | 59 | 0.15951 | 0.22848 | 0.022331 |
| 50 | step | leg.R.calf.min_radius | 57–59 | 58 | 0.029029 | 0.053977 | 0.039029 |
| 51 | change | leg.R.calf.off_center | 59 | 59 | 0.18204 | 0.12044 | 0.05 |
| 52 | change | leg.R.cuff_overlap | 57–58 | 58 | 0.3229 | 0.25941 | 0.04 |
| 53 | step | leg.R.cuff_overlap | 57 | 57 | -0.01711 | -0.053179 | 0.04 |
| 54 | change | rig.Elbow.L.turn_deg | 33, 53–54 | 53 | 0.17503 | 28.116 | 15 |
| 55 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 34–36, 44, 53–54, 56–59 | 34 | 888.77 | 1040.7 | 450 |
| 56 | step | rig.Elbow.L.turn_deg | 34, 53 | 34 | 4.6146 | 26.035 | 15 |
| 57 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 56 | 56 | 338.12 | 473.76 | 450 |
| 58 | angular speed (deg/s) | rig.Hand.L.turn_deg | 35, 53–54, 56–60 | 53 | 6.8763 | 930.73 | 450 |
| 59 | reversal | rig.Hand.L.turn_deg | 35 | 35 | -6.7893 | 15.658 | 15 |
| 60 | change | rig.Hand.L.turn_deg | 53–54, 56 | 53 | 0.22921 | 31.024 | 15 |
| 61 | step | rig.Hand.L.turn_deg | 53 | 53 | -0.052975 | 22.367 | 15 |
| 62 | angular speed (deg/s) | rig.Hand.R.turn_deg | 57 | 57 | 370.81 | 494.47 | 450 |
| 63 | change | rig.Hem.R.socket | 29–34 | 31 | 0.22139 | 0.10393 | 0.05 |
| 64 | change | rig.Pelvis.socket | 56–60 | 58 | 0.33558 | 0.21481 | 0.05 |
| 65 | step | rig.Pelvis.socket | 56–57 | 56 | -0.02047 | -0.073485 | 0.05 |
| 66 | change | rig.Satchel.socket | 31–35, 56–58 | 57 | 0.50925 | 0.37314 | 0.05 |
| 67 | step | rig.Satchel.socket | 56–57 | 56 | -0.020095 | -0.084516 | 0.05 |
| 68 | reversal | rig.Satchel.socket | 60 | 60 | -0.040017 | 0.034671 | 0.05 |
| 69 | angular speed (deg/s) | rig.Shin.L.turn_deg | 44, 59 | 44 | 677.81 | 677.81 | 450 |
| 70 | reversal | rig.Shin.L.turn_deg | 60 | 60 | 8.074 | -9.92 | 15 |
| 71 | angular speed (deg/s) | rig.Shin.R.turn_deg | 43–44, 58–59 | 44 | 542.45 | 542.45 | 450 |
| 72 | change | rig.Shoulder.L.socket | 56–75 | 67 | 1.7882e-07 | 0.14448 | 0.05 |
| 73 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 34–36, 42–45 | 44 | 662.26 | 712.55 | 450 |
| 74 | reversal | rig.Thigh.L.turn_deg | 60 | 60 | 7.1192 | -8.7029 | 15 |
| 75 | shared risk | upper.collar.intersects.tunic | 21–44 | 21 | 1 | 1 | 0.5 |
| 76 | change | upper.collar.intersects.tunic | 45, 56–75 | 45 | 1 | 0 | 0.5 |
| 77 | step | upper.collar.intersects.tunic | 45, 56 | 45 | 0 | -1 | 0.5 |
| 78 | new risk | upper.collar.intersects.tunic | 56–75 | 56 | 0 | 1 | 0.5 |
| 79 | change | upper.cuff.R.intersects.hood | 41 | 41 | 1 | 0 | 0.5 |
| 80 | change | upper.eye.L.center_x | 24–26, 40–41, 54–55, 69–75 | 41 | 0.4867 | 0.54874 | 0.04 |
| 81 | step | upper.eye.L.center_x | 42 | 42 | -0.012216 | -0.05113 | 0.04 |
| 82 | change | upper.eye.L.center_y | 23–29, 55–64 | 27 | 0.74778 | 0.82498 | 0.04 |
| 83 | change | upper.eye.L.span_y | 28–32, 50–54 | 52 | 0.50707 | 0.093689 | 0.060848 |
| 84 | step | upper.eye.L.span_y | 28–33, 50–55 | 54 | 1.3051e-08 | 0.1608 | 0.060848 |
| 85 | change | upper.eye.R.center_x | 29–31, 54–55, 58, 68–75 | 75 | -0.53016 | -0.61332 | 0.04 |
| 86 | change | upper.eye.R.center_y | 23–29, 55–64 | 27 | 0.74752 | 0.82498 | 0.04 |
| 87 | change | upper.eye.R.span_y | 28–32, 50–54 | 30 | 0.5109 | 0.093377 | 0.061309 |
| 88 | step | upper.eye.R.span_y | 28–33, 50–55 | 54 | 1.278e-08 | 0.1608 | 0.060848 |
| 89 | change | upper.grip.intersects.hood | 54–58 | 54 | 0 | 1 | 0.5 |
| 90 | new risk | upper.grip.intersects.hood | 54–58 | 54 | 0 | 1 | 0.5 |
| 91 | step | upper.grip.intersects.hood | 54, 59 | 54 | 0 | 1 | 0.5 |
| 92 | change | upper.guard.intersects.hood | 54–57 | 54 | 0 | 1 | 0.5 |
| 93 | new risk | upper.guard.intersects.hood | 54–57 | 54 | 0 | 1 | 0.5 |
| 94 | step | upper.guard.intersects.hood | 54, 58 | 54 | 0 | 1 | 0.5 |
| 95 | change | upper.satchel.intersects.tunic | 57 | 57 | 1 | 0 | 0.5 |
| 96 | step | upper.satchel.intersects.tunic | 57 | 57 | 0 | -1 | 0.5 |
| 97 | change | upper.scarf.high.intersects.hood | 24–30, 64–75 | 24 | 0 | 1 | 0.5 |
| 98 | new risk | upper.scarf.high.intersects.hood | 24–30, 64–75 | 24 | 0 | 1 | 0.5 |
| 99 | step | upper.scarf.high.intersects.hood | 24, 31, 64 | 24 | 0 | 1 | 0.5 |
| 100 | change | upper.strap.front.center_x | 29, 36, 41, 45, 54–70 | 56 | 0.0071946 | 0.12899 | 0.04 |
| 101 | reversal | upper.strap.front.center_x | 36 | 36 | 0.029169 | -0.040519 | 0.04 |
| 102 | step | upper.strap.front.center_x | 37, 41, 45, 55–56 | 41 | 0.026334 | 0.071647 | 0.046334 |
| 103 | change | upper.strap.front.center_y | 29–31, 36, 41, 62–66, 70 | 29 | 0.58965 | 0.53529 | 0.04 |
| 104 | step | upper.strap.front.center_y | 41 | 41 | 0.030694 | 0.069585 | 0.050694 |
| 105 | change | upper.strap.front.intersects.strap.rear | 40 | 40 | 1 | 0 | 0.5 |
| 106 | step | upper.strap.front.intersects.strap.rear | 40–41 | 40 | 0 | -1 | 0.5 |
| 107 | change | upper.strap.front.max_edge | 25, 35, 40, 58–74 | 40 | 0.059812 | 0.14015 | 0.015 |
| 108 | step | upper.strap.front.max_edge | 26, 36, 75 | 36 | -0.0058461 | -0.063544 | 0.019747 |
| 109 | reversal | upper.strap.front.max_edge | 35, 40–41 | 40 | -0.0098153 | 0.071099 | 0.017407 |
| 110 | change | upper.strap.front.span_y | 58 | 58 | 0.99902 | 1.1347 | 0.11988 |
| 111 | change | upper.strap.front.span_z | 57–58 | 58 | 0.70851 | 0.80374 | 0.085021 |
| 112 | step | upper.strap.front.span_z | 57 | 57 | 0.0062546 | 0.078895 | 0.077288 |
| 113 | change | upper.strap.rear.center_x | 55–58 | 57 | -0.44389 | -0.32169 | 0.04 |
| 114 | reversal | upper.strap.rear.center_x | 57 | 57 | -0.019921 | 0.14291 | 0.04 |
| 115 | reversal | upper.strap.rear.center_y | 57 | 57 | -0.01495 | 0.036927 | 0.04 |
| 116 | change | upper.strap.rear.center_z | 57–58 | 57 | 0.0072996 | -0.10562 | 0.04 |
| 117 | reversal | upper.strap.rear.center_z | 57, 59 | 57 | 0.047803 | -0.10088 | 0.04 |
| 118 | reversal | upper.strap.rear.max_edge | 37 | 37 | -0.0059959 | 0.012517 | 0.015 |
| 119 | change | upper.strap.rear.max_edge | 55, 61–62 | 61 | 0.047363 | 0.066693 | 0.015 |
| 120 | step | upper.strap.rear.max_edge | 57 | 57 | -0.013565 | -0.027685 | 0.026564 |
| 121 | change | upper.tip.intersects.hood | 54–57 | 54 | 0 | 1 | 0.5 |
| 122 | new risk | upper.tip.intersects.hood | 54–57 | 54 | 0 | 1 | 0.5 |
| 123 | step | upper.tip.intersects.hood | 54, 58 | 54 | 0 | 1 | 0.5 |
