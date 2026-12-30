# Whole-body comparison

Frames 83–182 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-082-quiet.blend

Candidate ..\..\route\quiet-landed-082.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 97–133 | 107 | 0.30204 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 98 | 98 | -3.6452e-06 | 0.092903 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 114–134 | 124 | 156.87 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 114 | 114 | 1.3918 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 114 | 114 | -0.046393 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 89–129, 131–146, 148–154, 159–174 | 99 | 2.1955 | 2.8176 | 0.05 |
| 7 | step | arm.L.elbow_z | 89–90, 96–99, 113–114, 128–132, 136–139, 142–144, 150 | 114 | -0.0017354 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 90–108, 116–137 | 133 | 0.79558 | 0.71287 | 0.079558 |
| 9 | change | arm.L.knuckle_crown_radius | 90–138 | 116 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 97–133 | 109 | 6.0069e-08 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 98–113 | 112 | 0.21853 | 0.26096 | 0.034964 |
| 12 | change | arm.L.sleeve_80_fallback | 122–127 | 122 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 122, 128 | 122 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 90–137 | 131 | 24.761 | 1.6222e-05 | 18 |
| 15 | change | arm.L.wrist_z | 89–128, 130–154, 158–175 | 99 | 2.0098 | 3.1569 | 0.05 |
| 16 | step | arm.L.wrist_z | 89–90, 96–99, 113–114, 123, 125–126, 128–132, 135–139, 142–144 | 114 | -0.0022769 | -1.1657 | 0.05 |
| 17 | reversal | arm.L.wrist_z | 155–156 | 156 | -0.0064543 | 0.049619 | 0.05 |
| 18 | change | arm.R.elbow_z | 89–142, 144–148, 150–156, 159–170 | 133 | 2.0376 | 2.3699 | 0.05 |
| 19 | step | arm.R.elbow_z | 89–90, 114, 130–132, 136–139, 142–144, 150–151 | 130 | 0.0033364 | 0.21606 | 0.05 |
| 20 | change | arm.R.wrist_z | 89–142, 144–148, 150–156, 158–172 | 133 | 1.7774 | 2.1328 | 0.05 |
| 21 | step | arm.R.wrist_z | 89–90, 129–132, 136–139, 142–144, 150–151 | 130 | 0.0038468 | 0.21917 | 0.05 |
| 22 | change | boot.L.sole.ground_z | 130–137, 144–149 | 134 | 3.5029e-07 | 0.37531 | 0.015 |
| 23 | step | boot.L.sole.ground_z | 130–133, 135–138, 144–146, 148–150 | 130 | 2.9802e-07 | 0.15014 | 0.015 |
| 24 | change | boot.L.sole.top_z | 130–137, 144–149 | 134 | 0.078443 | 0.45375 | 0.015 |
| 25 | step | boot.L.sole.top_z | 130–133, 135–138, 144–146, 148–150 | 130 | 3.0738e-07 | 0.15014 | 0.015 |
| 26 | change | boot.R.sole.ground_z | 130–137, 144–149 | 134 | 3.2155e-07 | 0.37531 | 0.015 |
| 27 | step | boot.R.sole.ground_z | 130–133, 135–138, 144–146, 148–150 | 130 | -1.7881e-07 | 0.15013 | 0.015 |
| 28 | change | boot.R.sole.top_z | 130–137, 144–149 | 134 | 0.078444 | 0.45375 | 0.015 |
| 29 | step | boot.R.sole.top_z | 130–133, 135–138, 144–146, 148–150 | 130 | -1.7881e-07 | 0.15013 | 0.015 |
| 30 | change | hips.hem.drop.back | 89–96, 114–129, 138–142, 151–153 | 127 | 0.51139 | 0.42627 | 0.04 |
| 31 | step | hips.hem.drop.back | 89, 114 | 114 | 2.9034e-05 | -0.056891 | 0.04 |
| 32 | change | hips.hem.drop.front | 89–97, 113–143, 150–155 | 114 | 0.52011 | 0.38312 | 0.04 |
| 33 | step | hips.hem.drop.front | 89, 97, 113–114, 138 | 89 | -0.00020031 | -0.090273 | 0.04 |
| 34 | change | hips.hem.drop.left | 89–96, 114–128, 139–142 | 94 | 0.45242 | 0.37775 | 0.04 |
| 35 | step | hips.hem.drop.left | 89, 114 | 114 | -6.3823e-05 | -0.058713 | 0.04 |
| 36 | change | hips.hem.drop.left_back | 89–96, 114–129, 138–142 | 114 | 0.50554 | 0.42392 | 0.04 |
| 37 | step | hips.hem.drop.left_back | 89, 114 | 114 | 5.2757e-05 | -0.059242 | 0.04 |
| 38 | change | hips.hem.drop.left_front | 89–97, 113–148, 150–154 | 114 | 0.51013 | 0.31264 | 0.04 |
| 39 | step | hips.hem.drop.left_front | 89–90, 97–98, 113–114, 129–130, 138–139, 143 | 89 | -0.00031797 | -0.12798 | 0.04 |
| 40 | change | hips.hem.drop.right | 89–96, 114–129, 138–142, 151–153 | 127 | 0.43858 | 0.33894 | 0.04 |
| 41 | step | hips.hem.drop.right | 89, 114 | 114 | 3.9652e-05 | -0.066612 | 0.04 |
| 42 | change | hips.hem.drop.right_back | 89–96, 114–129, 138–142, 151–154 | 127 | 0.50309 | 0.40237 | 0.04 |
| 43 | step | hips.hem.drop.right_back | 89, 114 | 114 | 3.8016e-05 | -0.064912 | 0.04 |
| 44 | change | hips.hem.drop.right_front | 89–97, 114–156 | 127 | 0.4828 | 0.27593 | 0.04 |
| 45 | step | hips.hem.drop.right_front | 89, 97–98, 113–114, 129–130, 138–139, 143–144 | 114 | 0.00020864 | -0.13918 | 0.04 |
| 46 | change | hips.hem.min_radius | 114–121, 125–128, 139–141 | 127 | 0.65168 | 0.55414 | 0.091236 |
| 47 | change | hips.hem.off_center | 89–97, 113–155 | 127 | 0.034956 | 0.22595 | 0.05 |
| 48 | step | hips.hem.off_center | 89, 97–98, 113–114, 138, 143 | 89 | 0.0003622 | 0.1243 | 0.05 |
| 49 | change | hips.lining.depth | 120–121, 126–127 | 127 | 1.2056 | 1.0817 | 0.12056 |
| 50 | change | hips.lining.min_radius | 90–96, 114–129, 138–142 | 127 | 0.59557 | 0.46994 | 0.08338 |
| 51 | change | hips.lining.off_center | 114–128, 139–142 | 141 | 0.0057469 | 0.075271 | 0.05 |
| 52 | change | hips.tunic.off_center | 89–97, 113–155 | 127 | 0.022805 | 0.19928 | 0.05 |
| 53 | step | hips.tunic.off_center | 89, 97, 113–114, 138, 143 | 89 | 0.00029315 | 0.10532 | 0.05 |
| 54 | change | leg.L.calf.min_radius | 89–96, 113–146, 150–154 | 127 | 0.27349 | 0.098478 | 0.038289 |
| 55 | step | leg.L.calf.min_radius | 89, 97, 114, 130, 138, 143–144 | 114 | 6.7297e-05 | -0.11728 | 0.038182 |
| 56 | change | leg.L.calf.off_center | 89–96, 114–143, 150–154 | 127 | 0.080015 | 0.23972 | 0.05 |
| 57 | step | leg.L.calf.off_center | 89, 97, 114, 138, 143 | 114 | 1.9148e-05 | 0.114 | 0.05 |
| 58 | change | leg.L.cuff_overlap | 118–121, 126–128, 139–140 | 127 | 0.26122 | 0.32655 | 0.04 |
| 59 | step | leg.L.cuff_overlap | 129, 139 | 139 | 3.6388e-07 | 0.041687 | 0.04 |
| 60 | change | leg.L.knee.depth | 89–96, 122–124, 129–138, 142–143, 151–153 | 90 | 0.79521 | 0.91777 | 0.079521 |
| 61 | step | leg.L.knee.depth | 89 | 89 | -1.9849e-06 | 0.11508 | 0.079521 |
| 62 | change | leg.L.knee.off_center | 89–96, 129–130, 138 | 90 | 0.098301 | 0.1569 | 0.05 |
| 63 | step | leg.L.knee.off_center | 89 | 89 | -9.8452e-07 | 0.055149 | 0.05 |
| 64 | change | leg.L.thigh.depth | 114–128, 139–141 | 139 | 0.74415 | 0.83675 | 0.074415 |
| 65 | step | leg.L.thigh.depth | 114, 130, 143 | 143 | -4.9696e-05 | -0.10759 | 0.0744 |
| 66 | change | leg.R.calf.depth | 139–140 | 139 | 0.72252 | 0.79564 | 0.072252 |
| 67 | change | leg.R.calf.min_radius | 89–96, 114–129, 138–142 | 90 | 0.26155 | 0.13079 | 0.036616 |
| 68 | step | leg.R.calf.min_radius | 89, 97, 114, 129 | 114 | 0.00051933 | -0.11097 | 0.036676 |
| 69 | change | leg.R.calf.off_center | 89–96, 114–129, 139–142 | 90 | 0.088223 | 0.22408 | 0.05 |
| 70 | step | leg.R.calf.off_center | 89, 97, 114 | 114 | -0.00033307 | 0.11811 | 0.05 |
| 71 | change | leg.R.knee.depth | 123–124, 128–129, 138–142, 151–154 | 141 | 0.8113 | 0.91877 | 0.08113 |
| 72 | change | leg.R.knee.off_center | 140–142 | 141 | 0.1059 | 0.15703 | 0.05 |
| 73 | change | leg.R.thigh.depth | 90–95, 114 | 90 | 0.74175 | 0.82318 | 0.074175 |
| 74 | step | leg.R.thigh.depth | 114 | 114 | 7.4786e-05 | 0.076459 | 0.074177 |
| 75 | change | rig.Elbow.L.turn_deg | 97–99, 113–114, 138–139 | 114 | 0.23063 | 77.748 | 15 |
| 76 | new risk | rig.Elbow.L.turn_deg | 97–98, 114 | 114 | 0.23063 | 77.748 | 35 |
| 77 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 97–99, 113–114, 138–139 | 114 | 6.9188 | 2332.5 | 450 |
| 78 | step | rig.Elbow.L.turn_deg | 97, 99–100, 113–115, 138, 140 | 115 | -0.0046832 | -77.475 | 15 |
| 79 | change | rig.Elbow.R.turn_deg | 114 | 114 | 0.18486 | 16.751 | 15 |
| 80 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 114 | 114 | 5.5458 | 502.54 | 450 |
| 81 | step | rig.Elbow.R.turn_deg | 115 | 115 | 0.00079117 | -16.588 | 15 |
| 82 | change | rig.Hand.L.turn_deg | 97–99, 113–114, 138–139 | 114 | 0.33287 | 77.748 | 15 |
| 83 | new risk | rig.Hand.L.turn_deg | 97–98, 114, 138–139 | 114 | 0.33287 | 77.748 | 35 |
| 84 | angular speed (deg/s) | rig.Hand.L.turn_deg | 97–99, 113–114, 138–139 | 114 | 9.9861 | 2332.5 | 450 |
| 85 | step | rig.Hand.L.turn_deg | 97, 99–100, 113–115, 138, 140 | 115 | 0.024618 | -77.475 | 15 |
| 86 | change | rig.Hand.R.turn_deg | 114 | 114 | 0.20106 | 16.714 | 15 |
| 87 | angular speed (deg/s) | rig.Hand.R.turn_deg | 114 | 114 | 6.0318 | 501.41 | 450 |
| 88 | step | rig.Hand.R.turn_deg | 115 | 115 | -0.014569 | -16.529 | 15 |
| 89 | change | rig.Head.turn_deg | 97–98, 114, 139 | 114 | 0.2464 | 29.348 | 15 |
| 90 | angular speed (deg/s) | rig.Head.turn_deg | 97–98, 114, 139 | 114 | 7.3921 | 880.45 | 450 |
| 91 | step | rig.Head.turn_deg | 114–115 | 115 | -0.042426 | -29.025 | 15 |
| 92 | change | rig.Hem.L.socket | 89–97, 113–155 | 127 | 0.046782 | 0.29431 | 0.05 |
| 93 | step | rig.Hem.L.socket | 89–90, 97–98, 113–114, 130, 138, 143, 156 | 114 | -0.00069425 | 0.16175 | 0.05 |
| 94 | change | rig.Hem.R.socket | 89–97, 113–155 | 127 | 0.06019 | 0.34946 | 0.05 |
| 95 | step | rig.Hem.R.socket | 89, 97–98, 113–114, 129–130, 138–139, 143–144, 156 | 114 | -0.00037499 | 0.18354 | 0.05 |
| 96 | change | rig.Neck.turn_deg | 114 | 114 | 0.1601 | 16.8 | 15 |
| 97 | angular speed (deg/s) | rig.Neck.turn_deg | 114 | 114 | 4.8031 | 504.01 | 450 |
| 98 | step | rig.Neck.turn_deg | 115 | 115 | 0.0076194 | -16.526 | 15 |
| 99 | change | rig.Pelvis.socket | 89–97, 113–155 | 127 | 0.022804 | 0.34704 | 0.05 |
| 100 | step | rig.Pelvis.socket | 89–90, 96–98, 113–114, 129–130, 138–139, 142–144 | 114 | -0.00073361 | 0.23274 | 0.05 |
| 101 | change | rig.Scarf.high.turn_deg | 114 | 114 | 0.20326 | 16.818 | 15 |
| 102 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 114 | 114 | 6.0978 | 504.55 | 450 |
| 103 | step | rig.Scarf.high.turn_deg | 115 | 115 | -0.0056565 | -16.545 | 15 |
| 104 | change | rig.Scarf.low.turn_deg | 114 | 114 | 0.20326 | 16.818 | 15 |
| 105 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 114 | 114 | 6.0977 | 504.55 | 450 |
| 106 | step | rig.Scarf.low.turn_deg | 115 | 115 | -0.0056486 | -16.545 | 15 |
| 107 | change | rig.Shin.L.turn_deg | 89, 97, 114 | 89 | 0.1924 | 34.029 | 15 |
| 108 | angular speed (deg/s) | rig.Shin.L.turn_deg | 89, 97, 114 | 89 | 5.772 | 1020.9 | 450 |
| 109 | step | rig.Shin.L.turn_deg | 89–90, 115 | 89 | -0.0061296 | 33.642 | 15 |
| 110 | change | rig.Shin.R.turn_deg | 89, 97, 113–114 | 114 | 0.31084 | 26.672 | 15 |
| 111 | angular speed (deg/s) | rig.Shin.R.turn_deg | 89, 97, 113–114 | 114 | 9.3252 | 800.16 | 450 |
| 112 | step | rig.Shin.R.turn_deg | 89–90, 113, 115 | 115 | 0.028112 | -26.078 | 15 |
| 113 | change | rig.Shoulder.L.socket | 97–133 | 109 | 6.0069e-08 | 0.149 | 0.05 |
| 114 | step | rig.Shoulder.L.socket | 98 | 98 | -5.2154e-08 | 0.052683 | 0.05 |
| 115 | change | rig.Shoulder.L.turn_deg | 97–98, 113–114, 138 | 114 | 0.24758 | 74.986 | 15 |
| 116 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 97–98, 113–114, 138 | 114 | 7.4273 | 2249.6 | 450 |
| 117 | step | rig.Shoulder.L.turn_deg | 97, 99, 113–115, 138 | 115 | -0.013807 | -74.713 | 15 |
| 118 | new risk | rig.Shoulder.L.turn_deg | 98, 114 | 114 | 0.24758 | 74.986 | 35 |
| 119 | change | rig.Shoulder.R.turn_deg | 114 | 114 | 0.14999 | 16.751 | 15 |
| 120 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 114 | 114 | 4.4997 | 502.54 | 450 |
| 121 | step | rig.Shoulder.R.turn_deg | 115 | 115 | 0.0076235 | -16.579 | 15 |
| 122 | change | rig.Thigh.L.turn_deg | 89, 114 | 89 | 0.19153 | 26.528 | 15 |
| 123 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 89, 114 | 89 | 5.7458 | 795.85 | 450 |
| 124 | step | rig.Thigh.L.turn_deg | 89–90, 115 | 89 | -0.0033531 | 26.101 | 15 |
| 125 | change | rig.Thigh.R.turn_deg | 89, 114 | 114 | 0.16136 | 21.193 | 15 |
| 126 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 89, 114 | 114 | 4.8408 | 635.78 | 450 |
| 127 | step | rig.Thigh.R.turn_deg | 89, 115 | 115 | 0.009647 | -20.787 | 15 |
| 128 | change | rig.Torso.turn_deg | 114 | 114 | 0.20326 | 16.818 | 15 |
| 129 | angular speed (deg/s) | rig.Torso.turn_deg | 114 | 114 | 6.0978 | 504.55 | 450 |
| 130 | step | rig.Torso.turn_deg | 115 | 115 | -0.0056589 | -16.545 | 15 |
| 131 | change | torso.waist.depth | 125–126 | 126 | 1.1575 | 1.3239 | 0.11575 |
| 132 | change | torso.waist.off_center | 114–127, 139–142 | 126 | 0.0076785 | 0.13507 | 0.05 |
| 133 | step | torso.waist.off_center | 114, 128, 139 | 114 | -0.00061911 | 0.085181 | 0.05 |
| 134 | change | upper.buckle.center_x | 101–126 | 109 | 0.34439 | 0.28711 | 0.04 |
| 135 | change | upper.buckle.center_y | 105–114 | 109 | 0.6489 | 0.60415 | 0.04 |
| 136 | change | upper.buckle.span_z | 99–130 | 110 | 0.17121 | 0.13972 | 0.020545 |
| 137 | change | upper.collar.intersects.tunic | 97–113 | 97 | 0 | 1 | 0.5 |
| 138 | new risk | upper.collar.intersects.tunic | 97–113 | 97 | 0 | 1 | 0.5 |
| 139 | step | upper.collar.intersects.tunic | 97, 114 | 97 | 0 | 1 | 0.5 |
| 140 | change | upper.cuff.L.intersects.strap.front | 114–130 | 114 | 0 | 1 | 0.5 |
| 141 | new risk | upper.cuff.L.intersects.strap.front | 114–130 | 114 | 0 | 1 | 0.5 |
| 142 | step | upper.cuff.L.intersects.strap.front | 114, 131 | 114 | 0 | 1 | 0.5 |
| 143 | change | upper.eye.L.center_x | 97–98, 106–107, 181–182 | 107 | 0.62134 | 0.67015 | 0.04 |
| 144 | step | upper.eye.L.center_y | 98, 174 | 98 | -0.00012906 | 0.049058 | 0.04 |
| 145 | change | upper.eye.L.center_y | 129–132 | 129 | 0.77064 | 0.83143 | 0.04 |
| 146 | reversal | upper.eye.L.center_y | 129 | 129 | -0.0068239 | 0.060625 | 0.04 |
| 147 | change | upper.eye.L.max_edge | 129–172 | 131 | 0.046746 | 0.079551 | 0.015 |
| 148 | step | upper.eye.L.max_edge | 129, 173 | 129 | 0.00071374 | 0.031647 | 0.015 |
| 149 | change | upper.eye.L.span_x | 129–172 | 131 | 0.44788 | 0.59244 | 0.053746 |
| 150 | step | upper.eye.L.span_x | 129, 173 | 129 | 0.0035054 | 0.13304 | 0.05429 |
| 151 | change | upper.eye.L.span_y | 89–97, 126–131, 133–177 | 174 | 0.50707 | 0.093357 | 0.060848 |
| 152 | step | upper.eye.L.span_y | 89–90, 98, 126, 173–174, 177–178 | 98 | 0.00093802 | 0.46824 | 0.060401 |
| 153 | reversal | upper.eye.L.span_y | 129, 132–133 | 129 | -0.10574 | 0.23256 | 0.023806 |
| 154 | change | upper.eye.L.span_z | 129–172 | 144 | 0.23254 | 0.28963 | 0.027905 |
| 155 | step | upper.eye.L.span_z | 129, 173 | 129 | 0.0020034 | 0.04147 | 0.02948 |
| 156 | change | upper.eye.R.center_x | 97–98, 104–108, 114–119, 132–152, 181–182 | 107 | -0.58291 | -0.51313 | 0.04 |
| 157 | step | upper.eye.R.center_y | 98, 174 | 98 | -9.8474e-05 | 0.048666 | 0.04 |
| 158 | change | upper.eye.R.center_y | 129–132 | 129 | 0.77053 | 0.83139 | 0.04 |
| 159 | reversal | upper.eye.R.center_y | 129 | 129 | -0.006726 | 0.060677 | 0.04 |
| 160 | change | upper.eye.R.max_edge | 129–172 | 131 | 0.047271 | 0.079603 | 0.015 |
| 161 | step | upper.eye.R.max_edge | 129, 173 | 129 | 0.00078078 | 0.031767 | 0.015 |
| 162 | change | upper.eye.R.span_x | 129–172 | 131 | 0.45016 | 0.5923 | 0.054019 |
| 163 | step | upper.eye.R.span_x | 129, 173 | 129 | 0.0039436 | 0.134 | 0.054454 |
| 164 | change | upper.eye.R.span_y | 89–97, 114–115, 126–131, 133–177 | 90 | 0.51259 | 0.094048 | 0.061511 |
| 165 | step | upper.eye.R.span_y | 89–90, 98, 126, 173–174, 177–178 | 98 | -0.00021927 | 0.47297 | 0.061373 |
| 166 | reversal | upper.eye.R.span_y | 129, 132–133 | 129 | -0.10679 | 0.232 | 0.024071 |
| 167 | change | upper.eye.R.span_z | 129–172 | 148 | 0.23778 | 0.28946 | 0.028533 |
| 168 | step | upper.eye.R.span_z | 129, 173 | 129 | 0.0022721 | 0.04185 | 0.029638 |
| 169 | change | upper.satchel.intersects.tunic | 89–97, 113–155 | 89 | 0 | 1 | 0.5 |
| 170 | step | upper.satchel.intersects.tunic | 89, 98, 113, 156 | 89 | 0 | 1 | 0.5 |
| 171 | change | upper.scarf.high.center_z | 96–98, 101–107, 110–114, 116–122, 125–128, 131–137, 140–143, 146–152, 155–158, 162–165 | 134 | 0.094523 | 0.25594 | 0.04 |
| 172 | step | upper.scarf.high.center_z | 100–101, 115–117, 122–124, 130–132, 137–140, 145–147, 153 | 138 | 4.7889e-05 | -0.051757 | 0.04 |
| 173 | change | upper.scarf.high.intersects.hood | 132–138 | 132 | 0 | 1 | 0.5 |
| 174 | new risk | upper.scarf.high.intersects.hood | 132–138 | 132 | 0 | 1 | 0.5 |
| 175 | step | upper.scarf.high.intersects.hood | 132, 139 | 132 | 0 | 1 | 0.5 |
| 176 | change | upper.scarf.high.span_x | 104–105, 118–121, 133–137, 148–151 | 135 | 0.1854 | 0.24226 | 0.022247 |
| 177 | step | upper.scarf.high.span_x | 118, 133, 138 | 133 | -0.00011721 | 0.024075 | 0.0223 |
| 178 | change | upper.scarf.high.span_z | 96–100, 102–108, 111–115, 117–123, 125–130, 132, 135–139, 141–145, 147–153, 156–159, 163–167 | 127 | 0.58156 | 0.80642 | 0.069788 |
| 179 | step | upper.scarf.high.span_z | 96, 100–102, 109–111, 115–117, 124–126, 130–131, 140–141, 145–147, 154–155 | 140 | 4.8666e-05 | 0.14617 | 0.068945 |
| 180 | change | upper.scarf.low.center_z | 98–100, 104–108, 113–116, 119–124, 128–130, 134–140, 143–145, 149–154 | 137 | 0.081351 | 0.19661 | 0.04 |
| 181 | step | upper.scarf.low.span_x | 99, 114, 129, 144 | 144 | -0.00013969 | 0.02469 | 0.02 |
| 182 | change | upper.scarf.low.span_x | 115–116, 130–131, 145–146 | 145 | 0.16155 | 0.1905 | 0.02 |
| 183 | change | upper.scarf.low.span_z | 99–101, 114–117, 120–123, 129–131, 134–138, 144–146, 150–152 | 115 | 0.43818 | 0.55477 | 0.052582 |
| 184 | step | upper.scarf.low.span_z | 99, 114, 129, 144 | 114 | -3.1746e-05 | 0.063923 | 0.052586 |
| 185 | change | upper.sheath.intersects.tunic | 99–102, 106–112 | 99 | 0 | 1 | 0.5 |
| 186 | step | upper.sheath.intersects.tunic | 99, 103, 106, 113 | 99 | 0 | 1 | 0.5 |
| 187 | change | upper.strap.front.center_x | 105–112, 114–128, 139–141 | 114 | 0.1746 | 0.083807 | 0.04 |
| 188 | step | upper.strap.front.center_x | 114 | 114 | -0.0013999 | -0.052995 | 0.04 |
| 189 | change | upper.strap.front.center_y | 101–117 | 110 | 0.53017 | 0.47272 | 0.04 |
| 190 | change | upper.strap.front.center_z | 114–122, 125–126, 139 | 126 | 0.52584 | 0.56853 | 0.04 |
| 191 | change | upper.strap.front.intersects.buckle | 130–137 | 130 | 1 | 0 | 0.5 |
| 192 | step | upper.strap.front.intersects.buckle | 130, 138 | 130 | 0 | -1 | 0.5 |
| 193 | change | upper.strap.front.max_edge | 95, 97–112, 114–127, 130–137, 139–141 | 100 | 0.032832 | 0.070041 | 0.015 |
| 194 | step | upper.strap.front.max_edge | 97–98, 113 | 98 | -1.4708e-05 | 0.018042 | 0.015 |
| 195 | change | upper.strap.front.span_y | 89–95, 114–127, 139–143 | 141 | 1.3168 | 1.0614 | 0.15802 |
| 196 | step | upper.strap.front.span_y | 89, 114 | 114 | 0.003224 | -0.21976 | 0.14818 |
| 197 | change | upper.strap.front.span_z | 90–93, 106–112, 128, 138–143, 146–148, 150–155 | 141 | 0.8332 | 0.98994 | 0.099984 |
| 198 | change | upper.strap.rear.max_edge | 99–100 | 100 | 0.032201 | 0.049516 | 0.015 |
