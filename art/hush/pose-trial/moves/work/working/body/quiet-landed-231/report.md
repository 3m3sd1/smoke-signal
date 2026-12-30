# Whole-body comparison

Frames 232–331 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-231-quiet.blend

Candidate ..\..\route\quiet-landed-231.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 246–282 | 256 | 0.30211 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 247 | 247 | -3.2573e-06 | 0.092934 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 263–283 | 273 | 155.78 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 263 | 263 | 7.9983 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 263 | 263 | -0.26661 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 238–278, 280–294, 298–303, 308–322 | 248 | 2.1491 | 2.8142 | 0.05 |
| 7 | step | arm.L.elbow_z | 238–239, 245–248, 262–263, 277–281, 285–288, 291–293, 299 | 263 | 0.00099444 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 239–286 | 267 | 0.79563 | 0.71287 | 0.079563 |
| 9 | change | arm.L.knuckle_crown_radius | 239–287 | 269 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 246–282 | 258 | 6.0822e-08 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 247–262 | 261 | 0.21861 | 0.26096 | 0.034978 |
| 12 | change | arm.L.sleeve_80_fallback | 271–276 | 271 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 271, 277 | 271 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 239–286 | 267 | 24.874 | 8.5803e-06 | 18 |
| 15 | change | arm.L.wrist_z | 238–277, 279–303, 307–323 | 248 | 1.9414 | 3.1523 | 0.05 |
| 16 | step | arm.L.wrist_z | 238–239, 245–248, 262–263, 272, 274–275, 277–281, 284–288, 291–293 | 263 | 0.001714 | -1.1657 | 0.05 |
| 17 | change | arm.R.elbow_z | 238–291, 293–297, 299–304, 312–318 | 282 | 2.0491 | 2.3699 | 0.05 |
| 18 | step | arm.R.elbow_z | 238–239, 263, 279–281, 285–288, 291–293, 299–300 | 279 | 0.001317 | 0.21606 | 0.05 |
| 19 | change | arm.R.wrist_z | 238–291, 293–297, 299–304, 310–320 | 282 | 1.797 | 2.1328 | 0.05 |
| 20 | step | arm.R.wrist_z | 238–239, 278–281, 285–288, 291–293, 299–300 | 279 | 0.0018954 | 0.21917 | 0.05 |
| 21 | change | boot.L.sole.ground_z | 279–286, 293–298 | 283 | 3.5029e-07 | 0.37531 | 0.015 |
| 22 | step | boot.L.sole.ground_z | 279–282, 284–287, 293–295, 297–299 | 279 | -2.3842e-07 | 0.15014 | 0.015 |
| 23 | change | boot.L.sole.top_z | 279–286, 293–298 | 283 | 0.078443 | 0.45375 | 0.015 |
| 24 | step | boot.L.sole.top_z | 279–282, 284–287, 293–295, 297–299 | 279 | -2.0569e-07 | 0.15014 | 0.015 |
| 25 | change | boot.R.sole.ground_z | 279–286, 293–298 | 283 | 8.3136e-08 | 0.37531 | 0.015 |
| 26 | step | boot.R.sole.ground_z | 279–282, 284–287, 293–295, 297–299 | 279 | 4.1723e-07 | 0.15013 | 0.015 |
| 27 | change | boot.R.sole.top_z | 279–286, 293–298 | 283 | 0.078443 | 0.45375 | 0.015 |
| 28 | step | boot.R.sole.top_z | 279–282, 284–287, 293–295, 297–299 | 279 | 4.0788e-07 | 0.15013 | 0.015 |
| 29 | change | hips.hem.drop.back | 239–245, 263–278, 287–291, 301–302 | 276 | 0.51615 | 0.42627 | 0.04 |
| 30 | step | hips.hem.drop.back | 263 | 263 | 0.0001767 | -0.056891 | 0.04 |
| 31 | change | hips.hem.drop.front | 238–245, 262–292, 299–304 | 276 | 0.5223 | 0.38405 | 0.04 |
| 32 | step | hips.hem.drop.front | 238, 246, 262–263, 287 | 238 | -0.00039091 | -0.093826 | 0.04 |
| 33 | change | hips.hem.drop.left | 238–245, 263–278, 288–291 | 270 | 0.44413 | 0.37045 | 0.04 |
| 34 | step | hips.hem.drop.left | 238, 263 | 263 | 0.00062183 | -0.058713 | 0.04 |
| 35 | change | hips.hem.drop.left_back | 238–245, 263–278, 287–291 | 276 | 0.51086 | 0.42777 | 0.04 |
| 36 | step | hips.hem.drop.left_back | 238, 263 | 263 | 0.00060269 | -0.059242 | 0.04 |
| 37 | change | hips.hem.drop.left_front | 238–246, 262–296, 299–303 | 276 | 0.51513 | 0.31708 | 0.04 |
| 38 | step | hips.hem.drop.left_front | 238–239, 246–247, 262–263, 278–279, 287–288, 292 | 238 | -0.00052451 | -0.13463 | 0.04 |
| 39 | change | hips.hem.drop.right | 238–245, 263–278, 287–291, 300–302 | 276 | 0.4448 | 0.33894 | 0.04 |
| 40 | step | hips.hem.drop.right | 238, 263 | 263 | 0.0002412 | -0.066612 | 0.04 |
| 41 | change | hips.hem.drop.right_back | 238–245, 263–278, 287–291, 300–302 | 276 | 0.50934 | 0.40237 | 0.04 |
| 42 | step | hips.hem.drop.right_back | 238, 263 | 263 | 0.00023166 | -0.064912 | 0.04 |
| 43 | change | hips.hem.drop.right_front | 238–246, 262–305 | 276 | 0.50782 | 0.27593 | 0.04 |
| 44 | step | hips.hem.drop.right_front | 238, 246–247, 262–263, 278–279, 287–288, 292–293 | 263 | 0.00095792 | -0.13918 | 0.04 |
| 45 | change | hips.hem.min_radius | 263–277, 288–290 | 276 | 0.66733 | 0.55414 | 0.093426 |
| 46 | change | hips.hem.off_center | 238–246, 262–304 | 276 | 0.017403 | 0.22595 | 0.05 |
| 47 | step | hips.hem.off_center | 238, 246–247, 262–263, 287, 292 | 238 | 0.00038218 | 0.12663 | 0.05 |
| 48 | change | hips.lining.depth | 263–271, 273–277, 288–289 | 276 | 1.2213 | 1.0817 | 0.12213 |
| 49 | change | hips.lining.min_radius | 238–245, 263–278, 287–291 | 276 | 0.61 | 0.46994 | 0.0854 |
| 50 | step | hips.lining.min_radius | 238 | 238 | -0.00021279 | -0.08518 | 0.082984 |
| 51 | change | hips.lining.off_center | 239–244, 263–277, 288–291 | 276 | 0.010161 | 0.082074 | 0.05 |
| 52 | change | hips.tunic.min_radius | 266–270, 275–276 | 276 | 0.62969 | 0.5384 | 0.088157 |
| 53 | change | hips.tunic.off_center | 238–246, 262–304 | 276 | 0.0094586 | 0.19928 | 0.05 |
| 54 | step | hips.tunic.off_center | 238, 246, 262–263, 287, 292 | 238 | 0.00021795 | 0.11039 | 0.05 |
| 55 | change | leg.L.calf.min_radius | 238–245, 262–294, 299–303 | 276 | 0.27626 | 0.098478 | 0.038677 |
| 56 | step | leg.L.calf.min_radius | 238, 246, 263, 279, 287, 292–293 | 263 | 0.00013597 | -0.11728 | 0.038968 |
| 57 | change | leg.L.calf.off_center | 238–245, 263–292, 299–303 | 276 | 0.079516 | 0.23972 | 0.05 |
| 58 | step | leg.L.calf.off_center | 238, 246, 263, 287, 292 | 263 | -4.4747e-05 | 0.114 | 0.05 |
| 59 | change | leg.L.cuff_overlap | 267–270, 275–277, 288–289 | 276 | 0.26122 | 0.32655 | 0.04 |
| 60 | step | leg.L.cuff_overlap | 278, 288 | 288 | 1.0047e-07 | 0.041687 | 0.04 |
| 61 | change | leg.L.knee.depth | 238–245, 262–263, 271–273, 278–287, 291–292, 300–301 | 245 | 0.80059 | 0.91718 | 0.080059 |
| 62 | step | leg.L.knee.depth | 238 | 238 | -6.0023e-05 | 0.11205 | 0.080136 |
| 63 | change | leg.L.knee.off_center | 238–245, 278–279, 287 | 245 | 0.10095 | 0.15682 | 0.05 |
| 64 | step | leg.L.knee.off_center | 238 | 238 | -2.8647e-05 | 0.053683 | 0.05 |
| 65 | step | leg.L.thigh.depth | 239, 245, 263, 279, 292 | 292 | -6.9209e-05 | -0.10759 | 0.074353 |
| 66 | change | leg.L.thigh.depth | 263–277, 288–290 | 288 | 0.74376 | 0.83675 | 0.074376 |
| 67 | change | leg.R.calf.min_radius | 238–245, 263–278, 287–291 | 239 | 0.26349 | 0.13255 | 0.036888 |
| 68 | step | leg.R.calf.min_radius | 238, 246, 263, 278 | 263 | 0.00042673 | -0.11097 | 0.036846 |
| 69 | change | leg.R.calf.off_center | 238–245, 263–278, 288–291 | 239 | 0.08723 | 0.22293 | 0.05 |
| 70 | step | leg.R.calf.off_center | 238, 246, 263 | 263 | -0.00024089 | 0.11811 | 0.05 |
| 71 | change | leg.R.knee.depth | 270–278, 287–291, 300–303 | 290 | 0.80718 | 0.91877 | 0.080718 |
| 72 | change | leg.R.knee.off_center | 288–291 | 290 | 0.10402 | 0.15703 | 0.05 |
| 73 | change | leg.R.thigh.depth | 239–244 | 239 | 0.742 | 0.82256 | 0.0742 |
| 74 | step | leg.R.thigh.depth | 263 | 263 | 7.4137e-05 | 0.076459 | 0.074288 |
| 75 | change | rig.Elbow.L.turn_deg | 246–248, 262–263, 287–288 | 263 | 0.43018 | 77.748 | 15 |
| 76 | new risk | rig.Elbow.L.turn_deg | 246–247, 263 | 263 | 0.43018 | 77.748 | 35 |
| 77 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 246–248, 262–263, 287–288 | 263 | 12.905 | 2332.5 | 450 |
| 78 | step | rig.Elbow.L.turn_deg | 246, 248–249, 262–264, 287, 289 | 264 | 0.0049502 | -77.475 | 15 |
| 79 | change | rig.Elbow.R.turn_deg | 263 | 263 | 0.24642 | 16.751 | 15 |
| 80 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 263 | 263 | 7.3927 | 502.54 | 450 |
| 81 | step | rig.Elbow.R.turn_deg | 264 | 264 | 0.0086185 | -16.588 | 15 |
| 82 | change | rig.Hand.L.turn_deg | 246–248, 262–263, 287–288 | 263 | 0.49041 | 77.748 | 15 |
| 83 | new risk | rig.Hand.L.turn_deg | 246–247, 263, 287–288 | 263 | 0.49041 | 77.748 | 35 |
| 84 | angular speed (deg/s) | rig.Hand.L.turn_deg | 246–248, 262–263, 287–288 | 263 | 14.712 | 2332.5 | 450 |
| 85 | step | rig.Hand.L.turn_deg | 246, 248–249, 262–264, 287, 289 | 264 | -0.008133 | -77.475 | 15 |
| 86 | change | rig.Hand.R.turn_deg | 263 | 263 | 0.20131 | 16.714 | 15 |
| 87 | angular speed (deg/s) | rig.Hand.R.turn_deg | 263 | 263 | 6.0394 | 501.41 | 450 |
| 88 | step | rig.Hand.R.turn_deg | 264 | 264 | -0.00025853 | -16.529 | 15 |
| 89 | change | rig.Head.turn_deg | 246–247, 263, 288 | 263 | 0.20475 | 29.348 | 15 |
| 90 | angular speed (deg/s) | rig.Head.turn_deg | 246–247, 263, 288 | 263 | 6.1424 | 880.45 | 450 |
| 91 | step | rig.Head.turn_deg | 263–264 | 264 | -0.012761 | -29.025 | 15 |
| 92 | change | rig.Hem.L.socket | 238–246, 262–304 | 276 | 0.032957 | 0.29431 | 0.05 |
| 93 | step | rig.Hem.L.socket | 238–239, 246–247, 262–263, 279, 287, 292, 305 | 238 | 0.00038056 | 0.18562 | 0.05 |
| 94 | change | rig.Hem.R.socket | 238–246, 262–304 | 276 | 0.034517 | 0.34946 | 0.05 |
| 95 | step | rig.Hem.R.socket | 238, 246–247, 262–263, 278–279, 287–288, 292–293, 305 | 263 | -0.00080932 | 0.18354 | 0.05 |
| 96 | change | rig.Neck.turn_deg | 263 | 263 | 0.2781 | 16.8 | 15 |
| 97 | angular speed (deg/s) | rig.Neck.turn_deg | 263 | 263 | 8.3431 | 504.01 | 450 |
| 98 | step | rig.Neck.turn_deg | 264 | 264 | 0.0030556 | -16.526 | 15 |
| 99 | change | rig.Pelvis.socket | 238–246, 262–304 | 276 | 0.013913 | 0.34704 | 0.05 |
| 100 | step | rig.Pelvis.socket | 238–239, 245–247, 262–263, 278–279, 287–288, 291–293 | 263 | -0.0010759 | 0.23274 | 0.05 |
| 101 | change | rig.Scarf.high.turn_deg | 263 | 263 | 0.23793 | 16.818 | 15 |
| 102 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 263 | 263 | 7.138 | 504.55 | 450 |
| 103 | step | rig.Scarf.high.turn_deg | 264 | 264 | 0.0059605 | -16.545 | 15 |
| 104 | change | rig.Scarf.low.turn_deg | 263 | 263 | 0.23793 | 16.818 | 15 |
| 105 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 263 | 263 | 7.1378 | 504.55 | 450 |
| 106 | step | rig.Scarf.low.turn_deg | 264 | 264 | 0.0059632 | -16.545 | 15 |
| 107 | change | rig.Shin.L.turn_deg | 238, 246, 263 | 238 | 0.23327 | 30.408 | 15 |
| 108 | angular speed (deg/s) | rig.Shin.L.turn_deg | 238, 246, 263 | 238 | 6.9981 | 912.23 | 450 |
| 109 | step | rig.Shin.L.turn_deg | 238–239, 264 | 238 | -0.032625 | 30.321 | 15 |
| 110 | change | rig.Shin.R.turn_deg | 238, 246, 262–263 | 263 | 0.27008 | 26.672 | 15 |
| 111 | angular speed (deg/s) | rig.Shin.R.turn_deg | 238, 246, 262–263 | 263 | 8.1024 | 800.16 | 450 |
| 112 | step | rig.Shin.R.turn_deg | 238–239, 262, 264 | 264 | 0.012399 | -26.078 | 15 |
| 113 | change | rig.Shoulder.L.socket | 246–282 | 258 | 6.0822e-08 | 0.149 | 0.05 |
| 114 | step | rig.Shoulder.L.socket | 247 | 247 | 5.9199e-08 | 0.052684 | 0.05 |
| 115 | change | rig.Shoulder.L.turn_deg | 246–247, 262–263, 287 | 263 | 0.18087 | 74.986 | 15 |
| 116 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 246–247, 262–263, 287 | 263 | 5.4261 | 2249.6 | 450 |
| 117 | step | rig.Shoulder.L.turn_deg | 246, 248, 262–264, 287 | 264 | 0.025973 | -74.713 | 15 |
| 118 | new risk | rig.Shoulder.L.turn_deg | 247, 263 | 263 | 0.18087 | 74.986 | 35 |
| 119 | change | rig.Shoulder.R.turn_deg | 263 | 263 | 0.2294 | 16.751 | 15 |
| 120 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 263 | 263 | 6.8821 | 502.54 | 450 |
| 121 | step | rig.Shoulder.R.turn_deg | 264 | 264 | 0.012472 | -16.579 | 15 |
| 122 | change | rig.Thigh.L.turn_deg | 238, 263 | 238 | 0.19981 | 24.553 | 15 |
| 123 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 238, 263 | 238 | 5.9943 | 736.59 | 450 |
| 124 | step | rig.Thigh.L.turn_deg | 238–239, 264 | 238 | -0.030768 | 24.465 | 15 |
| 125 | change | rig.Thigh.R.turn_deg | 238, 263 | 263 | 0.28397 | 21.193 | 15 |
| 126 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 238, 263 | 263 | 8.5192 | 635.78 | 450 |
| 127 | step | rig.Thigh.R.turn_deg | 238, 264 | 264 | 0.0033346 | -20.787 | 15 |
| 128 | change | rig.Torso.turn_deg | 263 | 263 | 0.23794 | 16.818 | 15 |
| 129 | angular speed (deg/s) | rig.Torso.turn_deg | 263 | 263 | 7.1382 | 504.55 | 450 |
| 130 | step | rig.Torso.turn_deg | 264 | 264 | 0.0059516 | -16.545 | 15 |
| 131 | change | torso.waist.depth | 274–275 | 275 | 1.1572 | 1.3239 | 0.11572 |
| 132 | change | torso.waist.off_center | 239–243, 263–276, 288–291 | 275 | 0.0033088 | 0.13507 | 0.05 |
| 133 | step | torso.waist.off_center | 239, 263, 277, 288 | 263 | -0.00037068 | 0.085181 | 0.05 |
| 134 | change | upper.buckle.span_z | 265–278 | 269 | 0.15672 | 0.13355 | 0.02 |
| 135 | change | upper.collar.intersects.tunic | 246–262 | 246 | 0 | 1 | 0.5 |
| 136 | new risk | upper.collar.intersects.tunic | 246–262 | 246 | 0 | 1 | 0.5 |
| 137 | step | upper.collar.intersects.tunic | 246, 263 | 246 | 0 | 1 | 0.5 |
| 138 | change | upper.cuff.L.intersects.strap.front | 263–279 | 263 | 0 | 1 | 0.5 |
| 139 | new risk | upper.cuff.L.intersects.strap.front | 263–279 | 263 | 0 | 1 | 0.5 |
| 140 | step | upper.cuff.L.intersects.strap.front | 263, 280 | 263 | 0 | 1 | 0.5 |
| 141 | change | upper.eye.L.center_x | 252–256, 330–331 | 330 | 0.62562 | 0.66807 | 0.04 |
| 142 | change | upper.eye.L.center_y | 247 | 247 | 0.7747 | 0.8198 | 0.04 |
| 143 | step | upper.eye.L.center_y | 247, 278, 323 | 278 | -4.0673e-07 | 0.060625 | 0.04 |
| 144 | change | upper.eye.L.max_edge | 278–321 | 278 | 0.044931 | 0.079579 | 0.015 |
| 145 | step | upper.eye.L.max_edge | 278, 322 | 278 | 5.9661e-05 | 0.031647 | 0.015 |
| 146 | change | upper.eye.L.span_x | 278–321 | 278 | 0.42685 | 0.59224 | 0.051222 |
| 147 | step | upper.eye.L.span_x | 278, 322 | 278 | 0.00048976 | 0.13304 | 0.051222 |
| 148 | change | upper.eye.L.span_y | 238–244, 247–249, 275–326 | 247 | 0.15444 | 0.56171 | 0.02 |
| 149 | step | upper.eye.L.span_y | 238–239, 247, 275, 278, 322–323, 326–327 | 247 | 0.062275 | 0.46849 | 0.072275 |
| 150 | reversal | upper.eye.L.span_y | 245, 248, 250 | 248 | 0.14033 | -0.004976 | 0.035371 |
| 151 | change | upper.eye.L.span_z | 278–321 | 278 | 0.23336 | 0.28933 | 0.028003 |
| 152 | step | upper.eye.L.span_z | 278, 322 | 278 | 0.00026516 | 0.04147 | 0.028003 |
| 153 | change | upper.eye.R.center_x | 277–287, 330–331 | 279 | -0.55125 | -0.60369 | 0.04 |
| 154 | change | upper.eye.R.center_y | 247 | 247 | 0.77449 | 0.81931 | 0.04 |
| 155 | step | upper.eye.R.center_y | 247, 278, 323 | 278 | 1.6887e-05 | 0.060677 | 0.04 |
| 156 | change | upper.eye.R.max_edge | 278–321 | 278 | 0.045995 | 0.079655 | 0.015 |
| 157 | step | upper.eye.R.max_edge | 278, 322 | 278 | 3.0076e-06 | 0.031767 | 0.015 |
| 158 | change | upper.eye.R.span_x | 278–321 | 278 | 0.43241 | 0.59203 | 0.051889 |
| 159 | step | upper.eye.R.span_x | 278, 322 | 278 | 0.00026013 | 0.134 | 0.051889 |
| 160 | change | upper.eye.R.span_y | 238–244, 247–249, 275–326 | 247 | 0.15785 | 0.56652 | 0.02 |
| 161 | step | upper.eye.R.span_y | 238–239, 247, 275, 278, 322–323, 326–327 | 247 | 0.063971 | 0.47286 | 0.073971 |
| 162 | reversal | upper.eye.R.span_y | 250 | 250 | 0.065861 | -0.0067315 | 0.061501 |
| 163 | change | upper.eye.R.span_z | 278–321 | 321 | 0.23794 | 0.2896 | 0.028553 |
| 164 | step | upper.eye.R.span_z | 278, 322 | 278 | -3.1429e-05 | 0.04185 | 0.028539 |
| 165 | change | upper.satchel.intersects.tunic | 238–246, 262–304 | 238 | 0 | 1 | 0.5 |
| 166 | step | upper.satchel.intersects.tunic | 238, 247, 262, 305 | 238 | 0 | 1 | 0.5 |
| 167 | change | upper.scarf.high.center_z | 245–247, 250–256, 259–262, 265–271, 274–277, 280–287, 289–292, 295–301, 304–307, 311–314 | 283 | 0.085719 | 0.25593 | 0.04 |
| 168 | step | upper.scarf.high.center_z | 249–250, 264–266, 271–273, 279–281, 286–289, 294–296, 302 | 287 | 0.00062563 | -0.051752 | 0.04 |
| 169 | change | upper.scarf.high.intersects.hood | 281–287 | 281 | 0 | 1 | 0.5 |
| 170 | new risk | upper.scarf.high.intersects.hood | 281–287 | 281 | 0 | 1 | 0.5 |
| 171 | step | upper.scarf.high.intersects.hood | 281, 288 | 281 | 0 | 1 | 0.5 |
| 172 | change | upper.scarf.high.span_x | 253–254, 267–270, 282–286, 297–300 | 284 | 0.18542 | 0.24226 | 0.022251 |
| 173 | step | upper.scarf.high.span_x | 267, 282, 287 | 282 | -5.6571e-05 | 0.024076 | 0.022269 |
| 174 | change | upper.scarf.high.span_z | 245–249, 251–257, 260–264, 266–272, 274–279, 281–288, 290–294, 296–302, 305–308, 312–316 | 276 | 0.57645 | 0.80639 | 0.069174 |
| 175 | step | upper.scarf.high.span_z | 245, 249–251, 258–260, 264–266, 273–275, 279–280, 289–290, 294–296, 303–304 | 289 | -0.0026678 | 0.14617 | 0.071147 |
| 176 | change | upper.scarf.low.center_z | 247–250, 253–258, 262–265, 268–273, 277–279, 283–289, 292–295, 298–303 | 286 | 0.07496 | 0.19661 | 0.04 |
| 177 | step | upper.scarf.low.span_x | 248, 263, 278, 293 | 293 | 0.00036281 | 0.024691 | 0.02 |
| 178 | change | upper.scarf.low.span_x | 264–265, 279–280, 285, 294–295 | 294 | 0.16085 | 0.19049 | 0.02 |
| 179 | change | upper.scarf.low.span_z | 248–250, 263–266, 269–272, 278–280, 283–287, 293–295, 299–301 | 264 | 0.43748 | 0.55476 | 0.052498 |
| 180 | step | upper.scarf.low.span_z | 248, 263, 278, 293 | 263 | -3.0159e-06 | 0.063929 | 0.052494 |
| 181 | change | upper.sheath.intersects.tunic | 248–251, 255–261 | 248 | 0 | 1 | 0.5 |
| 182 | step | upper.sheath.intersects.tunic | 248, 252, 255, 262 | 248 | 0 | 1 | 0.5 |
| 183 | change | upper.strap.front.center_x | 263–277, 288–290 | 275 | 0.15851 | 0.074813 | 0.04 |
| 184 | step | upper.strap.front.center_x | 263 | 263 | 0.00015883 | -0.053042 | 0.04 |
| 185 | change | upper.strap.front.center_y | 248–260 | 254 | 0.52191 | 0.47823 | 0.04 |
| 186 | change | upper.strap.front.center_z | 263–277, 288–289 | 275 | 0.51986 | 0.56853 | 0.04 |
| 187 | change | upper.strap.front.intersects.buckle | 247–249, 279–286 | 247 | 1 | 0 | 0.5 |
| 188 | step | upper.strap.front.intersects.buckle | 247, 250, 279, 287 | 247 | 0 | -1 | 0.5 |
| 189 | change | upper.strap.front.max_edge | 241–244, 246–261, 263–276, 279–286, 288–290 | 249 | 0.032868 | 0.069946 | 0.015 |
| 190 | step | upper.strap.front.max_edge | 246–247, 262 | 247 | -1.1557e-05 | 0.01808 | 0.015 |
| 191 | step | upper.strap.front.span_y | 238, 263 | 263 | 0.0033614 | -0.21969 | 0.15197 |
| 192 | change | upper.strap.front.span_y | 239–244, 263–277, 288–292 | 275 | 1.3044 | 1.0321 | 0.15653 |
| 193 | change | upper.strap.front.span_z | 239, 241, 263–278, 287–292 | 289 | 0.83778 | 0.98955 | 0.10053 |
| 194 | change | upper.strap.rear.max_edge | 248–249 | 249 | 0.031755 | 0.049527 | 0.015 |
