# Whole-body comparison

Frames 195–294 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-194-quiet.blend

Candidate ..\..\route\quiet-landed-194.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 209–245 | 224 | 0.30227 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 210 | 210 | 1.8639e-06 | 0.092864 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 226–246 | 236 | 158.54 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 226 | 226 | 4.3588 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 226 | 226 | 0.14529 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 201–241, 243–268 | 211 | 2.1617 | 2.8145 | 0.05 |
| 7 | step | arm.L.elbow_z | 201–202, 208–211, 225–226, 240–244, 248–251, 254–256, 262 | 226 | -0.00079513 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 231–249 | 237 | 0.7934 | 0.71287 | 0.07934 |
| 9 | change | arm.L.knuckle_crown_radius | 202–250 | 221 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 209–245 | 220 | 1.1921e-07 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 210–225 | 211 | 0.21823 | 0.26095 | 0.034916 |
| 12 | change | arm.L.sleeve_80_fallback | 234–239 | 234 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 234, 240 | 234 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 202–249 | 238 | 24.055 | 8.7486e-06 | 18 |
| 15 | change | arm.L.wrist_z | 201–240, 242–270 | 211 | 1.9659 | 3.1534 | 0.05 |
| 16 | step | arm.L.wrist_z | 201–202, 208–211, 225–226, 235, 237–238, 240–244, 247–251, 254–256 | 226 | -0.0012603 | -1.1657 | 0.05 |
| 17 | change | arm.R.elbow_z | 201–254, 256–261, 263–266 | 245 | 2.0016 | 2.3699 | 0.05 |
| 18 | step | arm.R.elbow_z | 201–202, 226, 242–244, 248–251, 254–256, 262–263 | 242 | 0.00032842 | 0.21606 | 0.05 |
| 19 | change | arm.R.wrist_z | 201–249, 251–254, 256–261, 263–266 | 245 | 1.7293 | 2.1328 | 0.05 |
| 20 | step | arm.R.wrist_z | 201–202, 241–244, 248–251, 254–256, 262–263 | 242 | 0.00025415 | 0.21917 | 0.05 |
| 21 | change | boot.L.sole.ground_z | 242–249, 256–261 | 246 | -2.4575e-07 | 0.37531 | 0.015 |
| 22 | step | boot.L.sole.ground_z | 242–245, 247–250, 256–258, 260–262 | 242 | -1.9723e-13 | 0.15014 | 0.015 |
| 23 | change | boot.L.sole.top_z | 242–249, 256–261 | 246 | 0.078443 | 0.45375 | 0.015 |
| 24 | step | boot.L.sole.top_z | 242–245, 247–250, 256–258, 260–262 | 242 | -2.1649e-13 | 0.15014 | 0.015 |
| 25 | change | boot.R.sole.ground_z | 242–249, 256–261 | 246 | 2.0234e-07 | 0.37531 | 0.015 |
| 26 | step | boot.R.sole.ground_z | 242–245, 247–250, 256–258, 260–262 | 242 | -2.3842e-07 | 0.15013 | 0.015 |
| 27 | change | boot.R.sole.top_z | 242–249, 256–261 | 246 | 0.078443 | 0.45375 | 0.015 |
| 28 | step | boot.R.sole.top_z | 242–245, 247–250, 256–258, 260–262 | 242 | -2.5245e-07 | 0.15013 | 0.015 |
| 29 | change | hips.hem.drop.back | 201–208, 226–241, 250–254, 263–265 | 239 | 0.51184 | 0.42627 | 0.04 |
| 30 | step | hips.hem.drop.back | 201, 226 | 226 | -0.00044007 | -0.056891 | 0.04 |
| 31 | change | hips.hem.drop.front | 201–209, 225–242, 244–255, 262–267 | 226 | 0.52413 | 0.38312 | 0.04 |
| 32 | step | hips.hem.drop.front | 201, 209, 225–226, 250 | 226 | -0.00080742 | -0.087535 | 0.04 |
| 33 | change | hips.hem.drop.left | 202–208, 226–240, 251–254 | 226 | 0.44302 | 0.36624 | 0.04 |
| 34 | step | hips.hem.drop.left | 226 | 226 | -0.0010547 | -0.058713 | 0.04 |
| 35 | change | hips.hem.drop.left_back | 201–208, 226–241, 250–254 | 226 | 0.50872 | 0.42392 | 0.04 |
| 36 | step | hips.hem.drop.left_back | 201, 226 | 226 | -0.00046387 | -0.059242 | 0.04 |
| 37 | change | hips.hem.drop.left_front | 201–209, 225–267 | 226 | 0.5163 | 0.31264 | 0.04 |
| 38 | step | hips.hem.drop.left_front | 201–202, 209–210, 225–226, 241–242, 250–251, 255 | 226 | -0.0011459 | -0.12753 | 0.04 |
| 39 | change | hips.hem.drop.right | 201–208, 226–241, 250–254, 263–265 | 239 | 0.43919 | 0.33894 | 0.04 |
| 40 | step | hips.hem.drop.right | 201, 226 | 226 | 0.00035878 | -0.066612 | 0.04 |
| 41 | change | hips.hem.drop.right_back | 201–208, 226–241, 250–254, 263–266 | 239 | 0.50369 | 0.40237 | 0.04 |
| 42 | step | hips.hem.drop.right_back | 201, 226 | 226 | 0.00034421 | -0.064912 | 0.04 |
| 43 | change | hips.hem.drop.right_front | 201–209, 226–242, 245–267 | 239 | 0.48226 | 0.27593 | 0.04 |
| 44 | step | hips.hem.drop.right_front | 201–202, 209–210, 225–226, 241–242, 250–251, 255–256 | 226 | 0.00066821 | -0.13918 | 0.04 |
| 45 | change | hips.hem.min_radius | 207, 226–233, 238–239, 253 | 226 | 0.65207 | 0.55605 | 0.09129 |
| 46 | change | hips.hem.off_center | 201–209, 225–267 | 239 | 0.040188 | 0.22595 | 0.05 |
| 47 | step | hips.hem.off_center | 201, 209–210, 225–226, 250, 255 | 201 | -6.2961e-05 | 0.12276 | 0.05 |
| 48 | change | hips.lining.depth | 226–228, 238–239 | 226 | 1.2079 | 1.0859 | 0.12079 |
| 49 | change | hips.lining.min_radius | 201–208, 226–241, 250–254 | 239 | 0.59235 | 0.46994 | 0.082929 |
| 50 | step | hips.lining.min_radius | 201 | 201 | 0.00028869 | -0.091821 | 0.08377 |
| 51 | change | hips.lining.off_center | 202–207, 226–240, 251–254 | 239 | 0.014594 | 0.082074 | 0.05 |
| 52 | change | hips.tunic.off_center | 201–209, 225–267 | 239 | 0.023765 | 0.19928 | 0.05 |
| 53 | step | hips.tunic.off_center | 201, 209, 225–226, 250, 255 | 201 | -0.00014476 | 0.10626 | 0.05 |
| 54 | change | leg.L.calf.min_radius | 201–208, 225–267 | 239 | 0.27625 | 0.098478 | 0.038675 |
| 55 | step | leg.L.calf.min_radius | 201, 209, 226, 242, 250, 255 | 226 | 1.0844e-05 | -0.11728 | 0.038527 |
| 56 | change | leg.L.calf.off_center | 201–208, 226–255, 262–266 | 239 | 0.078755 | 0.23972 | 0.05 |
| 57 | step | leg.L.calf.off_center | 201, 209, 226, 250, 255 | 226 | -1.8286e-06 | 0.114 | 0.05 |
| 58 | change | leg.L.cuff_overlap | 230–233, 238–240, 251–252 | 239 | 0.26122 | 0.32655 | 0.04 |
| 59 | step | leg.L.cuff_overlap | 241, 251 | 251 | 3.163e-07 | 0.041687 | 0.04 |
| 60 | change | leg.L.knee.depth | 201–208, 225–226, 234–236, 241–250, 252–258, 262–266 | 250 | 0.80051 | 0.91747 | 0.080051 |
| 61 | step | leg.L.knee.depth | 201 | 201 | -0.0018429 | 0.10484 | 0.081422 |
| 62 | change | leg.L.knee.off_center | 201, 204–208, 241–242, 250, 254–255, 263–266 | 250 | 0.10091 | 0.15674 | 0.05 |
| 63 | step | leg.L.knee.off_center | 201 | 201 | -0.00085134 | 0.050421 | 0.05 |
| 64 | step | leg.L.thigh.depth | 202, 208, 226, 242, 255 | 255 | 2.6299e-05 | -0.10759 | 0.074493 |
| 65 | change | leg.L.thigh.depth | 226–240, 251–253 | 251 | 0.74484 | 0.83675 | 0.074484 |
| 66 | change | leg.R.calf.depth | 251–254 | 251 | 0.71612 | 0.79564 | 0.071612 |
| 67 | change | leg.R.calf.min_radius | 201–208, 226–241, 251–254 | 226 | 0.26921 | 0.13792 | 0.03769 |
| 68 | step | leg.R.calf.min_radius | 201, 209, 226, 241, 255 | 226 | -0.0003016 | -0.11097 | 0.037732 |
| 69 | change | leg.R.calf.off_center | 201–208, 226–241, 251–254 | 226 | 0.084654 | 0.21564 | 0.05 |
| 70 | step | leg.R.calf.off_center | 201, 209, 226 | 226 | 0.00012752 | 0.11811 | 0.05 |
| 71 | change | leg.R.knee.depth | 201–208 | 201 | 0.8139 | 0.91907 | 0.08139 |
| 72 | step | leg.R.knee.depth | 201 | 201 | 0.0015117 | 0.10342 | 0.08139 |
| 73 | change | leg.R.knee.off_center | 201 | 201 | 0.10709 | 0.15738 | 0.05 |
| 74 | step | leg.R.thigh.depth | 202, 226 | 202 | -8.8879e-05 | 0.07937 | 0.074376 |
| 75 | change | rig.Elbow.L.turn_deg | 209–211, 225–226, 250–251 | 226 | 0.22367 | 77.748 | 15 |
| 76 | new risk | rig.Elbow.L.turn_deg | 209–210, 226 | 226 | 0.22367 | 77.748 | 35 |
| 77 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 209–211, 225–226, 250–251 | 226 | 6.7102 | 2332.5 | 450 |
| 78 | step | rig.Elbow.L.turn_deg | 209, 211–212, 225–227, 250, 252 | 227 | 0.036431 | -77.475 | 15 |
| 79 | change | rig.Elbow.R.turn_deg | 226 | 226 | 0.25865 | 16.751 | 15 |
| 80 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 226 | 226 | 7.7595 | 502.54 | 450 |
| 81 | step | rig.Elbow.R.turn_deg | 227 | 227 | 0.01481 | -16.588 | 15 |
| 82 | change | rig.Hand.L.turn_deg | 209–211, 225–226, 250–251 | 226 | 0.33087 | 77.748 | 15 |
| 83 | new risk | rig.Hand.L.turn_deg | 209–210, 226, 250–251 | 226 | 0.33087 | 77.748 | 35 |
| 84 | angular speed (deg/s) | rig.Hand.L.turn_deg | 209–211, 225–226, 250–251 | 226 | 9.926 | 2332.5 | 450 |
| 85 | step | rig.Hand.L.turn_deg | 209, 211–212, 225–227, 250, 252 | 227 | 0.070114 | -77.475 | 15 |
| 86 | change | rig.Hand.R.turn_deg | 226 | 226 | 0.15752 | 16.714 | 15 |
| 87 | angular speed (deg/s) | rig.Hand.R.turn_deg | 226 | 226 | 4.7255 | 501.41 | 450 |
| 88 | step | rig.Hand.R.turn_deg | 227 | 227 | -0.00061689 | -16.529 | 15 |
| 89 | change | rig.Head.turn_deg | 209–210, 226, 251 | 226 | 0.31793 | 29.348 | 15 |
| 90 | angular speed (deg/s) | rig.Head.turn_deg | 209–210, 226, 251 | 226 | 9.538 | 880.45 | 450 |
| 91 | step | rig.Head.turn_deg | 226–227 | 227 | 0.01771 | -29.025 | 15 |
| 92 | change | rig.Hem.L.socket | 201–209, 225–267 | 226 | 0.054822 | 0.30176 | 0.05 |
| 93 | step | rig.Hem.L.socket | 201–202, 209–210, 225–226, 242, 250, 255, 268 | 201 | 0.00019579 | 0.171 | 0.05 |
| 94 | change | rig.Hem.R.socket | 201–209, 225–268 | 239 | 0.058716 | 0.34946 | 0.05 |
| 95 | step | rig.Hem.R.socket | 201–202, 209–210, 225–226, 241–242, 250–251, 255–256, 268 | 201 | 0.0013598 | 0.18956 | 0.05 |
| 96 | change | rig.Neck.turn_deg | 226 | 226 | 0.30448 | 16.8 | 15 |
| 97 | angular speed (deg/s) | rig.Neck.turn_deg | 226 | 226 | 9.1343 | 504.01 | 450 |
| 98 | step | rig.Neck.turn_deg | 227 | 227 | 0.0057108 | -16.526 | 15 |
| 99 | change | rig.Pelvis.socket | 201–209, 225–267 | 239 | 0.030284 | 0.34704 | 0.05 |
| 100 | step | rig.Pelvis.socket | 201–202, 208–210, 225–226, 241–242, 250–251, 254–256 | 226 | 0.0004394 | 0.23274 | 0.05 |
| 101 | change | rig.Scarf.high.turn_deg | 226 | 226 | 0.27348 | 16.818 | 15 |
| 102 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 226 | 226 | 8.2045 | 504.55 | 450 |
| 103 | step | rig.Scarf.high.turn_deg | 227 | 227 | 0.013313 | -16.545 | 15 |
| 104 | change | rig.Scarf.low.turn_deg | 226 | 226 | 0.27349 | 16.818 | 15 |
| 105 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 226 | 226 | 8.2046 | 504.55 | 450 |
| 106 | step | rig.Scarf.low.turn_deg | 227 | 227 | 0.013309 | -16.545 | 15 |
| 107 | change | rig.Shin.L.turn_deg | 201, 209, 226 | 201 | 0.59776 | 28.51 | 15 |
| 108 | angular speed (deg/s) | rig.Shin.L.turn_deg | 201, 209, 226 | 201 | 17.933 | 855.31 | 450 |
| 109 | step | rig.Shin.L.turn_deg | 201–202, 227 | 201 | 0.026325 | 27.658 | 15 |
| 110 | change | rig.Shin.R.turn_deg | 201, 225–226 | 201 | 0.6156 | 27.645 | 15 |
| 111 | angular speed (deg/s) | rig.Shin.R.turn_deg | 201, 209, 225–226 | 201 | 18.468 | 829.34 | 450 |
| 112 | step | rig.Shin.R.turn_deg | 201–202, 225, 227 | 201 | -0.037044 | 26.633 | 15 |
| 113 | change | rig.Shoulder.L.socket | 209–245 | 220 | 1.1921e-07 | 0.149 | 0.05 |
| 114 | step | rig.Shoulder.L.socket | 210 | 210 | -4.2054e-07 | 0.052683 | 0.05 |
| 115 | change | rig.Shoulder.L.turn_deg | 209–210, 225–226, 250 | 226 | 0.088364 | 74.986 | 15 |
| 116 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 209–210, 225–226, 250 | 226 | 2.6509 | 2249.6 | 450 |
| 117 | step | rig.Shoulder.L.turn_deg | 209, 211, 225–227, 250 | 227 | 0.013296 | -74.713 | 15 |
| 118 | new risk | rig.Shoulder.L.turn_deg | 210, 226 | 226 | 0.088364 | 74.986 | 35 |
| 119 | change | rig.Shoulder.R.turn_deg | 226 | 226 | 0.27041 | 16.751 | 15 |
| 120 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 226 | 226 | 8.1122 | 502.54 | 450 |
| 121 | step | rig.Shoulder.R.turn_deg | 227 | 227 | 0.016482 | -16.579 | 15 |
| 122 | change | rig.Thigh.L.turn_deg | 201, 226 | 201 | 0.45062 | 21.364 | 15 |
| 123 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 201, 226 | 201 | 13.519 | 640.93 | 450 |
| 124 | step | rig.Thigh.L.turn_deg | 201–202, 227 | 201 | 0.0051282 | 20.812 | 15 |
| 125 | change | rig.Thigh.R.turn_deg | 201, 226 | 201 | 0.32218 | 21.898 | 15 |
| 126 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 201, 226 | 201 | 9.6653 | 656.94 | 450 |
| 127 | step | rig.Thigh.R.turn_deg | 201–202, 227 | 201 | -0.027041 | 21.379 | 15 |
| 128 | change | rig.Torso.turn_deg | 226 | 226 | 0.27349 | 16.818 | 15 |
| 129 | angular speed (deg/s) | rig.Torso.turn_deg | 226 | 226 | 8.2047 | 504.55 | 450 |
| 130 | step | rig.Torso.turn_deg | 227 | 227 | 0.013303 | -16.545 | 15 |
| 131 | change | torso.waist.depth | 237–238 | 238 | 1.1606 | 1.3239 | 0.11606 |
| 132 | change | torso.waist.off_center | 210–212, 226–239, 251–253 | 238 | 0.012294 | 0.13507 | 0.05 |
| 133 | step | torso.waist.off_center | 226, 240, 251 | 226 | 0.00022069 | 0.085181 | 0.05 |
| 134 | change | upper.buckle.center_x | 234–257 | 246 | 0.32871 | 0.27143 | 0.04 |
| 135 | change | upper.buckle.span_z | 225–250, 267–268 | 238 | 0.15672 | 0.13328 | 0.02 |
| 136 | change | upper.collar.intersects.tunic | 209–225 | 209 | 0 | 1 | 0.5 |
| 137 | new risk | upper.collar.intersects.tunic | 209–225 | 209 | 0 | 1 | 0.5 |
| 138 | step | upper.collar.intersects.tunic | 209, 226 | 209 | 0 | 1 | 0.5 |
| 139 | change | upper.cuff.L.intersects.strap.front | 226–242 | 226 | 0 | 1 | 0.5 |
| 140 | new risk | upper.cuff.L.intersects.strap.front | 226–242 | 226 | 0 | 1 | 0.5 |
| 141 | step | upper.cuff.L.intersects.strap.front | 226, 243 | 226 | 0 | 1 | 0.5 |
| 142 | change | upper.eye.L.center_x | 201–220, 293–294 | 215 | 0.57221 | 0.67002 | 0.04 |
| 143 | step | upper.eye.L.center_y | 210, 241, 286 | 241 | 2.0624e-07 | 0.060625 | 0.04 |
| 144 | change | upper.eye.L.center_y | 215, 243–248 | 246 | 0.7706 | 0.82846 | 0.04 |
| 145 | change | upper.eye.L.center_z | 215–219 | 215 | 1.1634 | 1.1198 | 0.04 |
| 146 | change | upper.eye.L.max_edge | 241–284 | 243 | 0.045334 | 0.079551 | 0.015 |
| 147 | step | upper.eye.L.max_edge | 241, 285 | 241 | -1.4954e-05 | 0.031647 | 0.015 |
| 148 | change | upper.eye.L.span_x | 241–284 | 242 | 0.43511 | 0.59239 | 0.052213 |
| 149 | step | upper.eye.L.span_x | 241, 285 | 241 | -0.00017529 | 0.13304 | 0.052265 |
| 150 | change | upper.eye.L.span_y | 201–209, 238–247, 249–289 | 207 | 0.50707 | 0.09181 | 0.060848 |
| 151 | step | upper.eye.L.span_y | 201–202, 210, 238, 241, 285–286, 289–290 | 210 | -8.9241e-08 | 0.46917 | 0.060848 |
| 152 | change | upper.eye.L.span_z | 202–205, 208–209, 215–219, 241–284 | 261 | 0.23012 | 0.28944 | 0.027614 |
| 153 | step | upper.eye.L.span_z | 241, 285 | 241 | -5.827e-05 | 0.04147 | 0.028411 |
| 154 | change | upper.eye.R.center_x | 201–223, 226–230, 246–280, 293–294 | 218 | -0.64157 | -0.51282 | 0.04 |
| 155 | step | upper.eye.R.center_y | 210, 241, 286 | 241 | -6.9573e-06 | 0.060677 | 0.04 |
| 156 | change | upper.eye.R.center_y | 215, 243–248 | 246 | 0.77047 | 0.82843 | 0.04 |
| 157 | change | upper.eye.R.center_z | 215–219 | 216 | 1.1184 | 1.1669 | 0.04 |
| 158 | change | upper.eye.R.max_edge | 241–284 | 243 | 0.045769 | 0.079603 | 0.015 |
| 159 | step | upper.eye.R.max_edge | 241, 285 | 241 | -1.9224e-06 | 0.031767 | 0.015 |
| 160 | change | upper.eye.R.span_x | 241–284 | 242 | 0.43656 | 0.59222 | 0.052387 |
| 161 | step | upper.eye.R.span_x | 241, 285 | 241 | -9.2047e-05 | 0.134 | 0.052414 |
| 162 | change | upper.eye.R.span_y | 201–209, 226–228, 238–247, 249–289 | 286 | 0.51197 | 0.09372 | 0.061436 |
| 163 | step | upper.eye.R.span_y | 201–202, 210, 238, 241, 285–286, 289–290 | 210 | 6.824e-06 | 0.47249 | 0.061043 |
| 164 | change | upper.eye.R.span_z | 215–219, 241–284 | 283 | 0.23773 | 0.2896 | 0.028527 |
| 165 | step | upper.eye.R.span_z | 241, 285 | 241 | -9.8948e-06 | 0.04185 | 0.028561 |
| 166 | change | upper.satchel.intersects.tunic | 201–209, 225–267 | 201 | 0 | 1 | 0.5 |
| 167 | step | upper.satchel.intersects.tunic | 201, 210, 225, 268 | 201 | 0 | 1 | 0.5 |
| 168 | change | upper.scarf.high.center_z | 208–210, 213–219, 222–226, 228–234, 237–240, 243–249, 252–255, 258–264, 267–270, 274–278 | 246 | 0.097584 | 0.25593 | 0.04 |
| 169 | step | upper.scarf.high.center_z | 212–213, 227–229, 234–236, 242–244, 249–252, 257–259, 265 | 250 | 0.00064469 | -0.051753 | 0.04 |
| 170 | change | upper.scarf.high.intersects.hood | 244–250 | 244 | 0 | 1 | 0.5 |
| 171 | new risk | upper.scarf.high.intersects.hood | 244–250 | 244 | 0 | 1 | 0.5 |
| 172 | step | upper.scarf.high.intersects.hood | 244, 251 | 244 | 0 | 1 | 0.5 |
| 173 | change | upper.scarf.high.span_x | 216–217, 230–233, 245–249, 260–263 | 247 | 0.18546 | 0.24226 | 0.022255 |
| 174 | step | upper.scarf.high.span_x | 230, 245, 250 | 245 | 0.00015084 | 0.024075 | 0.022221 |
| 175 | change | upper.scarf.high.span_z | 208–212, 214–220, 223–227, 229–235, 237–242, 244, 248–257, 259–265, 268–271, 275–279 | 255 | 0.56631 | 0.799 | 0.067957 |
| 176 | step | upper.scarf.high.span_z | 208, 212–214, 221–223, 227–229, 236–238, 242–243, 251–253, 257–259, 266–267 | 252 | -1.642e-05 | 0.14617 | 0.067451 |
| 177 | change | upper.scarf.low.center_z | 210–212, 216–221, 225–228, 231–236, 240–242, 246–251, 255–258, 261–266 | 249 | 0.084842 | 0.19661 | 0.04 |
| 178 | step | upper.scarf.low.span_x | 211, 226, 241, 256 | 256 | 0.00012908 | 0.024692 | 0.02 |
| 179 | change | upper.scarf.low.span_x | 227–228, 242–243, 257–258 | 227 | 0.15949 | 0.18878 | 0.02 |
| 180 | change | upper.scarf.low.span_z | 211–213, 226–229, 232–235, 241–243, 247–250, 256–258, 262–264 | 227 | 0.43791 | 0.55476 | 0.052549 |
| 181 | step | upper.scarf.low.span_z | 211, 226, 241, 256 | 226 | 7.3048e-05 | 0.063928 | 0.052542 |
| 182 | change | upper.sheath.intersects.tunic | 210–214, 218–224 | 210 | 0 | 1 | 0.5 |
| 183 | step | upper.sheath.intersects.tunic | 210, 215, 218, 225 | 210 | 0 | 1 | 0.5 |
| 184 | change | upper.strap.front.center_x | 226–240, 251–255 | 238 | 0.16276 | 0.074814 | 0.04 |
| 185 | step | upper.strap.front.center_x | 226 | 226 | 0.0005465 | -0.053029 | 0.04 |
| 186 | change | upper.strap.front.center_y | 237–238, 241–249 | 245 | 0.53132 | 0.46412 | 0.04 |
| 187 | change | upper.strap.front.center_z | 237–238, 251–253 | 251 | 0.52437 | 0.56607 | 0.04 |
| 188 | change | upper.strap.front.intersects.buckle | 242–249 | 242 | 1 | 0 | 0.5 |
| 189 | step | upper.strap.front.intersects.buckle | 242, 250 | 242 | 0 | -1 | 0.5 |
| 190 | change | upper.strap.front.max_edge | 209–224, 226–239, 242–249, 251–254 | 212 | 0.033173 | 0.070032 | 0.015 |
| 191 | step | upper.strap.front.max_edge | 209–210, 225 | 210 | -1.8203e-05 | 0.018085 | 0.015 |
| 192 | change | upper.strap.front.span_y | 201–208, 226–239, 251–253 | 205 | 1.2917 | 1.0697 | 0.155 |
| 193 | step | upper.strap.front.span_y | 226, 250 | 226 | -0.0015583 | -0.21971 | 0.15104 |
| 194 | change | upper.strap.front.span_z | 201–207, 251–254 | 202 | 0.86214 | 1.0041 | 0.10346 |
| 195 | step | upper.strap.front.span_z | 201 | 201 | 0.0023225 | 0.10709 | 0.10314 |
| 196 | change | upper.strap.rear.max_edge | 210–211 | 210 | 0.032624 | 0.049822 | 0.015 |
| 197 | change | upper.strap.rear.span_y | 243–249 | 243 | 1.0359 | 1.1671 | 0.12431 |
