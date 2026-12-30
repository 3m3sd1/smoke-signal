# Whole-body comparison

Frames 80–134 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-079.blend

Candidate ..\..\reach-working-quiet-079.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | reversal | arm.L.armhole_elbow_span | 91 | 91 | -0.0099829 | 0.049023 | 0.053438 |
| 2 | change | arm.L.armhole_elbow_span | 114–134 | 122 | 0.47799 | 0.30219 | 0.057359 |
| 3 | change | arm.L.cuff_glove_radial_offset | 91–92 | 91 | 0.017568 | 0.096546 | 0.035 |
| 4 | step | arm.L.cuff_glove_radial_offset | 91 | 91 | 0.0077656 | 0.068597 | 0.035 |
| 5 | change | arm.L.elbow_angle_deg | 89–93, 120–134 | 90 | 157.96 | 130.8 | 15 |
| 6 | reversal | arm.L.elbow_angle_deg | 89 | 89 | 2.5384 | -12.851 | 15 |
| 7 | change | arm.L.elbow_z | 87–90, 93–95, 113–134 | 122 | 2.4698 | 2.1677 | 0.05 |
| 8 | step | arm.L.elbow_z | 89 | 89 | -0.024915 | -0.058137 | 0.05 |
| 9 | reversal | arm.L.elbow_z | 91, 93 | 91 | -0.059942 | 0.074836 | 0.05 |
| 10 | change | arm.L.glove_length | 91 | 91 | 0.76353 | 0.85196 | 0.076353 |
| 11 | reversal | arm.L.glove_length | 91 | 91 | -0.023154 | 0.091852 | 0.078669 |
| 12 | change | arm.L.shoulder_offset | 115–134 | 134 | 0.14448 | 1.1927e-07 | 0.055 |
| 13 | change | arm.L.sleeve_80_area | 91–92 | 92 | 0.21287 | 0.17614 | 0.034059 |
| 14 | change | arm.L.sleeve_80_fallback | 91–92 | 91 | 0 | 1 | 0.5 |
| 15 | step | arm.L.sleeve_80_fallback | 91 | 91 | 0 | 1 | 0.5 |
| 16 | change | arm.L.wrist_angle_deg | 91–92 | 91 | 8.1185 | 34.423 | 18 |
| 17 | reversal | arm.L.wrist_angle_deg | 91 | 91 | -9.1243 | 32.234 | 18 |
| 18 | change | arm.L.wrist_z | 87–95, 112–134 | 122 | 2.7896 | 1.9831 | 0.05 |
| 19 | step | arm.L.wrist_z | 88–89 | 88 | -0.0094573 | -0.066088 | 0.05 |
| 20 | change | arm.R.elbow_angle_deg | 83–87 | 85 | 140.69 | 172 | 15 |
| 21 | reversal | arm.R.elbow_angle_deg | 83 | 83 | -15.071 | 2.7851 | 15 |
| 22 | reversal | arm.R.elbow_z | 115 | 115 | 0.053541 | -0.015736 | 0.05 |
| 23 | change | arm.R.elbow_z | 116–118 | 116 | 1.7662 | 1.6789 | 0.05 |
| 24 | step | arm.R.elbow_z | 118–119 | 119 | 0.043915 | 0.074237 | 0.068915 |
| 25 | change | arm.R.sleeve_80_fallback | 113 | 113 | 1 | 0 | 0.5 |
| 26 | step | arm.R.sleeve_80_fallback | 114 | 114 | 0 | 1 | 0.5 |
| 27 | change | arm.R.wrist_z | 83–90, 97, 114, 120–121 | 84 | 2.5196 | 2.3592 | 0.05 |
| 28 | reversal | arm.R.wrist_z | 83, 90–91 | 83 | 0.045134 | -0.04989 | 0.05 |
| 29 | step | arm.R.wrist_z | 118 | 118 | 0.030559 | 0.058571 | 0.055559 |
| 30 | change | boot.L.sole.ground_z | 115–118 | 116 | 0.049783 | 0.078694 | 0.015 |
| 31 | step | boot.L.sole.ground_z | 118–119 | 119 | -0.0011247 | -0.020568 | 0.015 |
| 32 | change | boot.L.sole.top_z | 115–118 | 116 | 0.12823 | 0.15714 | 0.015 |
| 33 | step | boot.L.sole.top_z | 118–119 | 119 | -0.0011248 | -0.020568 | 0.015 |
| 34 | change | boot.L.sole.world_x | 115–117 | 116 | 0.76318 | 0.73553 | 0.015 |
| 35 | step | boot.L.sole.world_x | 118 | 118 | 0.010661 | 0.020935 | 0.018161 |
| 36 | unverified | hips.hem.depth | 95–115 | 95 | 1.4141 | unknown | unknown |
| 37 | change | hips.hem.drop.right_front | 88–93 | 90 | 0.44403 | 0.3756 | 0.04 |
| 38 | unverified | hips.hem.min_radius | 95–115 | 95 | 0.54957 | unknown | unknown |
| 39 | change | hips.hem.off_center | 88–90 | 89 | 0.046473 | 0.10867 | 0.05 |
| 40 | unverified | hips.hem.off_center | 95–115 | 95 | 0.15699 | unknown | unknown |
| 41 | unverified | hips.hem.width | 95–115 | 95 | 1.9812 | unknown | unknown |
| 42 | change | leg.L.calf.min_radius | 90–93 | 91 | 0.24176 | 0.1866 | 0.033846 |
| 43 | change | leg.R.calf.min_radius | 116–119 | 118 | 0.21899 | 0.15149 | 0.030658 |
| 44 | step | leg.R.calf.min_radius | 119 | 119 | 0.036809 | 0.068362 | 0.054715 |
| 45 | change | leg.R.calf.off_center | 118 | 118 | 0.13237 | 0.18622 | 0.05 |
| 46 | change | leg.R.cuff_overlap | 116–117 | 117 | 0.25941 | 0.32478 | 0.04 |
| 47 | step | leg.R.cuff_overlap | 118 | 118 | 3.6036e-07 | -0.065372 | 0.04 |
| 48 | change | rig.Elbow.L.turn_deg | 91, 93, 112–113, 115 | 112 | 27.946 | 0.22618 | 15 |
| 49 | new risk | rig.Elbow.L.turn_deg | 91 | 91 | 9.7898 | 37.263 | 35 |
| 50 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 91 | 91 | 293.69 | 1117.9 | 450 |
| 51 | step | rig.Elbow.L.turn_deg | 91 | 91 | 4.2908 | 28.327 | 15 |
| 52 | reversal | rig.Elbow.L.turn_deg | 92 | 92 | 5.9507 | -23.289 | 15 |
| 53 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 110 | 110 | 213.86 | 600.63 | 450 |
| 54 | reversal | rig.Elbow.R.turn_deg | 110 | 110 | -12.249 | 10.485 | 15 |
| 55 | angular speed (deg/s) | rig.Hand.L.turn_deg | 92 | 92 | 49.694 | 490.3 | 450 |
| 56 | change | rig.Hand.L.turn_deg | 112–113, 115 | 112 | 30.438 | 0.12987 | 15 |
| 57 | angular speed (deg/s) | rig.Hand.R.turn_deg | 106, 110, 117 | 110 | 248.26 | 569.66 | 450 |
| 58 | reversal | rig.Hand.R.turn_deg | 110 | 110 | -10.087 | 8.6057 | 15 |
| 59 | change | rig.Hem.R.socket | 88–93 | 90 | 0.13278 | 0.23144 | 0.05 |
| 60 | change | rig.Pelvis.socket | 90–91, 115–119 | 117 | 0.1979 | 0.30811 | 0.05 |
| 61 | step | rig.Pelvis.socket | 119–120 | 119 | -0.054716 | -0.093808 | 0.079716 |
| 62 | change | rig.Satchel.socket | 91–93, 115–118 | 116 | 0.37389 | 0.50123 | 0.05 |
| 63 | step | rig.Satchel.socket | 118 | 118 | -0.048809 | -0.12284 | 0.073809 |
| 64 | reversal | rig.Satchel.socket | 119 | 119 | 0.024008 | -0.050438 | 0.05 |
| 65 | angular speed (deg/s) | rig.Shin.L.turn_deg | 103–104 | 104 | 563.91 | 563.91 | 450 |
| 66 | angular speed (deg/s) | rig.Shin.R.turn_deg | 102–103 | 102 | 527.52 | 527.52 | 450 |
| 67 | change | rig.Shoulder.L.socket | 115–134 | 134 | 0.14448 | 1.1927e-07 | 0.05 |
| 68 | change | rig.Shoulder.L.turn_deg | 91 | 91 | 9.0004 | 27.795 | 15 |
| 69 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 91, 102–104 | 91 | 270.01 | 833.86 | 450 |
| 70 | step | rig.Shoulder.L.turn_deg | 91 | 91 | 5.2963 | 18.601 | 15 |
| 71 | reversal | rig.Shoulder.L.turn_deg | 92 | 92 | 1.5323 | -15.217 | 15 |
| 72 | shared risk | upper.collar.intersects.tunic | 80–103 | 80 | 1 | 1 | 0.5 |
| 73 | change | upper.collar.intersects.tunic | 104, 115–134 | 104 | 0 | 1 | 0.5 |
| 74 | new risk | upper.collar.intersects.tunic | 104 | 104 | 0 | 1 | 0.5 |
| 75 | step | upper.collar.intersects.tunic | 105 | 105 | 0 | -1 | 0.5 |
| 76 | change | upper.eye.L.center_x | 100, 113 | 100 | 0.56617 | 0.51724 | 0.04 |
| 77 | change | upper.eye.L.center_y | 82–88, 114–123 | 86 | 0.82498 | 0.74855 | 0.04 |
| 78 | change | upper.eye.L.span_y | 87–91, 109–113 | 111 | 0.0937 | 0.50707 | 0.02 |
| 79 | change | upper.eye.R.center_x | 82, 87–90, 113, 116–119, 129–134 | 89 | -0.61133 | -0.52815 | 0.04 |
| 80 | reversal | upper.eye.R.center_x | 92 | 92 | 0.034046 | -0.010107 | 0.04 |
| 81 | step | upper.eye.R.center_x | 115 | 115 | 0.0023063 | 0.045433 | 0.04 |
| 82 | change | upper.eye.R.center_y | 82–88, 114–123 | 86 | 0.82498 | 0.74795 | 0.04 |
| 83 | change | upper.eye.R.span_y | 87–91, 109–113 | 89 | 0.093377 | 0.51309 | 0.02 |
| 84 | change | upper.grip.intersects.hood | 113–117 | 113 | 1 | 0 | 0.5 |
| 85 | change | upper.guard.intersects.hood | 113–117 | 113 | 1 | 0 | 0.5 |
| 86 | change | upper.neck.max_edge | 98–99 | 98 | 0.23613 | 0.29743 | 0.059033 |
| 87 | change | upper.satchel.intersects.tunic | 116 | 116 | 0 | 1 | 0.5 |
| 88 | step | upper.satchel.intersects.tunic | 117 | 117 | 0 | -1 | 0.5 |
| 89 | change | upper.scarf.high.intersects.hood | 125–134 | 125 | 1 | 0 | 0.5 |
| 90 | change | upper.strap.front.center_x | 83–85, 93–94, 98, 103–104, 114–116 | 115 | 0.07296 | -0.027968 | 0.04 |
| 91 | step | upper.strap.front.center_x | 83, 99, 105–106, 117 | 117 | 0.0011725 | 0.090676 | 0.04 |
| 92 | reversal | upper.strap.front.center_x | 93 | 93 | 0.0072109 | -0.048953 | 0.04 |
| 93 | change | upper.strap.front.center_y | 83–85, 93–94, 98, 104 | 83 | 0.49936 | 0.56566 | 0.04 |
| 94 | step | upper.strap.front.center_y | 83, 99, 105 | 83 | 0.0004572 | 0.06676 | 0.04 |
| 95 | reversal | upper.strap.front.center_y | 93 | 93 | 0.015186 | -0.04575 | 0.04 |
| 96 | change | upper.strap.front.intersects.strap.rear | 87–89, 91 | 87 | 1 | 0 | 0.5 |
| 97 | step | upper.strap.front.intersects.strap.rear | 87, 91 | 87 | 0 | -1 | 0.5 |
| 98 | change | upper.strap.front.max_edge | 83, 88, 95, 98, 100–101, 104, 113–114 | 83 | 0.033114 | 0.10895 | 0.015 |
| 99 | step | upper.strap.front.max_edge | 83, 95, 99, 102, 114–115 | 83 | -1.0181e-05 | 0.075826 | 0.015 |
| 100 | reversal | upper.strap.front.max_edge | 89, 105 | 89 | 0.023136 | -0.0225 | 0.029241 |
| 101 | change | upper.strap.front.span_z | 117 | 117 | 0.78883 | 0.69067 | 0.09466 |
| 102 | change | upper.strap.rear.center_x | 114, 116–117 | 116 | -0.32363 | -0.45169 | 0.04 |
| 103 | reversal | upper.strap.rear.center_x | 114, 116 | 116 | 0.1375 | -0.0093467 | 0.04 |
| 104 | step | upper.strap.rear.center_x | 115, 117–118 | 117 | 0.074354 | 0.14072 | 0.094354 |
| 105 | reversal | upper.strap.rear.center_y | 116 | 116 | 0.04103 | -0.0057142 | 0.04 |
| 106 | step | upper.strap.rear.center_y | 117 | 117 | 0.015568 | 0.041541 | 0.04 |
| 107 | change | upper.strap.rear.center_z | 116–117 | 116 | -0.092346 | 0.006386 | 0.04 |
| 108 | reversal | upper.strap.rear.center_z | 116, 118 | 116 | -0.085147 | 0.038229 | 0.04 |
| 109 | step | upper.strap.rear.center_z | 117 | 117 | -0.070621 | -0.10049 | 0.090621 |
| 110 | step | upper.strap.rear.max_edge | 104, 115, 134 | 134 | 1.3296e-05 | -0.019189 | 0.015 |
| 111 | change | upper.strap.rear.max_edge | 114, 121, 123–124, 129–133 | 132 | 0.032432 | 0.05766 | 0.015 |
| 112 | reversal | upper.strap.rear.max_edge | 116, 121 | 121 | -0.025456 | 0.010293 | 0.023869 |
| 113 | change | upper.tip.intersects.hood | 113–117 | 113 | 1 | 0 | 0.5 |
