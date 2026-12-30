# Whole-body comparison

Frames 1–55 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-000.blend

Candidate ..\..\reach-working-attention-000.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 35–55 | 43 | 0.3021 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 12–13, 43 | 13 | 0.076606 | 0.031909 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 14 | 14 | 0.010234 | 0.063623 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 10–14, 40–55 | 11 | 126.87 | 152.17 | 15 |
| 5 | change | arm.L.elbow_z | 9–11, 13, 15–16, 34–55 | 43 | 2.0532 | 2.3398 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 12–15 | 13 | 0.070656 | -0.032486 | 0.05 |
| 7 | step | arm.L.elbow_z | 17 | 17 | -0.023536 | -0.059958 | 0.05 |
| 8 | change | arm.L.shoulder_offset | 36–55 | 48 | 3.7253e-09 | 0.14448 | 0.055 |
| 9 | change | arm.L.sleeve_50_area | 47–55 | 55 | 0.21881 | 0.25432 | 0.03501 |
| 10 | change | arm.L.sleeve_80_area | 13 | 13 | 0.1761 | 0.20749 | 0.028177 |
| 11 | step | arm.L.sleeve_80_area | 14 | 14 | -3.8876e-05 | -0.031293 | 0.028177 |
| 12 | change | arm.L.sleeve_80_fallback | 13 | 13 | 1 | 0 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 14 | 14 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 13 | 13 | 27.264 | 6.2722 | 18 |
| 15 | step | arm.L.wrist_angle_deg | 14 | 14 | 4.639 | 26.982 | 18 |
| 16 | change | arm.L.wrist_z | 8–13, 15–16, 33–55 | 43 | 1.8376 | 2.6384 | 0.05 |
| 17 | step | arm.L.wrist_z | 13–14, 17, 33–36 | 34 | 0.00020599 | 0.10853 | 0.05 |
| 18 | reversal | arm.L.wrist_z | 37–41 | 37 | -0.0058959 | 0.097025 | 0.05 |
| 19 | angular speed (deg/s) | arm.R.elbow_angle_deg | 37 | 37 | 203.1 | 488.21 | 450 |
| 20 | step | arm.R.elbow_angle_deg | 37 | 37 | 6.7698 | 16.274 | 15 |
| 21 | change | arm.R.elbow_z | 7–10, 36–39 | 37 | 1.7109 | 1.8236 | 0.05 |
| 22 | reversal | arm.R.elbow_z | 36 | 36 | -0.0092452 | 0.073622 | 0.05 |
| 23 | step | arm.R.elbow_z | 37 | 37 | 0.074048 | 0.12035 | 0.099048 |
| 24 | change | arm.R.sleeve_80_area | 37 | 37 | 0.17614 | 0.20881 | 0.028183 |
| 25 | step | arm.R.sleeve_80_area | 37 | 37 | 5.2334e-05 | 0.032698 | 0.028183 |
| 26 | reversal | arm.R.sleeve_80_area | 38 | 38 | 0.022751 | -0.012533 | 0.031823 |
| 27 | change | arm.R.sleeve_80_fallback | 34, 37 | 34 | 0 | 1 | 0.5 |
| 28 | step | arm.R.sleeve_80_fallback | 34, 37 | 34 | 0 | 1 | 0.5 |
| 29 | change | arm.R.wrist_z | 4–10, 41–42 | 8 | 2.3427 | 2.5341 | 0.05 |
| 30 | reversal | arm.R.wrist_z | 4, 10–11, 30 | 4 | -0.076123 | 0.055894 | 0.05 |
| 31 | step | arm.R.wrist_z | 12, 37 | 12 | -0.011463 | -0.058641 | 0.05 |
| 32 | change | boot.L.sole.ground_z | 36–38 | 37 | 0.083452 | 0.040399 | 0.015 |
| 33 | step | boot.L.sole.ground_z | 36–37 | 36 | -0.0073901 | -0.027785 | 0.015 |
| 34 | change | boot.L.sole.top_z | 36–38 | 37 | 0.1619 | 0.11884 | 0.015 |
| 35 | step | boot.L.sole.top_z | 36–37 | 36 | -0.0073901 | -0.027785 | 0.015 |
| 36 | change | boot.L.sole.world_x | 36–38 | 37 | 0.73675 | 0.77201 | 0.015 |
| 37 | step | boot.L.sole.world_x | 36 | 36 | 0.0085196 | 0.028883 | 0.01602 |
| 38 | unverified | hips.hem.depth | 23–26 | 23 | unknown | unknown | unknown |
| 39 | change | hips.hem.drop.right_front | 9–14 | 12 | 0.35734 | 0.43779 | 0.04 |
| 40 | unverified | hips.hem.min_radius | 23–26 | 23 | unknown | unknown | unknown |
| 41 | unverified | hips.hem.off_center | 23–26 | 23 | unknown | unknown | unknown |
| 42 | unverified | hips.hem.width | 23–26 | 23 | unknown | unknown | unknown |
| 43 | change | leg.L.calf.min_radius | 10–13 | 11 | 0.19844 | 0.24255 | 0.027782 |
| 44 | change | leg.R.calf.min_radius | 37–40 | 39 | 0.15966 | 0.2288 | 0.022352 |
| 45 | step | leg.R.calf.min_radius | 37–39 | 38 | 0.029234 | 0.055878 | 0.039234 |
| 46 | change | leg.R.calf.off_center | 39 | 39 | 0.18307 | 0.11793 | 0.05 |
| 47 | change | leg.R.calf.width | 35 | 35 | 0.43844 | 0.63076 | 0.043844 |
| 48 | step | leg.R.calf.width | 35 | 35 | 0.00034799 | 0.19266 | 0.043844 |
| 49 | change | leg.R.cuff_overlap | 37–38 | 38 | 0.32387 | 0.25941 | 0.04 |
| 50 | step | leg.R.cuff_overlap | 37 | 37 | -0.017162 | -0.054934 | 0.04 |
| 51 | reversal | leg.R.thigh.depth | 39 | 39 | -0.054549 | 0.035813 | 0.075741 |
| 52 | new risk | rig.Elbow.L.turn_deg | 14 | 14 | 28.951 | 36.481 | 35 |
| 53 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 14–16, 24, 33–34, 36–38 | 14 | 868.54 | 1094.4 | 450 |
| 54 | step | rig.Elbow.L.turn_deg | 14, 33 | 14 | 7.0932 | 26.871 | 15 |
| 55 | change | rig.Elbow.L.turn_deg | 33–34 | 33 | 0.31048 | 28.142 | 15 |
| 56 | reversal | rig.Elbow.R.turn_deg | 31 | 31 | 5.9121 | -9.8773 | 15 |
| 57 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 36 | 36 | 340.9 | 485.14 | 450 |
| 58 | angular speed (deg/s) | rig.Hand.L.turn_deg | 15, 33–34, 36–40 | 33 | 9.3307 | 929.4 | 450 |
| 59 | reversal | rig.Hand.L.turn_deg | 15 | 15 | -6.2678 | 16.26 | 15 |
| 60 | change | rig.Hand.L.turn_deg | 33–34, 36 | 33 | 0.31102 | 30.98 | 15 |
| 61 | step | rig.Hand.L.turn_deg | 33 | 33 | -0.17077 | 22.319 | 15 |
| 62 | angular speed (deg/s) | rig.Hand.R.turn_deg | 37 | 37 | 377.8 | 498.22 | 450 |
| 63 | change | rig.Hem.R.socket | 9–14 | 11 | 0.21152 | 0.091074 | 0.05 |
| 64 | change | rig.Pelvis.socket | 36–40 | 38 | 0.34594 | 0.22195 | 0.05 |
| 65 | step | rig.Pelvis.socket | 36–37 | 36 | -0.020822 | -0.075742 | 0.05 |
| 66 | change | rig.Satchel.socket | 11–15, 36–38 | 37 | 0.49756 | 0.35919 | 0.05 |
| 67 | step | rig.Satchel.socket | 36–37 | 36 | -0.02158 | -0.087393 | 0.05 |
| 68 | reversal | rig.Satchel.socket | 40 | 40 | -0.028635 | 0.044079 | 0.05 |
| 69 | angular speed (deg/s) | rig.Shin.L.turn_deg | 24 | 24 | 626.56 | 626.56 | 450 |
| 70 | angular speed (deg/s) | rig.Shin.R.turn_deg | 23–24, 37–39 | 24 | 542.73 | 542.73 | 450 |
| 71 | change | rig.Shoulder.L.socket | 36–55 | 48 | 3.7253e-09 | 0.14448 | 0.05 |
| 72 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 14–15, 22–24 | 14 | 824.55 | 728.46 | 450 |
| 73 | shared risk | upper.collar.intersects.tunic | 1–24 | 1 | 1 | 1 | 0.5 |
| 74 | change | upper.collar.intersects.tunic | 25, 36–55 | 25 | 1 | 0 | 0.5 |
| 75 | step | upper.collar.intersects.tunic | 25, 36 | 25 | 0 | -1 | 0.5 |
| 76 | new risk | upper.collar.intersects.tunic | 36–55 | 36 | 0 | 1 | 0.5 |
| 77 | change | upper.eye.L.center_x | 21, 34 | 21 | 0.51321 | 0.56929 | 0.04 |
| 78 | step | upper.eye.L.center_x | 22 | 22 | -0.012213 | -0.046437 | 0.04 |
| 79 | change | upper.eye.L.center_y | 3–9, 34–38, 41–44 | 7 | 0.7505 | 0.82498 | 0.04 |
| 80 | change | upper.eye.L.span_y | 8–12, 37 | 10 | 0.48213 | 0.093377 | 0.057856 |
| 81 | step | upper.eye.L.span_y | 8–13, 38 | 9 | -0.0092936 | -0.15669 | 0.058778 |
| 82 | change | upper.eye.R.center_x | 3–11, 34, 37–47 | 38 | -0.51047 | -0.61333 | 0.04 |
| 83 | reversal | upper.eye.R.center_x | 12 | 12 | -0.016439 | 0.026819 | 0.04 |
| 84 | change | upper.eye.R.center_y | 3–9, 34–38, 41–44 | 7 | 0.74978 | 0.82498 | 0.04 |
| 85 | change | upper.eye.R.span_y | 8–12 | 10 | 0.51311 | 0.093377 | 0.061573 |
| 86 | step | upper.eye.R.span_y | 8–13, 37–38 | 9 | 0.00031612 | -0.15669 | 0.061635 |
| 87 | change | upper.grip.intersects.hood | 34–37 | 34 | 0 | 1 | 0.5 |
| 88 | new risk | upper.grip.intersects.hood | 34–37 | 34 | 0 | 1 | 0.5 |
| 89 | step | upper.grip.intersects.hood | 34, 38 | 34 | 0 | 1 | 0.5 |
| 90 | change | upper.guard.intersects.hood | 34–37 | 34 | 0 | 1 | 0.5 |
| 91 | new risk | upper.guard.intersects.hood | 34–37 | 34 | 0 | 1 | 0.5 |
| 92 | step | upper.guard.intersects.hood | 34, 38 | 34 | 0 | 1 | 0.5 |
| 93 | change | upper.satchel.intersects.tunic | 37 | 37 | 1 | 0 | 0.5 |
| 94 | step | upper.satchel.intersects.tunic | 37 | 37 | 0 | -1 | 0.5 |
| 95 | change | upper.scarf.high.intersects.hood | 4–10, 41–55 | 4 | 0 | 1 | 0.5 |
| 96 | new risk | upper.scarf.high.intersects.hood | 4–10, 41–55 | 4 | 0 | 1 | 0.5 |
| 97 | step | upper.scarf.high.intersects.hood | 4, 11, 41 | 4 | 0 | 1 | 0.5 |
| 98 | change | upper.strap.front.center_x | 14–15, 25, 32–33, 35–39, 41, 47–49, 51–52 | 36 | -0.01457 | 0.10105 | 0.04 |
| 99 | reversal | upper.strap.front.center_x | 14 | 14 | -0.048162 | 0.0080044 | 0.04 |
| 100 | step | upper.strap.front.center_x | 16, 20, 25, 36 | 36 | 0.043694 | 0.093757 | 0.063694 |
| 101 | change | upper.strap.front.center_y | 14–15, 49, 51–52 | 14 | 0.60965 | 0.66602 | 0.04 |
| 102 | reversal | upper.strap.front.center_y | 14 | 14 | -0.038318 | 0.012407 | 0.04 |
| 103 | step | upper.strap.front.center_y | 16, 20, 25 | 20 | 0.057429 | 0.097292 | 0.077429 |
| 104 | change | upper.strap.front.intersects.strap.rear | 8–9, 14, 17, 21–22 | 8 | 0 | 1 | 0.5 |
| 105 | step | upper.strap.front.intersects.strap.rear | 10, 14–15, 18, 23 | 10 | 0 | -1 | 0.5 |
| 106 | reversal | upper.strap.front.intersects.strap.rear | 22 | 22 | 1 | -1 | 0.5 |
| 107 | change | upper.strap.front.max_edge | 12–14, 16, 38–40, 42–44, 49–54 | 16 | 0.066786 | 0.13137 | 0.016696 |
| 108 | reversal | upper.strap.front.max_edge | 15 | 15 | -0.025074 | 0.022471 | 0.036864 |
| 109 | step | upper.strap.front.max_edge | 17, 55 | 17 | -0.0055592 | -0.069222 | 0.016696 |
| 110 | change | upper.strap.front.span_y | 38–39 | 38 | 0.99591 | 1.1432 | 0.11951 |
| 111 | change | upper.strap.front.span_z | 38 | 38 | 0.68103 | 0.76974 | 0.081724 |
| 112 | change | upper.strap.rear.center_x | 37–38, 41 | 37 | -0.44115 | -0.30178 | 0.04 |
| 113 | step | upper.strap.rear.center_x | 37 | 37 | 0.0044058 | 0.15138 | 0.04 |
| 114 | reversal | upper.strap.rear.center_y | 37 | 37 | -0.010094 | 0.038907 | 0.04 |
| 115 | change | upper.strap.rear.center_z | 36–38 | 37 | -0.0093219 | -0.11629 | 0.04 |
| 116 | reversal | upper.strap.rear.center_z | 36–37, 39 | 37 | 0.045817 | -0.10183 | 0.04 |
| 117 | change | upper.strap.rear.max_edge | 35, 39–41 | 40 | 0.066849 | 0.038793 | 0.016712 |
| 118 | step | upper.strap.rear.max_edge | 39 | 39 | -0.0036543 | -0.02601 | 0.016275 |
| 119 | change | upper.tip.intersects.hood | 34–37 | 34 | 0 | 1 | 0.5 |
| 120 | new risk | upper.tip.intersects.hood | 34–37 | 34 | 0 | 1 | 0.5 |
| 121 | step | upper.tip.intersects.hood | 34, 38 | 34 | 0 | 1 | 0.5 |
