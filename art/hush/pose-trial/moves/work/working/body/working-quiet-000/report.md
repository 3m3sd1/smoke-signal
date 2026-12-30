# Whole-body comparison

Frames 1–55 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-000.blend

Candidate ..\..\reach-working-quiet-000.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 35–55 | 43 | 0.47799 | 0.3021 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 12–13, 43 | 13 | 0.031909 | 0.076606 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 10–14, 40–55 | 11 | 152.17 | 126.87 | 15 |
| 4 | change | arm.L.elbow_z | 9–11, 13, 15–16, 34–55 | 43 | 2.3398 | 2.0532 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 12–15 | 13 | -0.032486 | 0.070656 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 36–55 | 48 | 0.14448 | 3.7253e-09 | 0.055 |
| 7 | step | arm.L.sleeve_80_area | 13 | 13 | -0.00012507 | -0.042321 | 0.033219 |
| 8 | change | arm.L.sleeve_80_fallback | 13 | 13 | 0 | 1 | 0.5 |
| 9 | step | arm.L.sleeve_80_fallback | 13 | 13 | 0 | 1 | 0.5 |
| 10 | change | arm.L.wrist_angle_deg | 13 | 13 | 6.2722 | 27.264 | 18 |
| 11 | change | arm.L.wrist_z | 8–13, 15–16, 33–55 | 43 | 2.6384 | 1.8376 | 0.05 |
| 12 | step | arm.L.wrist_z | 15 | 15 | -0.015645 | -0.057192 | 0.05 |
| 13 | reversal | arm.L.wrist_z | 37–41 | 37 | 0.097025 | -0.0058959 | 0.05 |
| 14 | angular speed (deg/s) | arm.R.elbow_angle_deg | 38 | 38 | 374.63 | 504.48 | 450 |
| 15 | change | arm.R.elbow_z | 7–10, 36–39 | 37 | 1.8236 | 1.7109 | 0.05 |
| 16 | reversal | arm.R.elbow_z | 36 | 36 | 0.073622 | -0.0092452 | 0.05 |
| 17 | step | arm.R.elbow_z | 39–41 | 40 | 0.048774 | 0.086872 | 0.073774 |
| 18 | reversal | arm.R.sleeve_80_area | 38 | 38 | -0.012533 | 0.022751 | 0.033409 |
| 19 | change | arm.R.sleeve_80_fallback | 34, 37 | 34 | 1 | 0 | 0.5 |
| 20 | step | arm.R.sleeve_80_fallback | 35, 38 | 35 | 0 | 1 | 0.5 |
| 21 | change | arm.R.wrist_z | 4–10, 41–42 | 8 | 2.5341 | 2.3427 | 0.05 |
| 22 | reversal | arm.R.wrist_z | 4, 10–11, 30 | 4 | 0.055894 | -0.076123 | 0.05 |
| 23 | step | arm.R.wrist_z | 39 | 39 | 0.037868 | 0.071446 | 0.062868 |
| 24 | change | boot.L.sole.ground_z | 36–38 | 37 | 0.040399 | 0.083452 | 0.015 |
| 25 | step | boot.L.sole.ground_z | 39 | 39 | 4.7683e-07 | -0.040317 | 0.015 |
| 26 | change | boot.L.sole.top_z | 36–38 | 37 | 0.11884 | 0.1619 | 0.015 |
| 27 | step | boot.L.sole.top_z | 39 | 39 | 4.2073e-07 | -0.040317 | 0.015 |
| 28 | change | boot.L.sole.world_x | 36–38 | 37 | 0.77201 | 0.73675 | 0.015 |
| 29 | step | boot.L.sole.world_x | 38–39 | 39 | 1.7432e-08 | 0.023039 | 0.015 |
| 30 | unverified | hips.hem.depth | 23–26 | 23 | unknown | unknown | unknown |
| 31 | change | hips.hem.drop.right_front | 9–14 | 12 | 0.43779 | 0.35734 | 0.04 |
| 32 | unverified | hips.hem.min_radius | 23–26 | 23 | unknown | unknown | unknown |
| 33 | unverified | hips.hem.off_center | 23–26 | 23 | unknown | unknown | unknown |
| 34 | unverified | hips.hem.width | 23–26 | 23 | unknown | unknown | unknown |
| 35 | change | leg.L.calf.min_radius | 10–12 | 11 | 0.24255 | 0.19844 | 0.033957 |
| 36 | change | leg.R.calf.min_radius | 37–39 | 39 | 0.2288 | 0.15966 | 0.032032 |
| 37 | step | leg.R.calf.min_radius | 40 | 40 | 0.033265 | 0.068943 | 0.051609 |
| 38 | change | leg.R.calf.off_center | 39 | 39 | 0.11793 | 0.18307 | 0.05 |
| 39 | step | leg.R.calf.off_center | 40 | 40 | -0.031965 | -0.064678 | 0.056965 |
| 40 | change | leg.R.calf.width | 35 | 35 | 0.63076 | 0.43844 | 0.063076 |
| 41 | step | leg.R.calf.width | 36 | 36 | -0.0020157 | 0.19241 | 0.063076 |
| 42 | change | leg.R.cuff_overlap | 37–38 | 38 | 0.25941 | 0.32387 | 0.04 |
| 43 | step | leg.R.cuff_overlap | 39 | 39 | -1.8032e-08 | -0.064466 | 0.04 |
| 44 | reversal | leg.R.thigh.depth | 39 | 39 | 0.035813 | -0.054549 | 0.073863 |
| 45 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 12–14, 24 | 14 | 1094.4 | 868.54 | 450 |
| 46 | step | rig.Elbow.L.turn_deg | 12 | 12 | 2.6932 | 16.901 | 15 |
| 47 | change | rig.Elbow.L.turn_deg | 33–34 | 33 | 28.142 | 0.31048 | 15 |
| 48 | reversal | rig.Elbow.R.turn_deg | 31 | 31 | -9.8773 | 5.9121 | 15 |
| 49 | angular speed (deg/s) | rig.Hand.L.turn_deg | 13 | 13 | 62.033 | 459.88 | 450 |
| 50 | reversal | rig.Hand.L.turn_deg | 15 | 15 | 16.26 | -6.2678 | 15 |
| 51 | change | rig.Hand.L.turn_deg | 33–34, 36 | 33 | 30.98 | 0.31102 | 15 |
| 52 | angular speed (deg/s) | rig.Hand.R.turn_deg | 38 | 38 | 384.6 | 473.97 | 450 |
| 53 | change | rig.Hem.R.socket | 9–14 | 11 | 0.091074 | 0.21152 | 0.05 |
| 54 | step | rig.Hem.R.socket | 10 | 10 | 0.0065059 | 0.050551 | 0.05 |
| 55 | change | rig.Pelvis.socket | 36–40 | 38 | 0.22195 | 0.34594 | 0.05 |
| 56 | step | rig.Pelvis.socket | 40–41 | 40 | -0.058389 | -0.10268 | 0.083389 |
| 57 | change | rig.Satchel.socket | 11–15, 36–38 | 37 | 0.35919 | 0.49756 | 0.05 |
| 58 | step | rig.Satchel.socket | 39 | 39 | -0.027994 | -0.12537 | 0.052994 |
| 59 | reversal | rig.Satchel.socket | 40 | 40 | 0.044079 | -0.028635 | 0.05 |
| 60 | angular speed (deg/s) | rig.Shin.L.turn_deg | 24 | 24 | 626.56 | 626.56 | 450 |
| 61 | angular speed (deg/s) | rig.Shin.R.turn_deg | 23–24, 38–40 | 24 | 542.73 | 542.73 | 450 |
| 62 | change | rig.Shoulder.L.socket | 36–55 | 48 | 0.14448 | 3.7253e-09 | 0.05 |
| 63 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 12–14, 23–25 | 14 | 728.46 | 824.55 | 450 |
| 64 | shared risk | upper.collar.intersects.tunic | 1–24 | 1 | 1 | 1 | 0.5 |
| 65 | change | upper.collar.intersects.tunic | 25, 36–55 | 25 | 0 | 1 | 0.5 |
| 66 | new risk | upper.collar.intersects.tunic | 25 | 25 | 0 | 1 | 0.5 |
| 67 | step | upper.collar.intersects.tunic | 26 | 26 | 0 | -1 | 0.5 |
| 68 | change | upper.eye.L.center_x | 21, 34 | 21 | 0.56929 | 0.51321 | 0.04 |
| 69 | step | upper.eye.L.center_x | 21 | 21 | -0.031739 | -0.055569 | 0.051739 |
| 70 | change | upper.eye.L.center_y | 3–9, 34–38, 41–44 | 7 | 0.82498 | 0.7505 | 0.04 |
| 71 | change | upper.eye.L.span_y | 8–12 | 10 | 0.093377 | 0.48213 | 0.02 |
| 72 | change | upper.eye.R.center_x | 3–11, 34, 37–47 | 38 | -0.61333 | -0.51047 | 0.04 |
| 73 | reversal | upper.eye.R.center_x | 12 | 12 | 0.026819 | -0.016439 | 0.04 |
| 74 | step | upper.eye.R.center_x | 36–37 | 36 | 0.00015948 | 0.057371 | 0.04 |
| 75 | change | upper.eye.R.center_y | 3–9, 34–38, 41–44 | 7 | 0.82498 | 0.74978 | 0.04 |
| 76 | change | upper.eye.R.span_y | 8–12 | 10 | 0.093377 | 0.51311 | 0.02 |
| 77 | change | upper.grip.intersects.hood | 34–37 | 34 | 1 | 0 | 0.5 |
| 78 | change | upper.guard.intersects.hood | 34–37 | 34 | 1 | 0 | 0.5 |
| 79 | change | upper.satchel.intersects.tunic | 37 | 37 | 0 | 1 | 0.5 |
| 80 | step | upper.satchel.intersects.tunic | 38 | 38 | 0 | -1 | 0.5 |
| 81 | change | upper.scarf.high.intersects.hood | 4–10, 41–55 | 4 | 1 | 0 | 0.5 |
| 82 | change | upper.strap.front.center_x | 14–15, 25, 32–33, 35–39, 41, 47–49, 51–52 | 36 | 0.10105 | -0.01457 | 0.04 |
| 83 | reversal | upper.strap.front.center_x | 14 | 14 | 0.0080044 | -0.048162 | 0.04 |
| 84 | step | upper.strap.front.center_x | 21, 26–27, 38 | 38 | 0.014751 | 0.076384 | 0.04 |
| 85 | change | upper.strap.front.center_y | 14–15, 49, 51–52 | 14 | 0.66602 | 0.60965 | 0.04 |
| 86 | reversal | upper.strap.front.center_y | 14 | 14 | 0.012407 | -0.038318 | 0.04 |
| 87 | step | upper.strap.front.center_y | 21, 26 | 26 | -0.0269 | -0.053884 | 0.0469 |
| 88 | change | upper.strap.front.intersects.strap.rear | 8–9, 14, 17, 21–22 | 8 | 1 | 0 | 0.5 |
| 89 | step | upper.strap.front.intersects.strap.rear | 8, 17, 21 | 8 | 0 | -1 | 0.5 |
| 90 | reversal | upper.strap.front.intersects.strap.rear | 22 | 22 | -1 | 1 | 0.5 |
| 91 | change | upper.strap.front.max_edge | 12–14, 16, 38–40, 42–44, 49–54 | 16 | 0.13137 | 0.066786 | 0.032842 |
| 92 | reversal | upper.strap.front.max_edge | 15 | 15 | 0.022471 | -0.025074 | 0.032485 |
| 93 | step | upper.strap.front.max_edge | 16 | 16 | 0.001429 | -0.055598 | 0.032842 |
| 94 | change | upper.strap.front.span_y | 38 | 38 | 1.1432 | 0.99591 | 0.13719 |
| 95 | change | upper.strap.rear.center_x | 37–38, 41 | 37 | -0.30178 | -0.44115 | 0.04 |
| 96 | step | upper.strap.rear.center_x | 38–39 | 38 | 0.065269 | 0.15219 | 0.085269 |
| 97 | reversal | upper.strap.rear.center_y | 37 | 37 | 0.038907 | -0.010094 | 0.04 |
| 98 | step | upper.strap.rear.center_y | 38 | 38 | 0.0071832 | 0.040463 | 0.04 |
| 99 | change | upper.strap.rear.center_z | 36–38 | 37 | -0.11629 | -0.0093219 | 0.04 |
| 100 | reversal | upper.strap.rear.center_z | 36–37, 39 | 37 | -0.10183 | 0.045817 | 0.04 |
| 101 | step | upper.strap.rear.center_z | 38 | 38 | -0.055708 | -0.10773 | 0.075708 |
| 102 | change | upper.strap.rear.max_edge | 35–36, 39–41 | 35 | 0.10276 | 0.14252 | 0.025691 |
| 103 | step | upper.strap.rear.max_edge | 36–37, 42 | 42 | 0.00061897 | -0.024943 | 0.015 |
| 104 | change | upper.tip.intersects.hood | 34–37 | 34 | 1 | 0 | 0.5 |
