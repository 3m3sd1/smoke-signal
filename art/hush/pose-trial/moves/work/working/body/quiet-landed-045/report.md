# Whole-body comparison

Frames 46–145 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-045-quiet.blend

Candidate ..\..\route\quiet-landed-045.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 60–96 | 65 | 0.30216 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 61 | 61 | 5.9078e-06 | 0.092961 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 77–97 | 87 | 155.88 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 77 | 77 | 3.0231 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 77 | 77 | -0.10077 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 52–92, 94–99, 101–120 | 62 | 2.1079 | 2.8098 | 0.05 |
| 7 | step | arm.L.elbow_z | 52–53, 59–62, 76–77, 91–95, 99–102, 105–107, 113 | 77 | 0.003886 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 58–100 | 78 | 0.79607 | 0.71287 | 0.079607 |
| 9 | change | arm.L.knuckle_crown_radius | 53–101 | 75 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 60–96 | 72 | 6.0069e-08 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 61–76 | 75 | 0.21833 | 0.26096 | 0.034933 |
| 12 | change | arm.L.sleeve_80_fallback | 85–90 | 85 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 85, 91 | 85 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 53–100 | 77 | 25.08 | 1.0526e-05 | 18 |
| 15 | change | arm.L.wrist_z | 51–58, 60–91, 93–123 | 62 | 1.8974 | 3.1474 | 0.05 |
| 16 | step | arm.L.wrist_z | 52–53, 59–62, 86, 88–89, 91–95, 98–102, 105–107 | 60 | 0.0040258 | 0.66004 | 0.05 |
| 17 | reversal | arm.L.wrist_z | 76–77 | 77 | 0.0054634 | -1.1657 | 0.05 |
| 18 | change | arm.R.elbow_z | 52–100, 102–104, 106–112, 119–123 | 97 | 1.9602 | 2.3693 | 0.05 |
| 19 | step | arm.R.elbow_z | 52–53, 77, 93–95, 99–102, 105–107, 113–114 | 93 | -0.001489 | 0.21606 | 0.05 |
| 20 | change | arm.R.wrist_z | 52–86, 88–91, 93–100, 106–113, 119–124 | 97 | 1.6858 | 2.1324 | 0.05 |
| 21 | step | arm.R.wrist_z | 52–53, 92–95, 99–102, 105–107, 113–114 | 93 | -0.0024012 | 0.21917 | 0.05 |
| 22 | change | boot.L.sole.ground_z | 93–100, 107–112 | 97 | 2.3108e-07 | 0.37531 | 0.015 |
| 23 | step | boot.L.sole.ground_z | 93–96, 98–101, 107–109, 111–113 | 93 | 1.7881e-07 | 0.15014 | 0.015 |
| 24 | change | boot.L.sole.top_z | 93–100, 107–112 | 97 | 0.078443 | 0.45375 | 0.015 |
| 25 | step | boot.L.sole.top_z | 93–96, 98–101, 107–109, 111–113 | 93 | 1.5543e-07 | 0.15014 | 0.015 |
| 26 | change | boot.R.sole.ground_z | 93–100, 107–112 | 97 | 5.5997e-07 | 0.37531 | 0.015 |
| 27 | step | boot.R.sole.ground_z | 93–96, 98–101, 107–109, 111–113 | 93 | -2.3842e-07 | 0.15013 | 0.015 |
| 28 | change | boot.R.sole.top_z | 93–100, 107–112 | 97 | 0.078444 | 0.45375 | 0.015 |
| 29 | step | boot.R.sole.top_z | 93–96, 98–101, 107–109, 111–113 | 93 | -2.2439e-07 | 0.15013 | 0.015 |
| 30 | change | hips.hem.drop.back | 52–59, 77–92, 101–105 | 90 | 0.51401 | 0.42627 | 0.04 |
| 31 | step | hips.hem.drop.back | 52, 77 | 77 | -9.2237e-06 | -0.056891 | 0.04 |
| 32 | change | hips.hem.drop.front | 52–59, 76–118 | 89 | 0.53265 | 0.38422 | 0.04 |
| 33 | step | hips.hem.drop.front | 52, 60, 76–77, 101 | 77 | 0.0015778 | -0.087535 | 0.04 |
| 34 | change | hips.hem.drop.left | 52–59, 77–92, 102–105 | 84 | 0.4563 | 0.37045 | 0.04 |
| 35 | step | hips.hem.drop.left | 52, 77 | 77 | 0.001717 | -0.058713 | 0.04 |
| 36 | change | hips.hem.drop.left_back | 52–59, 77–92, 101–105 | 77 | 0.51029 | 0.42392 | 0.04 |
| 37 | step | hips.hem.drop.left_back | 52, 77 | 77 | 0.00056602 | -0.059242 | 0.04 |
| 38 | change | hips.hem.drop.left_front | 52–60, 76–118 | 89 | 0.52756 | 0.31718 | 0.04 |
| 39 | step | hips.hem.drop.left_front | 52–53, 60–61, 76–77, 92–93, 101–102, 106 | 77 | 0.0020366 | -0.12753 | 0.04 |
| 40 | change | hips.hem.drop.right | 52–59, 77–92, 101–105 | 90 | 0.43719 | 0.33894 | 0.04 |
| 41 | step | hips.hem.drop.right | 52, 77 | 77 | -1.2714e-05 | -0.066612 | 0.04 |
| 42 | change | hips.hem.drop.right_back | 52–59, 77–92, 101–105, 114–116 | 90 | 0.50176 | 0.40237 | 0.04 |
| 43 | step | hips.hem.drop.right_back | 52, 77 | 77 | -1.2602e-05 | -0.064912 | 0.04 |
| 44 | change | hips.hem.drop.right_front | 52–60, 76–93, 101–106, 113–118 | 90 | 0.4797 | 0.27593 | 0.04 |
| 45 | step | hips.hem.drop.right_front | 52–53, 60–61, 76–77, 92–93, 101–102, 106–107 | 77 | -9.3689e-05 | -0.13918 | 0.04 |
| 46 | change | hips.hem.min_radius | 77–91 | 83 | 0.66102 | 0.55591 | 0.092543 |
| 47 | change | hips.hem.off_center | 52–60, 76–118 | 90 | 0.024917 | 0.22595 | 0.05 |
| 48 | step | hips.hem.off_center | 52, 60–61, 76–77, 101, 106 | 52 | -6.5299e-05 | 0.11869 | 0.05 |
| 49 | change | hips.lining.depth | 77–85, 88–91 | 90 | 1.2157 | 1.0817 | 0.12157 |
| 50 | change | hips.lining.min_radius | 53–59, 77–92, 102–105 | 77 | 0.60386 | 0.47589 | 0.084541 |
| 51 | change | hips.lining.off_center | 53–58, 77–85, 88–91, 102–104 | 77 | 0.014469 | 0.077019 | 0.05 |
| 52 | change | hips.tunic.off_center | 52–59, 76–111, 113–118 | 90 | 0.014612 | 0.19928 | 0.05 |
| 53 | step | hips.tunic.off_center | 52, 60, 76–77, 101, 106 | 77 | -0.0011349 | 0.10287 | 0.05 |
| 54 | change | leg.L.calf.min_radius | 52–59, 76–111, 113–118 | 90 | 0.27801 | 0.098478 | 0.038921 |
| 55 | step | leg.L.calf.min_radius | 52, 60, 77, 93, 101, 106–107 | 77 | 0.00078302 | -0.11728 | 0.038327 |
| 56 | change | leg.L.calf.off_center | 52–59, 77–106, 113–117 | 90 | 0.077665 | 0.23972 | 0.05 |
| 57 | step | leg.L.calf.off_center | 52, 60, 77, 101, 106 | 77 | -0.00037888 | 0.114 | 0.05 |
| 58 | change | leg.L.cuff_overlap | 81–84, 89–91, 102–103 | 90 | 0.26122 | 0.32655 | 0.04 |
| 59 | step | leg.L.cuff_overlap | 92, 102 | 102 | -4.5214e-07 | 0.041687 | 0.04 |
| 60 | step | leg.L.knee.depth | 52 | 52 | -0.0010085 | 0.085551 | 0.083958 |
| 61 | change | leg.L.knee.depth | 59, 85–88, 91–108, 113–117 | 92 | 0.79521 | 0.91497 | 0.079521 |
| 62 | change | leg.L.knee.off_center | 92–93, 101, 105–106, 114–116 | 92 | 0.0983 | 0.15545 | 0.05 |
| 63 | change | leg.L.thigh.depth | 53, 77–91, 102–104 | 102 | 0.74502 | 0.83675 | 0.074502 |
| 64 | step | leg.L.thigh.depth | 59, 77, 93, 106 | 106 | -4.2922e-05 | -0.10759 | 0.074478 |
| 65 | change | leg.R.calf.depth | 102–104 | 102 | 0.71607 | 0.79564 | 0.071607 |
| 66 | change | leg.R.calf.min_radius | 52–59, 77–92, 102–105 | 77 | 0.26945 | 0.13792 | 0.037723 |
| 67 | step | leg.R.calf.min_radius | 52, 60, 77, 92, 101, 106 | 77 | -0.00018083 | -0.11097 | 0.037748 |
| 68 | change | leg.R.calf.off_center | 52–59, 77–91, 102–105 | 77 | 0.083807 | 0.21564 | 0.05 |
| 69 | step | leg.R.calf.off_center | 52, 60, 77 | 77 | 0.00013295 | 0.11811 | 0.05 |
| 70 | change | leg.R.knee.depth | 52–59 | 52 | 0.81786 | 0.91973 | 0.081786 |
| 71 | step | leg.R.knee.depth | 52 | 52 | 0.00023983 | 0.099788 | 0.081786 |
| 72 | step | leg.R.thigh.depth | 53, 77 | 53 | -1.5328e-05 | 0.078531 | 0.074348 |
| 73 | change | rig.Elbow.L.turn_deg | 60–62, 76–77, 101–102 | 77 | 0.3069 | 77.748 | 15 |
| 74 | new risk | rig.Elbow.L.turn_deg | 60–61, 77 | 77 | 0.3069 | 77.748 | 35 |
| 75 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 60–62, 76–77, 101–102 | 77 | 9.2071 | 2332.5 | 450 |
| 76 | step | rig.Elbow.L.turn_deg | 60, 62–63, 76–78, 101, 103 | 78 | -0.0032768 | -77.475 | 15 |
| 77 | change | rig.Elbow.R.turn_deg | 77 | 77 | 0.25208 | 16.751 | 15 |
| 78 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 77 | 77 | 7.5623 | 502.54 | 450 |
| 79 | step | rig.Elbow.R.turn_deg | 78 | 78 | -0.013154 | -16.588 | 15 |
| 80 | change | rig.Hand.L.turn_deg | 60–62, 76–77, 101–102 | 77 | 0.35142 | 77.748 | 15 |
| 81 | new risk | rig.Hand.L.turn_deg | 60–61, 77, 101–102 | 77 | 0.35142 | 77.748 | 35 |
| 82 | angular speed (deg/s) | rig.Hand.L.turn_deg | 60–62, 76–77, 101–102 | 77 | 10.543 | 2332.5 | 450 |
| 83 | step | rig.Hand.L.turn_deg | 60, 62–63, 76–78, 101, 103 | 78 | 0.0031648 | -77.475 | 15 |
| 84 | change | rig.Hand.R.turn_deg | 77 | 77 | 0.26542 | 16.714 | 15 |
| 85 | angular speed (deg/s) | rig.Hand.R.turn_deg | 77 | 77 | 7.9627 | 501.41 | 450 |
| 86 | step | rig.Hand.R.turn_deg | 78 | 78 | -0.027395 | -16.529 | 15 |
| 87 | change | rig.Head.turn_deg | 60–61, 77, 102 | 77 | 0.48888 | 29.348 | 15 |
| 88 | angular speed (deg/s) | rig.Head.turn_deg | 60–61, 77, 102 | 77 | 14.667 | 880.45 | 450 |
| 89 | step | rig.Head.turn_deg | 77–78 | 78 | -0.027903 | -29.025 | 15 |
| 90 | change | rig.Hem.L.socket | 52–60, 76–109, 113–118 | 77 | 0.045633 | 0.30176 | 0.05 |
| 91 | step | rig.Hem.L.socket | 52–53, 60–61, 76–77, 93, 101, 106, 119 | 52 | -0.00066024 | 0.16406 | 0.05 |
| 92 | change | rig.Hem.R.socket | 52–60, 76–118 | 90 | 0.066751 | 0.34946 | 0.05 |
| 93 | step | rig.Hem.R.socket | 52–53, 60–61, 76–77, 92–93, 101–102, 106–107, 119 | 77 | 0.00014776 | 0.18354 | 0.05 |
| 94 | change | rig.Neck.turn_deg | 77 | 77 | 0.31289 | 16.8 | 15 |
| 95 | angular speed (deg/s) | rig.Neck.turn_deg | 77 | 77 | 9.3866 | 504.01 | 450 |
| 96 | step | rig.Neck.turn_deg | 78 | 78 | -0.0081576 | -16.526 | 15 |
| 97 | change | rig.Pelvis.socket | 52–60, 76–106, 113–118 | 90 | 0.026165 | 0.34704 | 0.05 |
| 98 | step | rig.Pelvis.socket | 52–53, 59–61, 76–77, 92–93, 101–102, 105–107 | 77 | -0.00073504 | 0.23274 | 0.05 |
| 99 | change | rig.Scarf.high.turn_deg | 77 | 77 | 0.29286 | 16.818 | 15 |
| 100 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 77 | 77 | 8.7858 | 504.55 | 450 |
| 101 | step | rig.Scarf.high.turn_deg | 78 | 78 | -0.00095387 | -16.545 | 15 |
| 102 | change | rig.Scarf.low.turn_deg | 77 | 77 | 0.29286 | 16.818 | 15 |
| 103 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 77 | 77 | 8.7857 | 504.55 | 450 |
| 104 | step | rig.Scarf.low.turn_deg | 78 | 78 | -0.00094709 | -16.545 | 15 |
| 105 | change | rig.Shin.L.turn_deg | 52, 60, 77 | 77 | 0.81513 | 27.302 | 15 |
| 106 | angular speed (deg/s) | rig.Shin.L.turn_deg | 52, 60, 77 | 77 | 24.454 | 819.06 | 450 |
| 107 | step | rig.Shin.L.turn_deg | 52–53, 78 | 78 | -0.017953 | -26.784 | 15 |
| 108 | change | rig.Shin.R.turn_deg | 52, 60, 76–77 | 52 | 0.13782 | 26.967 | 15 |
| 109 | angular speed (deg/s) | rig.Shin.R.turn_deg | 52, 60, 76–77 | 52 | 4.1345 | 809 | 450 |
| 110 | step | rig.Shin.R.turn_deg | 52–53, 76, 78 | 52 | -0.0011733 | 26.558 | 15 |
| 111 | change | rig.Shoulder.L.socket | 60–96 | 72 | 6.0069e-08 | 0.149 | 0.05 |
| 112 | step | rig.Shoulder.L.socket | 61 | 61 | -4.6386e-10 | 0.052684 | 0.05 |
| 113 | change | rig.Shoulder.L.turn_deg | 60–61, 76–77, 101 | 77 | 0.2932 | 74.986 | 15 |
| 114 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 60–61, 76–77, 101 | 77 | 8.796 | 2249.6 | 450 |
| 115 | step | rig.Shoulder.L.turn_deg | 60, 62, 76–78, 101 | 78 | -0.0021667 | -74.713 | 15 |
| 116 | new risk | rig.Shoulder.L.turn_deg | 61, 77 | 77 | 0.2932 | 74.986 | 35 |
| 117 | change | rig.Shoulder.R.turn_deg | 77 | 77 | 0.24116 | 16.751 | 15 |
| 118 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 77 | 77 | 7.2348 | 502.54 | 450 |
| 119 | step | rig.Shoulder.R.turn_deg | 78 | 78 | -0.0021614 | -16.579 | 15 |
| 120 | change | rig.Thigh.L.turn_deg | 52, 77 | 52 | 0.17214 | 19.005 | 15 |
| 121 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 52, 77 | 52 | 5.1643 | 570.16 | 450 |
| 122 | step | rig.Thigh.L.turn_deg | 52, 78 | 52 | -0.0028576 | 18.506 | 15 |
| 123 | change | rig.Thigh.R.turn_deg | 52, 77 | 77 | 0.18623 | 21.193 | 15 |
| 124 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 52, 77 | 77 | 5.5869 | 635.78 | 450 |
| 125 | step | rig.Thigh.R.turn_deg | 52, 78 | 78 | 0.0103 | -20.787 | 15 |
| 126 | change | rig.Torso.turn_deg | 77 | 77 | 0.29286 | 16.818 | 15 |
| 127 | angular speed (deg/s) | rig.Torso.turn_deg | 77 | 77 | 8.7857 | 504.55 | 450 |
| 128 | step | rig.Torso.turn_deg | 78 | 78 | -0.0009504 | -16.545 | 15 |
| 129 | change | torso.waist.depth | 88–89 | 89 | 1.1575 | 1.3239 | 0.11575 |
| 130 | change | torso.waist.off_center | 53–55, 77–90, 102–104 | 89 | 0.0091514 | 0.13507 | 0.05 |
| 131 | step | torso.waist.off_center | 77, 91, 102 | 77 | -0.00015678 | 0.085181 | 0.05 |
| 132 | change | upper.buckle.center_x | 85–121 | 103 | 0.34298 | 0.27182 | 0.04 |
| 133 | change | upper.buckle.center_y | 100–110 | 105 | 0.64882 | 0.60364 | 0.04 |
| 134 | change | upper.buckle.span_z | 75–123 | 99 | 0.17305 | 0.13316 | 0.020766 |
| 135 | change | upper.collar.intersects.tunic | 60–76 | 60 | 0 | 1 | 0.5 |
| 136 | new risk | upper.collar.intersects.tunic | 60–76 | 60 | 0 | 1 | 0.5 |
| 137 | step | upper.collar.intersects.tunic | 60, 77 | 60 | 0 | 1 | 0.5 |
| 138 | change | upper.cuff.L.intersects.strap.front | 77–93 | 77 | 0 | 1 | 0.5 |
| 139 | new risk | upper.cuff.L.intersects.strap.front | 77–93 | 77 | 0 | 1 | 0.5 |
| 140 | step | upper.cuff.L.intersects.strap.front | 77, 94 | 77 | 0 | 1 | 0.5 |
| 141 | change | upper.eye.L.center_x | 66–67, 75–102, 144–145 | 93 | 0.66748 | 0.61616 | 0.04 |
| 142 | step | upper.eye.L.center_y | 61, 92, 137 | 92 | -1.7655e-05 | 0.060625 | 0.04 |
| 143 | change | upper.eye.L.center_y | 128–132 | 130 | 0.77063 | 0.82858 | 0.04 |
| 144 | change | upper.eye.L.max_edge | 92–135 | 92 | 0.046173 | 0.079579 | 0.015 |
| 145 | step | upper.eye.L.max_edge | 92, 136 | 92 | 4.0222e-05 | 0.031647 | 0.015 |
| 146 | change | upper.eye.L.span_x | 92–135 | 92 | 0.43039 | 0.59224 | 0.051647 |
| 147 | step | upper.eye.L.span_x | 92, 136 | 92 | 0.00040188 | 0.13304 | 0.051647 |
| 148 | change | upper.eye.L.span_y | 52–60, 89–131, 133–140 | 58 | 0.50685 | 0.090658 | 0.060822 |
| 149 | step | upper.eye.L.span_y | 52–53, 61, 89, 92, 136–137, 140–141 | 61 | -2.8144e-05 | 0.4685 | 0.06082 |
| 150 | change | upper.eye.L.span_z | 92–135 | 135 | 0.23484 | 0.29013 | 0.02818 |
| 151 | step | upper.eye.L.span_z | 92, 136 | 92 | 0.00019188 | 0.04147 | 0.030259 |
| 152 | change | upper.eye.R.center_x | 65–68, 84–103, 144–145 | 93 | -0.51872 | -0.60369 | 0.04 |
| 153 | step | upper.eye.R.center_y | 61, 92, 137 | 92 | -2.9963e-06 | 0.060677 | 0.04 |
| 154 | change | upper.eye.R.center_y | 128–132 | 130 | 0.77051 | 0.82852 | 0.04 |
| 155 | change | upper.eye.R.max_edge | 92–135 | 92 | 0.045418 | 0.079655 | 0.015 |
| 156 | step | upper.eye.R.max_edge | 92, 136 | 92 | 3.6069e-06 | 0.031767 | 0.015 |
| 157 | change | upper.eye.R.span_x | 92–135 | 92 | 0.43329 | 0.59203 | 0.051995 |
| 158 | step | upper.eye.R.span_x | 92, 136 | 92 | 0.00020271 | 0.134 | 0.051995 |
| 159 | change | upper.eye.R.span_y | 52–60, 89–131, 133–140 | 139 | 0.51305 | 0.093896 | 0.061566 |
| 160 | step | upper.eye.R.span_y | 52–53, 61, 89, 92, 136–137, 140–141 | 61 | 2.5739e-05 | 0.47286 | 0.061191 |
| 161 | change | upper.eye.R.span_z | 90–135 | 92 | 0.2208 | 0.28933 | 0.026495 |
| 162 | step | upper.eye.R.span_z | 92, 136 | 92 | 1.0258e-05 | 0.04185 | 0.026495 |
| 163 | change | upper.satchel.intersects.tunic | 52–60, 76–118 | 52 | 0 | 1 | 0.5 |
| 164 | step | upper.satchel.intersects.tunic | 52, 61, 76, 119 | 52 | 0 | 1 | 0.5 |
| 165 | change | upper.scarf.high.center_z | 59–61, 64–70, 73–77, 79–85, 88–91, 94–100, 103–106, 109–115, 118–121, 125–129 | 97 | 0.089221 | 0.25594 | 0.04 |
| 166 | step | upper.scarf.high.center_z | 63–64, 78–80, 85–87, 93–95, 100–103, 108–110, 116 | 101 | 0.0012304 | -0.051758 | 0.04 |
| 167 | change | upper.scarf.high.intersects.hood | 95–101 | 95 | 0 | 1 | 0.5 |
| 168 | new risk | upper.scarf.high.intersects.hood | 95–101 | 95 | 0 | 1 | 0.5 |
| 169 | step | upper.scarf.high.intersects.hood | 95, 102 | 95 | 0 | 1 | 0.5 |
| 170 | change | upper.scarf.high.span_x | 67–68, 81–84, 96–100, 111–114 | 98 | 0.18488 | 0.24226 | 0.022185 |
| 171 | step | upper.scarf.high.span_x | 81, 96, 101 | 96 | -9.0714e-05 | 0.024075 | 0.022215 |
| 172 | change | upper.scarf.high.span_z | 59–63, 65–71, 74–78, 80–87, 89–93, 95–96, 98–102, 104–108, 110–116, 119–122, 126–130 | 106 | 0.56917 | 0.799 | 0.0683 |
| 173 | step | upper.scarf.high.span_z | 59, 63–65, 72–74, 78–80, 87–89, 93–94, 103–104, 108–110, 117–118 | 103 | -0.0022681 | 0.14617 | 0.069013 |
| 174 | change | upper.scarf.low.center_z | 61–63, 67–71, 76–79, 82–87, 91–93, 97–102, 106–109, 112–117 | 100 | 0.079603 | 0.19661 | 0.04 |
| 175 | step | upper.scarf.low.span_x | 62, 77, 92, 107 | 107 | -0.00030342 | 0.02469 | 0.02 |
| 176 | change | upper.scarf.low.span_x | 78–79, 93–94, 108–109 | 108 | 0.16102 | 0.1905 | 0.02 |
| 177 | change | upper.scarf.low.span_z | 62–64, 77–80, 83–86, 92–94, 97–101, 107–109, 113–115 | 78 | 0.43907 | 0.55478 | 0.052688 |
| 178 | step | upper.scarf.low.span_z | 62, 77, 92, 107 | 77 | -0.00018498 | 0.063921 | 0.052735 |
| 179 | change | upper.sheath.intersects.tunic | 61–65, 69–75 | 61 | 0 | 1 | 0.5 |
| 180 | step | upper.sheath.intersects.tunic | 61, 66, 69, 76 | 61 | 0 | 1 | 0.5 |
| 181 | change | upper.strap.front.center_x | 77–114 | 89 | 0.1666 | 0.074817 | 0.04 |
| 182 | step | upper.strap.front.center_x | 77 | 77 | 2.7989e-05 | -0.052991 | 0.04 |
| 183 | change | upper.strap.front.center_y | 93–100 | 100 | 0.52591 | 0.46259 | 0.04 |
| 184 | change | upper.strap.front.center_z | 79–90, 102–104 | 89 | 0.52303 | 0.56853 | 0.04 |
| 185 | change | upper.strap.front.intersects.buckle | 93–100 | 93 | 1 | 0 | 0.5 |
| 186 | step | upper.strap.front.intersects.buckle | 93, 101 | 93 | 0 | -1 | 0.5 |
| 187 | change | upper.strap.front.max_edge | 60–75, 77–90, 93–100, 102–105 | 63 | 0.033535 | 0.070013 | 0.015 |
| 188 | step | upper.strap.front.max_edge | 61, 76 | 61 | -1.144e-05 | 0.018079 | 0.015 |
| 189 | change | upper.strap.front.span_y | 52–59, 77–90, 102–104 | 82 | 1.2891 | 1.0376 | 0.1547 |
| 190 | step | upper.strap.front.span_y | 77, 101 | 77 | 0.0011993 | -0.21975 | 0.15421 |
| 191 | change | upper.strap.front.span_z | 52–58 | 54 | 0.87461 | 1.0105 | 0.10495 |
| 192 | step | upper.strap.front.span_z | 52 | 52 | 0.0035616 | 0.10575 | 0.10415 |
| 193 | change | upper.strap.rear.span_y | 100 | 100 | 1.0406 | 1.1657 | 0.12487 |
