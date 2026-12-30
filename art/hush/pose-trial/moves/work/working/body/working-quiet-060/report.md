# Whole-body comparison

Frames 61–115 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-060.blend

Candidate ..\..\reach-working-quiet-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 73, 95–115 | 103 | 0.47799 | 0.30206 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 72–73 | 72 | 0.015164 | 0.07121 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 72 | 72 | 0.0085563 | 0.046562 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 70–74, 101–115 | 71 | 153.81 | 128.48 | 15 |
| 5 | change | arm.L.elbow_z | 69–71, 73, 75–76, 94–115 | 103 | 2.5017 | 2.1935 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 72–74 | 72 | -0.052219 | 0.072991 | 0.05 |
| 7 | step | arm.L.elbow_z | 75 | 75 | -0.022963 | -0.065823 | 0.05 |
| 8 | reversal | arm.L.glove_length | 72 | 72 | -0.022749 | 0.07845 | 0.078358 |
| 9 | change | arm.L.shoulder_offset | 96–115 | 110 | 0.14448 | 7.4506e-09 | 0.055 |
| 10 | change | arm.L.sleeve_80_area | 73 | 73 | 0.21005 | 0.17613 | 0.033609 |
| 11 | step | arm.L.sleeve_80_area | 73 | 73 | 0.001244 | -0.051957 | 0.033609 |
| 12 | step | arm.L.sleeve_80_aspect | 73 | 73 | 0.010861 | -0.21303 | 0.19572 |
| 13 | change | arm.L.sleeve_80_fallback | 73 | 73 | 0 | 1 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 73 | 73 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 72 | 72 | -7.1369 | 18.475 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 73 | 73 | 3.9006 | 31.003 | 18 |
| 17 | change | arm.L.wrist_z | 68–76, 93–115 | 103 | 2.8286 | 2.0174 | 0.05 |
| 18 | change | arm.R.elbow_z | 67–72, 97–99 | 70 | 2.2747 | 2.1754 | 0.05 |
| 19 | reversal | arm.R.elbow_z | 96 | 96 | 0.049445 | -0.017109 | 0.05 |
| 20 | step | arm.R.elbow_z | 100 | 100 | 0.037007 | 0.065979 | 0.062007 |
| 21 | change | arm.R.sleeve_80_fallback | 94, 98 | 94 | 1 | 0 | 0.5 |
| 22 | step | arm.R.sleeve_80_fallback | 95, 99 | 95 | 0 | 1 | 0.5 |
| 23 | change | arm.R.wrist_angle_deg | 64–66 | 65 | 3.1215 | 25.877 | 18 |
| 24 | reversal | arm.R.wrist_z | 63–64, 90 | 64 | 0.046273 | -0.058647 | 0.05 |
| 25 | change | arm.R.wrist_z | 64–72, 88, 95, 100–102 | 69 | 2.4128 | 2.1862 | 0.05 |
| 26 | change | boot.L.sole.ground_z | 96–99 | 97 | 0.051274 | 0.078292 | 0.015 |
| 27 | step | boot.L.sole.ground_z | 99–100 | 100 | -0.0060183 | -0.019026 | 0.015 |
| 28 | change | boot.L.sole.top_z | 96–99 | 97 | 0.12972 | 0.15674 | 0.015 |
| 29 | step | boot.L.sole.top_z | 99–100 | 100 | -0.0060184 | -0.019026 | 0.015 |
| 30 | change | boot.L.sole.world_x | 96–98 | 97 | 0.76196 | 0.73533 | 0.015 |
| 31 | step | boot.L.sole.world_x | 99 | 99 | 0.010434 | 0.020254 | 0.017934 |
| 32 | unverified | hips.hem.depth | 82–96 | 82 | unknown | unknown | unknown |
| 33 | change | hips.hem.drop.right_front | 69–74 | 71 | 0.4549 | 0.38491 | 0.04 |
| 34 | unverified | hips.hem.min_radius | 82–96 | 82 | unknown | unknown | unknown |
| 35 | change | hips.hem.off_center | 70 | 70 | 0.051829 | 0.10185 | 0.05 |
| 36 | unverified | hips.hem.off_center | 82–96 | 82 | unknown | unknown | unknown |
| 37 | unverified | hips.hem.width | 82–96 | 82 | unknown | unknown | unknown |
| 38 | change | leg.L.calf.min_radius | 71–73 | 72 | 0.23424 | 0.18457 | 0.032794 |
| 39 | change | leg.R.calf.min_radius | 97–100 | 99 | 0.21417 | 0.14888 | 0.029984 |
| 40 | step | leg.R.calf.min_radius | 100 | 100 | 0.036506 | 0.06486 | 0.054053 |
| 41 | change | leg.R.calf.off_center | 99 | 99 | 0.13737 | 0.18763 | 0.05 |
| 42 | change | leg.R.cuff_overlap | 97–98 | 98 | 0.25941 | 0.32439 | 0.04 |
| 43 | step | leg.R.cuff_overlap | 99 | 99 | -1.7646e-08 | -0.064976 | 0.04 |
| 44 | change | rig.Elbow.L.turn_deg | 72, 74, 93–94, 96 | 93 | 27.887 | 0.29963 | 15 |
| 45 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 72–74, 84 | 72 | 251.48 | 926.78 | 450 |
| 46 | step | rig.Elbow.L.turn_deg | 72 | 72 | 3.2426 | 24.332 | 15 |
| 47 | reversal | rig.Elbow.L.turn_deg | 74 | 74 | 25.249 | -1.9838 | 15 |
| 48 | reversal | rig.Elbow.R.turn_deg | 91 | 91 | -9.8832 | 5.5826 | 15 |
| 49 | angular speed (deg/s) | rig.Hand.L.turn_deg | 73 | 73 | 59.869 | 471.31 | 450 |
| 50 | reversal | rig.Hand.L.turn_deg | 75 | 75 | 12.301 | -5.6217 | 15 |
| 51 | change | rig.Hand.L.turn_deg | 93–94, 96–97 | 93 | 30.473 | 0.29016 | 15 |
| 52 | change | rig.Hem.R.socket | 69–74 | 71 | 0.11457 | 0.21786 | 0.05 |
| 53 | change | rig.Pelvis.socket | 71, 96–100 | 98 | 0.19472 | 0.303 | 0.05 |
| 54 | step | rig.Pelvis.socket | 100–101 | 100 | -0.051791 | -0.090934 | 0.076791 |
| 55 | change | rig.Satchel.socket | 72–74, 96–99 | 97 | 0.3832 | 0.51076 | 0.05 |
| 56 | step | rig.Satchel.socket | 99 | 99 | -0.051608 | -0.12518 | 0.076608 |
| 57 | reversal | rig.Satchel.socket | 100 | 100 | 0.023416 | -0.05114 | 0.05 |
| 58 | angular speed (deg/s) | rig.Shin.L.turn_deg | 84 | 84 | 558.77 | 558.77 | 450 |
| 59 | angular speed (deg/s) | rig.Shin.R.turn_deg | 83–84 | 83 | 529.91 | 529.91 | 450 |
| 60 | change | rig.Shoulder.L.socket | 96–115 | 110 | 0.14448 | 7.4506e-09 | 0.05 |
| 61 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 72–74, 83–85 | 72 | 249.58 | 668.88 | 450 |
| 62 | shared risk | upper.collar.intersects.tunic | 61–85 | 61 | 1 | 1 | 0.5 |
| 63 | change | upper.collar.intersects.tunic | 96–115 | 96 | 1 | 0 | 0.5 |
| 64 | change | upper.eye.L.center_x | 63–68, 93–94, 98–103 | 65 | 0.61332 | 0.67249 | 0.04 |
| 65 | change | upper.eye.L.center_y | 63–69, 95–104 | 67 | 0.82498 | 0.74755 | 0.04 |
| 66 | change | upper.eye.L.span_y | 68–72, 90–94, 96–99 | 92 | 0.093597 | 0.50707 | 0.02 |
| 67 | reversal | upper.eye.L.span_y | 95 | 95 | 0.15715 | -0.0067396 | 0.066073 |
| 68 | change | upper.eye.R.center_x | 63–71, 79, 93, 96–107 | 98 | -0.61332 | -0.47298 | 0.04 |
| 69 | step | upper.eye.R.center_x | 79, 95–97 | 96 | -0.0022529 | 0.062806 | 0.04 |
| 70 | change | upper.eye.R.center_y | 63–69, 95–104 | 67 | 0.82498 | 0.74677 | 0.04 |
| 71 | change | upper.eye.R.span_y | 68–72, 90–94 | 70 | 0.093377 | 0.51313 | 0.02 |
| 72 | change | upper.grip.intersects.hood | 94–98 | 94 | 1 | 0 | 0.5 |
| 73 | change | upper.guard.intersects.hood | 94–98 | 94 | 1 | 0 | 0.5 |
| 74 | change | upper.satchel.intersects.tunic | 97 | 97 | 0 | 1 | 0.5 |
| 75 | step | upper.satchel.intersects.tunic | 98 | 98 | 0 | -1 | 0.5 |
| 76 | change | upper.scarf.high.intersects.hood | 64–70, 109–115 | 64 | 1 | 0 | 0.5 |
| 77 | change | upper.strap.front.center_x | 67–70, 74, 95–97 | 97 | 0.19137 | 0.067671 | 0.04 |
| 78 | step | upper.strap.front.center_x | 67, 86 | 86 | -0.11834 | -0.15891 | 0.13834 |
| 79 | reversal | upper.strap.front.center_x | 74, 95, 98 | 98 | -0.02469 | 0.096943 | 0.04 |
| 80 | change | upper.strap.front.center_y | 67–71 | 69 | 0.52121 | 0.60504 | 0.04 |
| 81 | step | upper.strap.front.center_y | 67, 86 | 86 | -0.032177 | -0.061445 | 0.052177 |
| 82 | reversal | upper.strap.front.center_y | 74, 98 | 98 | -0.040501 | 0.012396 | 0.04 |
| 83 | change | upper.strap.front.intersects.strap.rear | 67–68, 71 | 67 | 1 | 0 | 0.5 |
| 84 | step | upper.strap.front.intersects.strap.rear | 67 | 67 | 0 | -1 | 0.5 |
| 85 | reversal | upper.strap.front.intersects.strap.rear | 68 | 68 | -1 | 1 | 0.5 |
| 86 | change | upper.strap.front.max_edge | 67, 73, 75, 82 | 67 | 0.033467 | 0.10922 | 0.015 |
| 87 | step | upper.strap.front.max_edge | 67, 83 | 67 | -1.9973e-05 | 0.075831 | 0.015 |
| 88 | reversal | upper.strap.front.max_edge | 73, 75, 85–86, 96 | 75 | 0.027026 | -0.063158 | 0.036471 |
| 89 | change | upper.strap.rear.center_x | 95–98 | 97 | -0.35 | -0.46 | 0.04 |
| 90 | reversal | upper.strap.rear.center_x | 97, 99 | 97 | 0.13303 | -0.023286 | 0.04 |
| 91 | step | upper.strap.rear.center_x | 98 | 98 | 0.085732 | 0.14088 | 0.10573 |
| 92 | reversal | upper.strap.rear.center_y | 97 | 97 | 0.040574 | -0.0070431 | 0.04 |
| 93 | step | upper.strap.rear.center_y | 98 | 98 | 0.021113 | 0.043932 | 0.041113 |
| 94 | change | upper.strap.rear.center_z | 97–98 | 97 | -0.10298 | 0.011381 | 0.04 |
| 95 | reversal | upper.strap.rear.center_z | 97, 99 | 97 | -0.1076 | 0.04665 | 0.04 |
| 96 | step | upper.strap.rear.center_z | 98 | 98 | -0.054805 | -0.10982 | 0.074805 |
| 97 | change | upper.strap.rear.max_edge | 104–105, 114 | 104 | 0.047576 | 0.099856 | 0.015 |
| 98 | step | upper.strap.rear.max_edge | 106, 115 | 106 | -2.4906e-05 | -0.033633 | 0.015 |
| 99 | reversal | upper.strap.rear.max_edge | 114 | 114 | -0.010425 | 0.0049138 | 0.015 |
| 100 | change | upper.tip.intersects.hood | 94–98 | 94 | 1 | 0 | 0.5 |
