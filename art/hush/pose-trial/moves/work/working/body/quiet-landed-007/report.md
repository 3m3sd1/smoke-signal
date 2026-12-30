# Whole-body comparison

Frames 8–107 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-007-quiet.blend

Candidate ..\..\route\quiet-landed-007.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 22–58 | 36 | 0.30211 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 23 | 23 | -1.0131e-05 | 0.092977 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 39–59 | 49 | 159.32 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 39 | 39 | 0.61762 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 39 | 39 | 0.020587 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 14–91 | 25 | 2.0327 | 2.8046 | 0.05 |
| 7 | step | arm.L.elbow_z | 14–15, 21–24, 38–39, 53–57, 61–64, 67–69, 75 | 39 | 0.0016065 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 56–62 | 62 | 0.79333 | 0.71287 | 0.079333 |
| 9 | change | arm.L.knuckle_crown_radius | 15–63 | 18 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 22–58 | 34 | 5.9605e-08 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 23–38 | 24 | 0.21882 | 0.26097 | 0.035012 |
| 12 | change | arm.L.sleeve_80_fallback | 47–52 | 47 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 47, 53 | 47 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 15–62 | 62 | 24.111 | 1.1861e-05 | 18 |
| 15 | change | arm.L.wrist_z | 13–20, 22–93 | 25 | 1.7989 | 3.1412 | 0.05 |
| 16 | step | arm.L.wrist_z | 14–15, 21–24, 38–39, 48, 50–51, 53–57, 60–64, 67–69 | 39 | 0.0021809 | -1.1657 | 0.05 |
| 17 | change | arm.R.elbow_z | 14–54, 56–67, 69–74, 76–78, 82–94 | 59 | 2.0515 | 2.3693 | 0.05 |
| 18 | step | arm.R.elbow_z | 14–15, 39, 55–57, 61–64, 67–69, 75–76 | 55 | -0.0017602 | 0.21606 | 0.05 |
| 19 | change | arm.R.wrist_z | 14–67, 69–74, 76–78, 81–95 | 25 | 1.8646 | 1.5224 | 0.05 |
| 20 | step | arm.R.wrist_z | 14–15, 54–57, 61–64, 67–69, 75–76 | 55 | -0.0023061 | 0.21917 | 0.05 |
| 21 | change | boot.L.sole.ground_z | 55–62, 69–74 | 58 | 2.9069e-07 | 0.37531 | 0.015 |
| 22 | step | boot.L.sole.ground_z | 55–58, 60–63, 69–71, 73–75 | 55 | 1.7881e-07 | 0.15014 | 0.015 |
| 23 | change | boot.L.sole.top_z | 55–62, 69–74 | 58 | 0.078443 | 0.45375 | 0.015 |
| 24 | step | boot.L.sole.top_z | 55–58, 60–63, 69–71, 73–75 | 55 | 1.6946e-07 | 0.15014 | 0.015 |
| 25 | change | boot.R.sole.ground_z | 55–62, 69–74 | 59 | -3.937e-07 | 0.37531 | 0.015 |
| 26 | step | boot.R.sole.ground_z | 55–58, 60–63, 69–71, 73–75 | 55 | 1.7881e-07 | 0.15013 | 0.015 |
| 27 | change | boot.R.sole.top_z | 55–62, 69–74 | 59 | 0.078443 | 0.45375 | 0.015 |
| 28 | step | boot.R.sole.top_z | 55–58, 60–63, 69–71, 73–75 | 55 | 1.8349e-07 | 0.15013 | 0.015 |
| 29 | change | hips.hem.drop.back | 14–21, 39–54, 63–67 | 52 | 0.5134 | 0.42627 | 0.04 |
| 30 | step | hips.hem.drop.back | 14, 39 | 39 | -7.5189e-05 | -0.056891 | 0.04 |
| 31 | change | hips.hem.drop.front | 14–22, 38–55, 63–68, 75–80 | 39 | 0.51284 | 0.38312 | 0.04 |
| 32 | step | hips.hem.drop.front | 14, 22, 38–39, 63 | 14 | -0.00050301 | -0.088058 | 0.04 |
| 33 | change | hips.hem.drop.left | 14–21, 39–54, 64–67 | 39 | 0.43812 | 0.36624 | 0.04 |
| 34 | step | hips.hem.drop.left | 14, 39 | 39 | 2.9238e-05 | -0.058713 | 0.04 |
| 35 | change | hips.hem.drop.left_back | 14–21, 39–54, 63–67 | 39 | 0.50063 | 0.42392 | 0.04 |
| 36 | step | hips.hem.drop.left_back | 14, 39 | 39 | 2.8183e-05 | -0.059242 | 0.04 |
| 37 | change | hips.hem.drop.left_front | 14–21, 38–81 | 39 | 0.48227 | 0.31264 | 0.04 |
| 38 | step | hips.hem.drop.left_front | 14–15, 22–23, 38–39, 54–55, 63–64, 68 | 39 | 0.00018965 | -0.12753 | 0.04 |
| 39 | change | hips.hem.drop.right | 14–21, 39–54, 63–67, 76–78 | 52 | 0.44132 | 0.33894 | 0.04 |
| 40 | step | hips.hem.drop.right | 14, 39 | 39 | -0.00010216 | -0.066612 | 0.04 |
| 41 | change | hips.hem.drop.right_back | 14–21, 39–54, 63–67, 76–78 | 52 | 0.50572 | 0.40237 | 0.04 |
| 42 | step | hips.hem.drop.right_back | 14, 39 | 39 | -9.8293e-05 | -0.064912 | 0.04 |
| 43 | change | hips.hem.drop.right_front | 14–22, 38–68, 75–80 | 52 | 0.49402 | 0.27593 | 0.04 |
| 44 | step | hips.hem.drop.right_front | 14–15, 22–23, 38–39, 54–55, 63–64, 68–69 | 39 | -0.00040837 | -0.13918 | 0.04 |
| 45 | change | hips.hem.min_radius | 39–46, 51–52 | 52 | 0.65006 | 0.55414 | 0.091009 |
| 46 | change | hips.hem.off_center | 14–22, 38–80 | 52 | 0.040423 | 0.22595 | 0.05 |
| 47 | step | hips.hem.off_center | 14, 22–23, 38–39, 63, 68 | 14 | 0.00095214 | 0.12751 | 0.05 |
| 48 | step | hips.lining.min_radius | 14 | 14 | -0.00072532 | -0.084209 | 0.08336 |
| 49 | change | hips.lining.min_radius | 15–21, 39–54, 63–67 | 52 | 0.59087 | 0.46994 | 0.082721 |
| 50 | change | hips.lining.off_center | 15–20, 39–53, 64–67 | 52 | 0.012089 | 0.082074 | 0.05 |
| 51 | change | hips.tunic.off_center | 14–22, 38–68, 74–80 | 52 | 0.0282 | 0.19928 | 0.05 |
| 52 | step | hips.tunic.off_center | 14, 22, 38–39, 63, 68 | 14 | 0.00077936 | 0.10515 | 0.05 |
| 53 | change | leg.L.calf.min_radius | 14–21, 39–70, 75–80 | 52 | 0.26095 | 0.098478 | 0.036533 |
| 54 | step | leg.L.calf.min_radius | 14, 22, 39, 55, 63, 68–69 | 39 | 8.3829e-05 | -0.11728 | 0.035901 |
| 55 | change | leg.L.calf.off_center | 14–21, 39–68, 75–79 | 52 | 0.087164 | 0.23972 | 0.05 |
| 56 | step | leg.L.calf.off_center | 14, 22, 39, 63, 68 | 39 | -9.1389e-05 | 0.114 | 0.05 |
| 57 | change | leg.L.cuff_overlap | 43–46, 51–53, 64–65 | 52 | 0.26122 | 0.32655 | 0.04 |
| 58 | step | leg.L.cuff_overlap | 54, 64 | 64 | -5.4394e-07 | 0.041687 | 0.04 |
| 59 | step | leg.L.knee.depth | 14 | 14 | 0.00090501 | 0.085422 | 0.084044 |
| 60 | change | leg.L.knee.depth | 63, 67–68, 75–79 | 78 | 0.80032 | 0.9117 | 0.080032 |
| 61 | change | leg.L.knee.off_center | 76–78 | 78 | 0.10082 | 0.15416 | 0.05 |
| 62 | change | leg.L.thigh.depth | 15–17, 39–53, 64–66 | 44 | 0.74169 | 0.83636 | 0.074169 |
| 63 | step | leg.L.thigh.depth | 39, 55, 68 | 68 | 0.00011067 | -0.10759 | 0.074349 |
| 64 | change | leg.R.calf.depth | 64–66 | 64 | 0.72198 | 0.79564 | 0.072198 |
| 65 | change | leg.R.calf.min_radius | 14–21, 39–54, 63–67 | 39 | 0.27096 | 0.13792 | 0.037934 |
| 66 | step | leg.R.calf.min_radius | 14, 22, 39, 54 | 39 | -0.00014066 | -0.11097 | 0.037954 |
| 67 | change | leg.R.calf.off_center | 14–21, 39–54, 64–67 | 39 | 0.081198 | 0.21564 | 0.05 |
| 68 | step | leg.R.calf.off_center | 14, 22, 39 | 39 | 7.6729e-05 | 0.11811 | 0.05 |
| 69 | change | leg.R.knee.depth | 14–21, 39–54, 63–67 | 14 | 0.8024 | 0.91704 | 0.08024 |
| 70 | step | leg.R.knee.depth | 14 | 14 | 0.00056303 | 0.11069 | 0.08024 |
| 71 | change | leg.R.knee.off_center | 14–17, 21 | 14 | 0.10182 | 0.15644 | 0.05 |
| 72 | step | leg.R.knee.off_center | 14 | 14 | 0.0002638 | 0.052791 | 0.05 |
| 73 | step | leg.R.thigh.depth | 15, 39 | 15 | -5.2328e-05 | 0.083162 | 0.074466 |
| 74 | change | rig.Elbow.L.turn_deg | 22–24, 38–39, 63–64 | 39 | 0.11568 | 77.748 | 15 |
| 75 | new risk | rig.Elbow.L.turn_deg | 22–23, 39 | 39 | 0.11568 | 77.748 | 35 |
| 76 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 22–24, 38–39, 63–64 | 39 | 3.4705 | 2332.5 | 450 |
| 77 | step | rig.Elbow.L.turn_deg | 22, 24–25, 38–40, 63, 65 | 40 | 0.010479 | -77.475 | 15 |
| 78 | change | rig.Elbow.R.turn_deg | 39 | 39 | 0.11479 | 16.751 | 15 |
| 79 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 39 | 39 | 3.4437 | 502.54 | 450 |
| 80 | step | rig.Elbow.R.turn_deg | 40 | 40 | 0.012147 | -16.588 | 15 |
| 81 | change | rig.Hand.L.turn_deg | 22–24, 38–39, 63–64 | 39 | 0.11434 | 77.748 | 15 |
| 82 | new risk | rig.Hand.L.turn_deg | 22–23, 39, 63–64 | 39 | 0.11434 | 77.748 | 35 |
| 83 | angular speed (deg/s) | rig.Hand.L.turn_deg | 22–24, 38–39, 63–64 | 39 | 3.4301 | 2332.5 | 450 |
| 84 | step | rig.Hand.L.turn_deg | 22, 24–25, 38–40, 63, 65 | 40 | 0.0046503 | -77.475 | 15 |
| 85 | change | rig.Hand.R.turn_deg | 39 | 39 | 0.12216 | 16.714 | 15 |
| 86 | angular speed (deg/s) | rig.Hand.R.turn_deg | 39 | 39 | 3.6648 | 501.41 | 450 |
| 87 | step | rig.Hand.R.turn_deg | 40 | 40 | 0.010586 | -16.529 | 15 |
| 88 | change | rig.Head.turn_deg | 22–23, 39, 64 | 39 | 0.14094 | 29.348 | 15 |
| 89 | angular speed (deg/s) | rig.Head.turn_deg | 22–23, 39, 64 | 39 | 4.2282 | 880.45 | 450 |
| 90 | step | rig.Head.turn_deg | 39–40 | 40 | 0.013769 | -29.025 | 15 |
| 91 | change | rig.Hem.L.socket | 14–22, 38–80 | 39 | 0.067335 | 0.30176 | 0.05 |
| 92 | step | rig.Hem.L.socket | 14–15, 22–23, 38–39, 55, 63, 68, 81 | 14 | 0.0014407 | 0.16741 | 0.05 |
| 93 | change | rig.Hem.R.socket | 14–22, 38–80 | 52 | 0.045926 | 0.34946 | 0.05 |
| 94 | step | rig.Hem.R.socket | 14–15, 22–23, 38–39, 54–55, 63–64, 68–69, 81 | 39 | 2.8529e-05 | 0.18354 | 0.05 |
| 95 | change | rig.Neck.turn_deg | 39 | 39 | 0.11029 | 16.8 | 15 |
| 96 | angular speed (deg/s) | rig.Neck.turn_deg | 39 | 39 | 3.3087 | 504.01 | 450 |
| 97 | step | rig.Neck.turn_deg | 40 | 40 | 0.01158 | -16.526 | 15 |
| 98 | change | rig.Pelvis.socket | 14–22, 38–80 | 52 | 0.036407 | 0.34704 | 0.05 |
| 99 | step | rig.Pelvis.socket | 14–15, 21–23, 38–39, 54–55, 63–64, 67–69 | 39 | 0.00012934 | 0.23274 | 0.05 |
| 100 | change | rig.Scarf.high.turn_deg | 39 | 39 | 0.11808 | 16.818 | 15 |
| 101 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 39 | 39 | 3.5423 | 504.55 | 450 |
| 102 | step | rig.Scarf.high.turn_deg | 40 | 40 | 0.012137 | -16.545 | 15 |
| 103 | change | rig.Scarf.low.turn_deg | 39 | 39 | 0.11807 | 16.818 | 15 |
| 104 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 39 | 39 | 3.5422 | 504.55 | 450 |
| 105 | step | rig.Scarf.low.turn_deg | 40 | 40 | 0.012141 | -16.545 | 15 |
| 106 | change | rig.Shin.L.turn_deg | 14, 22, 39 | 39 | 0.11394 | 27.302 | 15 |
| 107 | angular speed (deg/s) | rig.Shin.L.turn_deg | 14, 22, 39 | 39 | 3.4183 | 819.06 | 450 |
| 108 | step | rig.Shin.L.turn_deg | 14–15, 40 | 40 | 0.012442 | -26.784 | 15 |
| 109 | change | rig.Shin.R.turn_deg | 14, 22, 38–39 | 14 | 0.30754 | 29.827 | 15 |
| 110 | angular speed (deg/s) | rig.Shin.R.turn_deg | 14, 22, 38–39 | 14 | 9.2262 | 894.8 | 450 |
| 111 | step | rig.Shin.R.turn_deg | 14–15, 38, 40 | 14 | 0.016614 | 28.916 | 15 |
| 112 | change | rig.Shoulder.L.socket | 22–58 | 34 | 5.9605e-08 | 0.149 | 0.05 |
| 113 | step | rig.Shoulder.L.socket | 23 | 23 | 5.9373e-08 | 0.052683 | 0.05 |
| 114 | change | rig.Shoulder.L.turn_deg | 22–23, 38–39, 63 | 39 | 0.10843 | 74.986 | 15 |
| 115 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 22–23, 38–39, 63 | 39 | 3.2528 | 2249.6 | 450 |
| 116 | step | rig.Shoulder.L.turn_deg | 22, 24, 38–40, 63 | 40 | 0.014776 | -74.713 | 15 |
| 117 | new risk | rig.Shoulder.L.turn_deg | 23, 39 | 39 | 0.10843 | 74.986 | 35 |
| 118 | change | rig.Shoulder.R.turn_deg | 39 | 39 | 0.11216 | 16.751 | 15 |
| 119 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 39 | 39 | 3.3648 | 502.54 | 450 |
| 120 | step | rig.Shoulder.R.turn_deg | 40 | 40 | 0.016272 | -16.579 | 15 |
| 121 | change | rig.Thigh.L.turn_deg | 14, 39 | 14 | 0.18664 | 19.095 | 15 |
| 122 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 14, 39 | 14 | 5.5993 | 572.84 | 450 |
| 123 | step | rig.Thigh.L.turn_deg | 14, 40 | 14 | -0.013373 | 18.798 | 15 |
| 124 | change | rig.Thigh.R.turn_deg | 14, 39 | 14 | 0.21592 | 23.279 | 15 |
| 125 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 14, 39 | 14 | 6.4777 | 698.37 | 450 |
| 126 | step | rig.Thigh.R.turn_deg | 14–15, 40 | 14 | 0.023599 | 22.61 | 15 |
| 127 | change | rig.Torso.turn_deg | 39 | 39 | 0.11808 | 16.818 | 15 |
| 128 | angular speed (deg/s) | rig.Torso.turn_deg | 39 | 39 | 3.5423 | 504.55 | 450 |
| 129 | step | rig.Torso.turn_deg | 40 | 40 | 0.012132 | -16.545 | 15 |
| 130 | change | torso.waist.depth | 50–51 | 51 | 1.1587 | 1.3239 | 0.11587 |
| 131 | change | torso.waist.off_center | 15–20, 39–52, 64–66 | 51 | 0.0060507 | 0.13507 | 0.05 |
| 132 | step | torso.waist.off_center | 15, 39, 53, 64 | 39 | -0.00015541 | 0.085181 | 0.05 |
| 133 | change | upper.buckle.span_z | 73–91 | 82 | 0.16609 | 0.13757 | 0.02 |
| 134 | change | upper.collar.intersects.tunic | 22–38 | 22 | 0 | 1 | 0.5 |
| 135 | new risk | upper.collar.intersects.tunic | 22–38 | 22 | 0 | 1 | 0.5 |
| 136 | step | upper.collar.intersects.tunic | 22, 39 | 22 | 0 | 1 | 0.5 |
| 137 | change | upper.cuff.L.intersects.strap.front | 39–55 | 39 | 0 | 1 | 0.5 |
| 138 | new risk | upper.cuff.L.intersects.strap.front | 39–55 | 39 | 0 | 1 | 0.5 |
| 139 | step | upper.cuff.L.intersects.strap.front | 39, 56 | 39 | 0 | 1 | 0.5 |
| 140 | change | upper.eye.L.center_x | 28–32, 69–100, 106–107 | 80 | 0.66962 | 0.61697 | 0.04 |
| 141 | step | upper.eye.L.center_y | 23, 54, 99 | 54 | 1.239e-07 | 0.060625 | 0.04 |
| 142 | change | upper.eye.L.center_y | 38–40 | 39 | 0.77062 | 0.81981 | 0.04 |
| 143 | change | upper.eye.L.max_edge | 54–97 | 54 | 0.046043 | 0.079579 | 0.015 |
| 144 | step | upper.eye.L.max_edge | 54, 98 | 54 | 6.3447e-06 | 0.031647 | 0.015 |
| 145 | change | upper.eye.L.span_x | 54–97 | 55 | 0.43898 | 0.59239 | 0.052678 |
| 146 | step | upper.eye.L.span_x | 54, 98 | 54 | 9.9498e-05 | 0.13304 | 0.052668 |
| 147 | change | upper.eye.L.span_y | 14–22, 37–42, 51–102 | 38 | 0.092327 | 0.53356 | 0.02 |
| 148 | step | upper.eye.L.span_y | 14–15, 23, 51, 54, 98–99, 102–103 | 23 | 0.00015784 | 0.4682 | 0.060384 |
| 149 | reversal | upper.eye.L.span_y | 38, 43 | 38 | -0.20406 | 0.02282 | 0.035567 |
| 150 | change | upper.eye.L.span_z | 54–97 | 66 | 0.2378 | 0.28951 | 0.028536 |
| 151 | step | upper.eye.L.span_z | 54, 98 | 54 | 3.2559e-05 | 0.04147 | 0.028548 |
| 152 | change | upper.eye.R.center_x | 28–32, 69–101, 106–107 | 85 | -0.51268 | -0.60229 | 0.04 |
| 153 | step | upper.eye.R.center_y | 23, 54, 99 | 54 | 4.3854e-06 | 0.060677 | 0.04 |
| 154 | change | upper.eye.R.center_y | 39–40 | 39 | 0.7705 | 0.81862 | 0.04 |
| 155 | change | upper.eye.R.max_edge | 54–97 | 54 | 0.0461 | 0.079655 | 0.015 |
| 156 | step | upper.eye.R.max_edge | 54, 98 | 54 | 1.1718e-06 | 0.031767 | 0.015 |
| 157 | change | upper.eye.R.span_x | 54–97 | 56 | 0.43876 | 0.5923 | 0.052651 |
| 158 | step | upper.eye.R.span_x | 54, 98 | 54 | 6.0221e-05 | 0.134 | 0.05264 |
| 159 | change | upper.eye.R.span_y | 14–22, 37–42, 51–102 | 39 | 0.093845 | 0.5708 | 0.02 |
| 160 | step | upper.eye.R.span_y | 14–15, 23, 39, 51, 54, 98–99, 102–103 | 23 | -3.838e-05 | 0.47298 | 0.061356 |
| 161 | reversal | upper.eye.R.span_y | 38, 42–43 | 38 | -0.20791 | 0.022368 | 0.036212 |
| 162 | change | upper.eye.R.span_z | 54–98 | 70 | 0.2192 | 0.28952 | 0.026304 |
| 163 | step | upper.eye.R.span_z | 54, 98 | 54 | 6.6502e-06 | 0.04185 | 0.028585 |
| 164 | change | upper.satchel.intersects.tunic | 14–22, 38–80 | 14 | 0 | 1 | 0.5 |
| 165 | step | upper.satchel.intersects.tunic | 14, 23, 38, 81 | 14 | 0 | 1 | 0.5 |
| 166 | change | upper.scarf.high.center_z | 21–23, 26–32, 35–39, 41–47, 50–53, 56–62, 65–68, 71–77, 80–83, 87–91 | 59 | 0.093977 | 0.25594 | 0.04 |
| 167 | step | upper.scarf.high.center_z | 25–26, 40–42, 47–49, 55–57, 62–65, 70–72, 78 | 63 | -0.00035211 | -0.051759 | 0.04 |
| 168 | change | upper.scarf.high.intersects.hood | 57–63 | 57 | 0 | 1 | 0.5 |
| 169 | new risk | upper.scarf.high.intersects.hood | 57–63 | 57 | 0 | 1 | 0.5 |
| 170 | step | upper.scarf.high.intersects.hood | 57, 64 | 57 | 0 | 1 | 0.5 |
| 171 | change | upper.scarf.high.span_x | 29–30, 43–46, 58–62, 73–76 | 60 | 0.18564 | 0.24226 | 0.022277 |
| 172 | step | upper.scarf.high.span_x | 43, 58, 63 | 58 | 2.2029e-05 | 0.024074 | 0.022285 |
| 173 | change | upper.scarf.high.span_z | 21–25, 27–33, 36–40, 42–48, 50–55, 57, 60–64, 66–70, 72–78, 81–84, 87–92 | 52 | 0.57893 | 0.80642 | 0.069472 |
| 174 | step | upper.scarf.high.span_z | 21, 25–27, 34–36, 40–42, 49–51, 55–56, 65–66, 70–72, 79–80 | 65 | -4.4318e-05 | 0.14617 | 0.069669 |
| 175 | change | upper.scarf.low.center_z | 23–25, 29–33, 38–41, 44–49, 53–55, 59–65, 68–71, 74–79, 91 | 62 | 0.079956 | 0.19661 | 0.04 |
| 176 | step | upper.scarf.low.span_x | 24, 39, 54, 69 | 69 | 0.00018945 | 0.024689 | 0.02 |
| 177 | change | upper.scarf.low.span_x | 40–41, 55–56, 70–71 | 70 | 0.16127 | 0.1905 | 0.02 |
| 178 | change | upper.scarf.low.span_z | 24–26, 39–42, 45–48, 54–56, 59–63, 69–71, 75–77 | 40 | 0.43801 | 0.55478 | 0.052562 |
| 179 | step | upper.scarf.low.span_z | 24, 39, 54, 69 | 39 | -0.00013264 | 0.063922 | 0.052584 |
| 180 | change | upper.sheath.intersects.tunic | 23–27, 31–37 | 23 | 0 | 1 | 0.5 |
| 181 | step | upper.sheath.intersects.tunic | 23, 28, 31, 38 | 23 | 0 | 1 | 0.5 |
| 182 | change | upper.strap.front.center_x | 39–52, 64–67 | 51 | 0.13819 | 0.074817 | 0.04 |
| 183 | step | upper.strap.front.center_x | 39 | 39 | -8.6571e-05 | -0.052989 | 0.04 |
| 184 | change | upper.strap.front.center_y | 21 | 21 | 0.4796 | 0.52068 | 0.04 |
| 185 | change | upper.strap.front.intersects.buckle | 23–25, 55–62 | 23 | 1 | 0 | 0.5 |
| 186 | step | upper.strap.front.intersects.buckle | 23, 26, 55, 63 | 23 | 0 | -1 | 0.5 |
| 187 | change | upper.strap.front.max_edge | 22–37, 39–52, 55–62, 64–66 | 25 | 0.033919 | 0.069955 | 0.015 |
| 188 | step | upper.strap.front.max_edge | 23, 38 | 23 | 6.7697e-07 | 0.018108 | 0.015 |
| 189 | change | upper.strap.front.span_y | 15–21, 39–53, 64–67 | 40 | 1.3236 | 1.0386 | 0.15883 |
| 190 | step | upper.strap.front.span_y | 39 | 39 | -5.7458e-05 | -0.21976 | 0.15887 |
| 191 | change | upper.strap.front.span_z | 14–21, 39–53 | 39 | 0.83546 | 0.98882 | 0.10025 |
| 192 | step | upper.strap.front.span_z | 14 | 14 | 0.00059761 | 0.10264 | 0.099627 |
