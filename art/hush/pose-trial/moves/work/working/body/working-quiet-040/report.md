# Whole-body comparison

Frames 41–95 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-040.blend

Candidate ..\..\reach-working-quiet-040.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 75–95 | 83 | 0.47799 | 0.30219 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 52–53 | 53 | 0.030257 | 0.076874 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 50–54, 81–95 | 51 | 151.91 | 127.26 | 15 |
| 4 | change | arm.L.elbow_z | 49–51, 53, 55–56, 74–95 | 83 | 2.4943 | 2.1889 | 0.05 |
| 5 | reversal | arm.L.elbow_z | 52–55 | 53 | -0.03328 | 0.076664 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 76–95 | 89 | 0.14448 | 1.3039e-08 | 0.055 |
| 7 | step | arm.L.sleeve_80_area | 53 | 53 | -0.00022045 | -0.040071 | 0.033272 |
| 8 | change | arm.L.sleeve_80_fallback | 53 | 53 | 0 | 1 | 0.5 |
| 9 | step | arm.L.sleeve_80_fallback | 53 | 53 | 0 | 1 | 0.5 |
| 10 | change | arm.L.wrist_angle_deg | 53 | 53 | 5.0678 | 27.352 | 18 |
| 11 | reversal | arm.L.wrist_angle_deg | 53 | 53 | -6.1674 | 11.833 | 18 |
| 12 | change | arm.L.wrist_z | 48–53, 55–56, 73–95 | 83 | 2.8168 | 2.0191 | 0.05 |
| 13 | step | arm.L.wrist_z | 55 | 55 | -0.022531 | -0.055619 | 0.05 |
| 14 | change | arm.R.elbow_angle_deg | 44–48 | 45 | 137.41 | 172 | 15 |
| 15 | reversal | arm.R.elbow_angle_deg | 44–45 | 44 | -8.6199 | 8.4411 | 15 |
| 16 | angular speed (deg/s) | arm.R.elbow_angle_deg | 78 | 78 | 362.4 | 457.89 | 450 |
| 17 | change | arm.R.elbow_z | 48–50, 76–79 | 77 | 1.7834 | 1.6892 | 0.05 |
| 18 | reversal | arm.R.elbow_z | 76 | 76 | 0.060374 | -0.013419 | 0.05 |
| 19 | step | arm.R.elbow_z | 79–80 | 80 | 0.037845 | 0.069664 | 0.062845 |
| 20 | change | arm.R.sleeve_80_fallback | 74 | 74 | 1 | 0 | 0.5 |
| 21 | step | arm.R.sleeve_80_fallback | 75 | 75 | 0 | 1 | 0.5 |
| 22 | change | arm.R.wrist_z | 44–51, 68, 75, 81–82 | 49 | 2.6243 | 2.4554 | 0.05 |
| 23 | reversal | arm.R.wrist_z | 44 | 44 | 0.0429 | -0.063006 | 0.05 |
| 24 | step | arm.R.wrist_z | 69–70, 79 | 79 | 0.025537 | 0.060877 | 0.050537 |
| 25 | change | boot.L.sole.ground_z | 76–79 | 77 | 0.051643 | 0.0822 | 0.015 |
| 26 | step | boot.L.sole.ground_z | 79–80 | 80 | -0.0036384 | -0.018861 | 0.015 |
| 27 | change | boot.L.sole.top_z | 76–79 | 77 | 0.13009 | 0.16064 | 0.015 |
| 28 | step | boot.L.sole.top_z | 79–80 | 80 | -0.0036384 | -0.018862 | 0.015 |
| 29 | change | boot.L.sole.world_x | 76–78 | 77 | 0.76317 | 0.73421 | 0.015 |
| 30 | step | boot.L.sole.world_x | 78–79 | 79 | 0.009783 | 0.02068 | 0.017283 |
| 31 | unverified | hips.hem.depth | 62–67 | 62 | unknown | unknown | unknown |
| 32 | change | hips.hem.drop.right_front | 49–54 | 51 | 0.45792 | 0.38336 | 0.04 |
| 33 | unverified | hips.hem.min_radius | 62–67 | 62 | unknown | unknown | unknown |
| 34 | unverified | hips.hem.off_center | 62–67 | 62 | unknown | unknown | unknown |
| 35 | unverified | hips.hem.width | 62–67 | 62 | unknown | unknown | unknown |
| 36 | change | leg.L.calf.min_radius | 50–53 | 51 | 0.23973 | 0.19475 | 0.033562 |
| 37 | change | leg.R.calf.min_radius | 77–79 | 79 | 0.22666 | 0.1587 | 0.031733 |
| 38 | step | leg.R.calf.min_radius | 80 | 80 | 0.033489 | 0.067277 | 0.0517 |
| 39 | change | leg.R.calf.off_center | 79 | 79 | 0.12483 | 0.18129 | 0.05 |
| 40 | change | leg.R.cuff_overlap | 77–78 | 78 | 0.25941 | 0.32033 | 0.04 |
| 41 | step | leg.R.cuff_overlap | 79 | 79 | 9.2784e-08 | -0.060926 | 0.04 |
| 42 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 52–54, 64 | 54 | 1107.9 | 778.35 | 450 |
| 43 | step | rig.Elbow.L.turn_deg | 52 | 52 | 2.781 | 15.539 | 15 |
| 44 | change | rig.Elbow.L.turn_deg | 53, 73–74 | 73 | 27.946 | 0.15964 | 15 |
| 45 | reversal | rig.Hand.L.turn_deg | 55 | 55 | 15.523 | -6.2914 | 15 |
| 46 | change | rig.Hand.L.turn_deg | 73–74, 76 | 73 | 31.146 | 0.17513 | 15 |
| 47 | angular speed (deg/s) | rig.Hand.R.turn_deg | 78 | 78 | 395.4 | 452.62 | 450 |
| 48 | change | rig.Hem.R.socket | 49–54 | 51 | 0.11121 | 0.2211 | 0.05 |
| 49 | change | rig.Pelvis.socket | 76–80 | 78 | 0.20067 | 0.31574 | 0.05 |
| 50 | step | rig.Pelvis.socket | 80–81 | 80 | -0.058244 | -0.097999 | 0.083244 |
| 51 | change | rig.Satchel.socket | 52–54, 76–79 | 77 | 0.38675 | 0.52056 | 0.05 |
| 52 | step | rig.Satchel.socket | 79 | 79 | -0.05477 | -0.13036 | 0.07977 |
| 53 | reversal | rig.Satchel.socket | 80 | 80 | 0.023349 | -0.056379 | 0.05 |
| 54 | angular speed (deg/s) | rig.Shin.L.turn_deg | 64 | 64 | 650.24 | 650.24 | 450 |
| 55 | angular speed (deg/s) | rig.Shin.R.turn_deg | 63–64, 79 | 63 | 529.26 | 529.26 | 450 |
| 56 | change | rig.Shoulder.L.socket | 76–95 | 89 | 0.14448 | 1.3039e-08 | 0.05 |
| 57 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 52–54, 63–65 | 54 | 720.14 | 727.54 | 450 |
| 58 | shared risk | upper.collar.intersects.tunic | 41–65 | 41 | 1 | 1 | 0.5 |
| 59 | change | upper.collar.intersects.tunic | 76–95 | 76 | 1 | 0 | 0.5 |
| 60 | change | upper.cuff.R.intersects.hood | 61–62 | 61 | 0 | 1 | 0.5 |
| 61 | new risk | upper.cuff.R.intersects.hood | 61–62 | 61 | 0 | 1 | 0.5 |
| 62 | step | upper.cuff.R.intersects.hood | 61, 63 | 61 | 0 | 1 | 0.5 |
| 63 | change | upper.eye.L.center_x | 60–61, 74, 86–95 | 61 | 0.55285 | 0.49304 | 0.04 |
| 64 | change | upper.eye.L.center_y | 43–49, 75–83 | 47 | 0.82498 | 0.74753 | 0.04 |
| 65 | change | upper.eye.L.span_y | 48–52, 70–74, 78 | 72 | 0.093689 | 0.50707 | 0.02 |
| 66 | change | upper.eye.R.center_x | 49–51, 74, 77–95 | 92 | -0.61332 | -0.51825 | 0.04 |
| 67 | step | upper.eye.R.center_x | 76–77 | 76 | 0.0043604 | 0.052617 | 0.04 |
| 68 | change | upper.eye.R.center_y | 43–49, 75–83 | 47 | 0.82498 | 0.74719 | 0.04 |
| 69 | change | upper.eye.R.span_y | 48–52, 70–74 | 50 | 0.093377 | 0.51061 | 0.02 |
| 70 | change | upper.grip.intersects.hood | 74–78 | 74 | 1 | 0 | 0.5 |
| 71 | change | upper.guard.intersects.hood | 74–78 | 74 | 1 | 0 | 0.5 |
| 72 | change | upper.satchel.intersects.tunic | 77 | 77 | 0 | 1 | 0.5 |
| 73 | step | upper.satchel.intersects.tunic | 78 | 78 | 0 | -1 | 0.5 |
| 74 | change | upper.scarf.high.intersects.hood | 44–50 | 44 | 1 | 0 | 0.5 |
| 75 | change | upper.strap.front.center_x | 50–52, 55, 61, 65, 75–77 | 76 | 0.10115 | -0.022439 | 0.04 |
| 76 | step | upper.strap.front.center_x | 50, 55, 62, 66, 77 | 66 | -0.069988 | -0.12343 | 0.089988 |
| 77 | reversal | upper.strap.front.center_x | 53, 61, 75, 78 | 78 | -0.0061143 | 0.081893 | 0.04 |
| 78 | change | upper.strap.front.center_y | 50–52, 55, 65 | 51 | 0.50284 | 0.57293 | 0.04 |
| 79 | step | upper.strap.front.center_y | 55, 62, 66 | 62 | 0.024401 | 0.067601 | 0.044401 |
| 80 | reversal | upper.strap.front.center_y | 61 | 61 | 0.035945 | -0.0095954 | 0.04 |
| 81 | change | upper.strap.front.intersects.strap.rear | 53 | 53 | 0 | 1 | 0.5 |
| 82 | change | upper.strap.front.max_edge | 50–54, 75, 79–80, 85, 87, 89–91 | 50 | 0.034707 | 0.10687 | 0.015 |
| 83 | step | upper.strap.front.max_edge | 50 | 50 | 0.0011745 | 0.073704 | 0.015 |
| 84 | reversal | upper.strap.front.max_edge | 53–54, 76, 81 | 53 | 0.066139 | -0.050966 | 0.025165 |
| 85 | change | upper.strap.rear.center_x | 77–78 | 77 | -0.31657 | -0.45067 | 0.04 |
| 86 | reversal | upper.strap.rear.center_x | 77, 79 | 77 | 0.14799 | -0.012021 | 0.04 |
| 87 | step | upper.strap.rear.center_x | 78 | 78 | 0.059798 | 0.13283 | 0.079798 |
| 88 | reversal | upper.strap.rear.center_y | 77 | 77 | 0.039828 | -0.0070554 | 0.04 |
| 89 | change | upper.strap.rear.center_z | 76–78 | 77 | -0.11822 | 0.0062781 | 0.04 |
| 90 | reversal | upper.strap.rear.center_z | 77, 79 | 77 | -0.13009 | 0.04044 | 0.04 |
| 91 | step | upper.strap.rear.center_z | 78 | 78 | -0.05083 | -0.11872 | 0.07083 |
| 92 | change | upper.strap.rear.max_edge | 75 | 75 | 0.1119 | 0.14938 | 0.027976 |
| 93 | step | upper.strap.rear.max_edge | 76 | 76 | -0.0049473 | -0.037644 | 0.027976 |
| 94 | change | upper.tip.intersects.hood | 74–77 | 74 | 1 | 0 | 0.5 |
