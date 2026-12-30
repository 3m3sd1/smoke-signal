# Whole-body comparison

Frames 80–134 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-079.blend

Candidate ..\..\reach-working-attention-079.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | reversal | arm.L.armhole_elbow_span | 91 | 91 | 0.049023 | -0.0099829 | 0.056883 |
| 2 | change | arm.L.armhole_elbow_span | 114–134 | 122 | 0.30219 | 0.47799 | 0.05 |
| 3 | change | arm.L.cuff_glove_radial_offset | 91–92 | 91 | 0.096546 | 0.017568 | 0.035 |
| 4 | step | arm.L.cuff_glove_radial_offset | 93 | 93 | -0.0028095 | 0.058832 | 0.035 |
| 5 | change | arm.L.elbow_angle_deg | 89–93, 120–134 | 90 | 130.8 | 157.96 | 15 |
| 6 | reversal | arm.L.elbow_angle_deg | 89 | 89 | -12.851 | 2.5384 | 15 |
| 7 | change | arm.L.elbow_z | 87–90, 93–95, 113–134 | 122 | 2.1677 | 2.4698 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 91, 93 | 91 | 0.074836 | -0.059942 | 0.05 |
| 9 | step | arm.L.elbow_z | 96, 116–117 | 116 | 0.016172 | 0.057313 | 0.05 |
| 10 | change | arm.L.glove_length | 91 | 91 | 0.85196 | 0.76353 | 0.085196 |
| 11 | reversal | arm.L.glove_length | 91 | 91 | 0.091852 | -0.023154 | 0.085196 |
| 12 | change | arm.L.shoulder_offset | 115–134 | 134 | 1.1927e-07 | 0.14448 | 0.055 |
| 13 | change | arm.L.sleeve_50_area | 120–134 | 134 | 0.21831 | 0.25432 | 0.03493 |
| 14 | change | arm.L.sleeve_80_area | 91–92 | 92 | 0.17614 | 0.21287 | 0.028183 |
| 15 | step | arm.L.sleeve_80_area | 93 | 93 | -4.0106e-05 | -0.036643 | 0.028183 |
| 16 | change | arm.L.sleeve_80_fallback | 91–92 | 91 | 1 | 0 | 0.5 |
| 17 | step | arm.L.sleeve_80_fallback | 93 | 93 | 0 | 1 | 0.5 |
| 18 | change | arm.L.wrist_angle_deg | 91–92 | 91 | 34.423 | 8.1185 | 18 |
| 19 | reversal | arm.L.wrist_angle_deg | 91 | 91 | 32.234 | -9.1243 | 18 |
| 20 | step | arm.L.wrist_angle_deg | 93 | 93 | 0.07726 | 26.651 | 18 |
| 21 | change | arm.L.wrist_z | 87–95, 112–134 | 122 | 1.9831 | 2.7896 | 0.05 |
| 22 | step | arm.L.wrist_z | 92–93, 96, 112–119 | 116 | 0.013595 | 0.12895 | 0.05 |
| 23 | change | arm.R.elbow_angle_deg | 83–87 | 85 | 172 | 140.69 | 15 |
| 24 | angular speed (deg/s) | arm.R.elbow_angle_deg | 83 | 83 | 83.553 | 452.13 | 450 |
| 25 | reversal | arm.R.elbow_angle_deg | 83 | 83 | 2.7851 | -15.071 | 15 |
| 26 | reversal | arm.R.elbow_z | 115 | 115 | -0.015736 | 0.053541 | 0.05 |
| 27 | change | arm.R.elbow_z | 116–118 | 116 | 1.6789 | 1.7662 | 0.05 |
| 28 | step | arm.R.elbow_z | 116 | 116 | 0.05306 | 0.094086 | 0.07806 |
| 29 | change | arm.R.sleeve_80_fallback | 113 | 113 | 0 | 1 | 0.5 |
| 30 | step | arm.R.sleeve_80_fallback | 113 | 113 | 0 | 1 | 0.5 |
| 31 | change | arm.R.wrist_z | 83–90, 97, 114, 120–121 | 84 | 2.3592 | 2.5196 | 0.05 |
| 32 | reversal | arm.R.wrist_z | 83, 90–91 | 83 | -0.04989 | 0.045134 | 0.05 |
| 33 | change | boot.L.sole.ground_z | 115–118 | 116 | 0.078694 | 0.049783 | 0.015 |
| 34 | step | boot.L.sole.ground_z | 115–116 | 115 | -0.0040558 | -0.018063 | 0.015 |
| 35 | change | boot.L.sole.top_z | 115–118 | 116 | 0.15714 | 0.12823 | 0.015 |
| 36 | step | boot.L.sole.top_z | 115–116 | 115 | -0.0040558 | -0.018063 | 0.015 |
| 37 | change | boot.L.sole.world_x | 115–117 | 116 | 0.73553 | 0.76318 | 0.015 |
| 38 | step | boot.L.sole.world_x | 115 | 115 | 0.0057194 | 0.021349 | 0.015 |
| 39 | unverified | hips.hem.depth | 95–115 | 95 | unknown | 1.4141 | unknown |
| 40 | change | hips.hem.drop.right_front | 88–93 | 90 | 0.3756 | 0.44403 | 0.04 |
| 41 | unverified | hips.hem.min_radius | 95–115 | 95 | unknown | 0.54957 | unknown |
| 42 | change | hips.hem.off_center | 88–90 | 89 | 0.10867 | 0.046473 | 0.05 |
| 43 | unverified | hips.hem.off_center | 95–115 | 95 | unknown | 0.15699 | unknown |
| 44 | unverified | hips.hem.width | 95–115 | 95 | unknown | 1.9812 | unknown |
| 45 | change | leg.L.calf.min_radius | 89–93 | 91 | 0.1866 | 0.24176 | 0.026124 |
| 46 | step | leg.L.calf.min_radius | 93 | 93 | -0.012768 | -0.028652 | 0.023954 |
| 47 | change | leg.R.calf.min_radius | 116–119 | 118 | 0.15149 | 0.21899 | 0.021209 |
| 48 | step | leg.R.calf.min_radius | 116–118 | 118 | 0.045128 | 0.067963 | 0.055733 |
| 49 | change | leg.R.calf.off_center | 118 | 118 | 0.18622 | 0.13237 | 0.05 |
| 50 | change | leg.R.cuff_overlap | 116–117 | 117 | 0.32478 | 0.25941 | 0.04 |
| 51 | step | leg.R.cuff_overlap | 116 | 116 | -0.015196 | -0.045692 | 0.04 |
| 52 | change | rig.Elbow.L.turn_deg | 91, 93, 112–113, 115 | 112 | 0.22618 | 27.946 | 15 |
| 53 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 92–93, 103, 112–113, 115–118 | 93 | 391.84 | 1019.1 | 450 |
| 54 | reversal | rig.Elbow.L.turn_deg | 92 | 92 | -23.289 | 5.9507 | 15 |
| 55 | step | rig.Elbow.L.turn_deg | 93–94, 112 | 94 | -6.1619 | -19.882 | 15 |
| 56 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 83, 109, 115 | 109 | 286.06 | 581.32 | 450 |
| 57 | reversal | rig.Elbow.R.turn_deg | 110 | 110 | 10.485 | -12.249 | 15 |
| 58 | angular speed (deg/s) | rig.Hand.L.turn_deg | 94, 112–113, 115–119 | 112 | 3.8961 | 913.14 | 450 |
| 59 | change | rig.Hand.L.turn_deg | 112–113, 115 | 112 | 0.12987 | 30.438 | 15 |
| 60 | step | rig.Hand.L.turn_deg | 112 | 112 | -0.12578 | 21.625 | 15 |
| 61 | angular speed (deg/s) | rig.Hand.R.turn_deg | 106, 109, 116 | 109 | 311.49 | 550.86 | 450 |
| 62 | reversal | rig.Hand.R.turn_deg | 110 | 110 | 8.6057 | -10.087 | 15 |
| 63 | change | rig.Hem.R.socket | 88–93 | 90 | 0.23144 | 0.13278 | 0.05 |
| 64 | change | rig.Pelvis.socket | 90–91, 115–119 | 117 | 0.30811 | 0.1979 | 0.05 |
| 65 | step | rig.Pelvis.socket | 115–116 | 115 | -0.01595 | -0.063016 | 0.05 |
| 66 | change | rig.Satchel.socket | 91–93, 115–118 | 116 | 0.50123 | 0.37389 | 0.05 |
| 67 | step | rig.Satchel.socket | 115–116 | 115 | -0.016383 | -0.075724 | 0.05 |
| 68 | reversal | rig.Satchel.socket | 119 | 119 | -0.050438 | 0.024008 | 0.05 |
| 69 | angular speed (deg/s) | rig.Shin.L.turn_deg | 103–104 | 104 | 563.91 | 563.91 | 450 |
| 70 | angular speed (deg/s) | rig.Shin.R.turn_deg | 102–103 | 102 | 527.52 | 527.52 | 450 |
| 71 | change | rig.Shoulder.L.socket | 115–134 | 134 | 1.1927e-07 | 0.14448 | 0.05 |
| 72 | change | rig.Shoulder.L.turn_deg | 91 | 91 | 27.795 | 9.0004 | 15 |
| 73 | reversal | rig.Shoulder.L.turn_deg | 92 | 92 | -15.217 | 1.5323 | 15 |
| 74 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 93, 101–104 | 93 | 369.38 | 745.47 | 450 |
| 75 | shared risk | upper.collar.intersects.tunic | 80–103 | 80 | 1 | 1 | 0.5 |
| 76 | change | upper.collar.intersects.tunic | 104, 115–134 | 104 | 1 | 0 | 0.5 |
| 77 | step | upper.collar.intersects.tunic | 104, 115 | 104 | 0 | -1 | 0.5 |
| 78 | new risk | upper.collar.intersects.tunic | 115–134 | 115 | 0 | 1 | 0.5 |
| 79 | change | upper.eye.L.center_x | 100, 113 | 100 | 0.51724 | 0.56617 | 0.04 |
| 80 | step | upper.eye.L.center_x | 101 | 101 | -0.012102 | -0.040667 | 0.04 |
| 81 | change | upper.eye.L.center_y | 82–88, 114–123 | 86 | 0.74855 | 0.82498 | 0.04 |
| 82 | change | upper.eye.L.span_y | 87–91, 109–113 | 111 | 0.50707 | 0.0937 | 0.060848 |
| 83 | step | upper.eye.L.span_y | 87–92, 109–114 | 113 | 2.6651e-07 | 0.1608 | 0.060848 |
| 84 | change | upper.eye.R.center_x | 82, 87–90, 113, 116–119, 129–134 | 89 | -0.52815 | -0.61133 | 0.04 |
| 85 | reversal | upper.eye.R.center_x | 92 | 92 | -0.010107 | 0.034046 | 0.04 |
| 86 | change | upper.eye.R.center_y | 82–88, 114–123 | 86 | 0.74795 | 0.82498 | 0.04 |
| 87 | change | upper.eye.R.span_y | 87–91, 109–113 | 89 | 0.51309 | 0.093377 | 0.061571 |
| 88 | step | upper.eye.R.span_y | 87–92, 109–114 | 113 | 2.6743e-07 | 0.1608 | 0.060848 |
| 89 | change | upper.grip.intersects.hood | 113–117 | 113 | 0 | 1 | 0.5 |
| 90 | new risk | upper.grip.intersects.hood | 113–117 | 113 | 0 | 1 | 0.5 |
| 91 | step | upper.grip.intersects.hood | 113, 118 | 113 | 0 | 1 | 0.5 |
| 92 | change | upper.guard.intersects.hood | 113–117 | 113 | 0 | 1 | 0.5 |
| 93 | new risk | upper.guard.intersects.hood | 113–117 | 113 | 0 | 1 | 0.5 |
| 94 | step | upper.guard.intersects.hood | 113, 118 | 113 | 0 | 1 | 0.5 |
| 95 | change | upper.satchel.intersects.tunic | 116 | 116 | 1 | 0 | 0.5 |
| 96 | step | upper.satchel.intersects.tunic | 116 | 116 | 0 | -1 | 0.5 |
| 97 | change | upper.scarf.high.intersects.hood | 125–134 | 125 | 0 | 1 | 0.5 |
| 98 | new risk | upper.scarf.high.intersects.hood | 125–134 | 125 | 0 | 1 | 0.5 |
| 99 | step | upper.scarf.high.intersects.hood | 125 | 125 | 0 | 1 | 0.5 |
| 100 | change | upper.strap.front.center_x | 83–85, 93–94, 98, 103–104, 114–116 | 115 | -0.027968 | 0.07296 | 0.04 |
| 101 | step | upper.strap.front.center_x | 84, 95, 98, 103, 115 | 115 | 0.053015 | 0.1079 | 0.073015 |
| 102 | reversal | upper.strap.front.center_x | 93 | 93 | -0.048953 | 0.0072109 | 0.04 |
| 103 | change | upper.strap.front.center_y | 83–85, 93–94, 98, 104 | 83 | 0.56566 | 0.49936 | 0.04 |
| 104 | reversal | upper.strap.front.center_y | 93 | 93 | -0.04575 | 0.015186 | 0.04 |
| 105 | step | upper.strap.front.center_y | 95, 98, 103 | 98 | -0.0030035 | 0.052892 | 0.04 |
| 106 | change | upper.strap.front.intersects.strap.rear | 87–89, 91 | 87 | 0 | 1 | 0.5 |
| 107 | step | upper.strap.front.intersects.strap.rear | 90, 92 | 90 | 0 | -1 | 0.5 |
| 108 | change | upper.strap.front.max_edge | 83, 95, 98, 104, 113–114 | 98 | 0.054997 | 0.12434 | 0.015 |
| 109 | step | upper.strap.front.max_edge | 84, 96, 98, 113 | 98 | -6.8431e-07 | 0.069339 | 0.015 |
| 110 | reversal | upper.strap.front.max_edge | 89, 105 | 89 | -0.0225 | 0.023136 | 0.029663 |
| 111 | change | upper.strap.front.span_y | 117 | 117 | 0.94584 | 1.0634 | 0.1135 |
| 112 | change | upper.strap.front.span_z | 117 | 117 | 0.69067 | 0.78883 | 0.082881 |
| 113 | step | upper.strap.front.span_z | 117 | 117 | 0.056349 | 0.097954 | 0.09779 |
| 114 | change | upper.strap.rear.center_x | 114, 116–117 | 116 | -0.45169 | -0.32363 | 0.04 |
| 115 | reversal | upper.strap.rear.center_x | 114, 116 | 116 | -0.0093467 | 0.1375 | 0.04 |
| 116 | reversal | upper.strap.rear.center_y | 116 | 116 | -0.0057142 | 0.04103 | 0.04 |
| 117 | change | upper.strap.rear.center_z | 116–117 | 116 | 0.006386 | -0.092346 | 0.04 |
| 118 | reversal | upper.strap.rear.center_z | 116, 118 | 116 | 0.038229 | -0.085147 | 0.04 |
| 119 | change | upper.strap.rear.max_edge | 114, 121, 124, 129–133 | 132 | 0.05766 | 0.032432 | 0.015 |
| 120 | reversal | upper.strap.rear.max_edge | 116, 121 | 121 | 0.010293 | -0.025456 | 0.023865 |
| 121 | change | upper.tip.intersects.hood | 113–117 | 113 | 0 | 1 | 0.5 |
| 122 | new risk | upper.tip.intersects.hood | 113–117 | 113 | 0 | 1 | 0.5 |
| 123 | step | upper.tip.intersects.hood | 113, 118 | 113 | 0 | 1 | 0.5 |
