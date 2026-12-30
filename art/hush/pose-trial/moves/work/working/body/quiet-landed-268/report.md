# Whole-body comparison

Frames 269–368 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-268-quiet.blend

Candidate ..\..\route\quiet-landed-268.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 283–319 | 298 | 0.30228 | 0.49765 | 0.05 |
| 2 | step | arm.L.armhole_elbow_span | 284 | 284 | 6.3055e-06 | 0.092835 | 0.05 |
| 3 | change | arm.L.elbow_angle_deg | 300–320 | 310 | 157.94 | 90.253 | 15 |
| 4 | angular speed (deg/s) | arm.L.elbow_angle_deg | 300 | 300 | 0.91478 | 1347.8 | 450 |
| 5 | step | arm.L.elbow_angle_deg | 300 | 300 | 0.030493 | -44.926 | 15 |
| 6 | change | arm.L.elbow_z | 275–329, 336–340, 343–352 | 286 | 2.1309 | 2.8095 | 0.05 |
| 7 | step | arm.L.elbow_z | 275–276, 282–285, 299–300, 314–318, 322–325, 328–330, 336 | 300 | -0.0026321 | -0.89724 | 0.05 |
| 8 | change | arm.L.glove_length | 276–312 | 276 | 0.79469 | 0.71339 | 0.079469 |
| 9 | change | arm.L.knuckle_crown_radius | 276–324 | 278 | 0.14676 | 0.18099 | 0.022014 |
| 10 | change | arm.L.shoulder_offset | 283–319 | 295 | 5.9605e-08 | 0.149 | 0.055 |
| 11 | change | arm.L.sleeve_50_area | 284–299 | 285 | 0.21829 | 0.26095 | 0.034926 |
| 12 | change | arm.L.sleeve_80_fallback | 308–313 | 308 | 0 | 1 | 0.5 |
| 13 | step | arm.L.sleeve_80_fallback | 308, 314 | 308 | 0 | 1 | 0.5 |
| 14 | change | arm.L.wrist_angle_deg | 276–323 | 277 | 24.448 | 0.25661 | 18 |
| 15 | change | arm.L.wrist_z | 275–313, 315–330, 336–339, 343–355 | 286 | 1.9285 | 3.1474 | 0.05 |
| 16 | step | arm.L.wrist_z | 275–276, 282–285, 299–300, 309, 311–312, 314–318, 321–325, 328–330 | 300 | -0.0035361 | -1.1657 | 0.05 |
| 17 | change | arm.R.elbow_z | 275–315, 317–322, 324–329, 331–334, 336–341 | 313 | 2.1027 | 1.8382 | 0.05 |
| 18 | step | arm.R.elbow_z | 275–276, 300, 316–318, 322–325, 328–330, 336–337 | 316 | 0.00071836 | 0.21606 | 0.05 |
| 19 | change | arm.R.wrist_z | 275–315, 317–322, 324–329, 331–334, 336–341 | 285 | 1.8047 | 1.5158 | 0.05 |
| 20 | step | arm.R.wrist_z | 275–276, 315–318, 322–325, 328–330, 336–337 | 316 | 0.001166 | 0.21917 | 0.05 |
| 21 | change | boot.L.sole.ground_z | 316–323, 330–335 | 320 | 4.695e-07 | 0.37531 | 0.015 |
| 22 | step | boot.L.sole.ground_z | 316–319, 321–324, 330–332, 334–336 | 316 | -7.7486e-07 | 0.15014 | 0.015 |
| 23 | change | boot.L.sole.top_z | 316–323, 330–335 | 320 | 0.078443 | 0.45375 | 0.015 |
| 24 | step | boot.L.sole.top_z | 316–319, 321–324, 330–332, 334–336 | 316 | -7.1875e-07 | 0.15014 | 0.015 |
| 25 | change | boot.R.sole.ground_z | 316–323, 330–335 | 320 | -2.1489e-07 | 0.37531 | 0.015 |
| 26 | step | boot.R.sole.ground_z | 316–319, 321–324, 330–332, 334–336 | 316 | -1.7881e-07 | 0.15013 | 0.015 |
| 27 | change | boot.R.sole.top_z | 316–323, 330–335 | 320 | 0.078443 | 0.45375 | 0.015 |
| 28 | step | boot.R.sole.top_z | 316–319, 321–324, 330–332, 334–336 | 316 | -1.8817e-07 | 0.15013 | 0.015 |
| 29 | change | hips.hem.drop.back | 276–282, 300–315, 324–328 | 313 | 0.51609 | 0.42627 | 0.04 |
| 30 | step | hips.hem.drop.back | 300 | 300 | 0.00012884 | -0.056891 | 0.04 |
| 31 | change | hips.hem.drop.front | 275–283, 299–329, 336–340 | 307 | 0.52215 | 0.38571 | 0.04 |
| 32 | step | hips.hem.drop.front | 275, 283, 299–300, 324 | 300 | 0.00050481 | -0.087535 | 0.04 |
| 33 | change | hips.hem.drop.left | 275–282, 300–315, 325–328 | 300 | 0.44282 | 0.36624 | 0.04 |
| 34 | step | hips.hem.drop.left | 275, 300 | 300 | -6.9817e-06 | -0.058713 | 0.04 |
| 35 | change | hips.hem.drop.left_back | 275–282, 300–315, 325–328 | 300 | 0.50549 | 0.42392 | 0.04 |
| 36 | step | hips.hem.drop.left_back | 275, 300 | 300 | -0.00029134 | -0.059242 | 0.04 |
| 37 | change | hips.hem.drop.left_front | 275–283, 299–318, 324–329, 336–340 | 300 | 0.49224 | 0.31264 | 0.04 |
| 38 | step | hips.hem.drop.left_front | 275–276, 283–284, 299–300, 315–316, 324–325, 329 | 300 | -0.00084019 | -0.12753 | 0.04 |
| 39 | change | hips.hem.drop.right | 275–282, 300–315, 324–328, 337–339 | 313 | 0.44064 | 0.33894 | 0.04 |
| 40 | step | hips.hem.drop.right | 275, 300 | 300 | 0.00017572 | -0.066612 | 0.04 |
| 41 | change | hips.hem.drop.right_back | 275–282, 300–315, 324–328, 337–339 | 313 | 0.50926 | 0.40237 | 0.04 |
| 42 | step | hips.hem.drop.right_back | 275, 300 | 300 | 0.00016874 | -0.064912 | 0.04 |
| 43 | change | hips.hem.drop.right_front | 275–283, 299–341 | 313 | 0.51288 | 0.27593 | 0.04 |
| 44 | step | hips.hem.drop.right_front | 275–276, 283–284, 299–300, 315–316, 324–325, 329–330 | 300 | 0.00061297 | -0.13918 | 0.04 |
| 45 | change | hips.hem.min_radius | 276–281, 300–314 | 305 | 0.66017 | 0.55604 | 0.092424 |
| 46 | change | hips.hem.off_center | 275–283, 299–341 | 312 | 0.029379 | 0.22512 | 0.05 |
| 47 | step | hips.hem.off_center | 275, 283–284, 299–300, 324, 329 | 275 | 0.00044709 | 0.12941 | 0.05 |
| 48 | change | hips.lining.depth | 300–307, 312–313 | 307 | 1.2115 | 1.0846 | 0.12115 |
| 49 | change | hips.lining.min_radius | 275–282, 300–315, 324–328 | 304 | 0.60188 | 0.47554 | 0.084263 |
| 50 | step | hips.lining.min_radius | 275 | 275 | 4.8373e-08 | -0.090129 | 0.0854 |
| 51 | change | hips.lining.off_center | 276–281, 300–314, 325–327 | 313 | 0.015156 | 0.082074 | 0.05 |
| 52 | change | hips.tunic.min_radius | 300–307, 312–313 | 312 | 0.62959 | 0.53869 | 0.088142 |
| 53 | change | hips.tunic.off_center | 275–283, 299–329, 336–340 | 313 | 0.021263 | 0.19928 | 0.05 |
| 54 | step | hips.tunic.off_center | 275, 283, 299–300, 324, 329 | 275 | 0.00026718 | 0.1063 | 0.05 |
| 55 | change | leg.L.calf.min_radius | 275–282, 300–329, 336–340 | 313 | 0.26095 | 0.098478 | 0.036532 |
| 56 | step | leg.L.calf.min_radius | 275, 283, 300, 316, 324–325, 329–330 | 300 | -0.00038483 | -0.11728 | 0.037397 |
| 57 | change | leg.L.calf.off_center | 275–282, 300–316, 318–329, 337–340 | 313 | 0.08815 | 0.23972 | 0.05 |
| 58 | step | leg.L.calf.off_center | 275, 283, 300, 324, 329 | 300 | 0.0002191 | 0.114 | 0.05 |
| 59 | change | leg.L.cuff_overlap | 304–307, 312–314, 325–326 | 313 | 0.26122 | 0.32655 | 0.04 |
| 60 | step | leg.L.cuff_overlap | 315, 325 | 325 | -3.0185e-07 | 0.041687 | 0.04 |
| 61 | change | leg.L.knee.depth | 275–282 | 276 | 0.80086 | 0.91532 | 0.080086 |
| 62 | step | leg.L.knee.depth | 275 | 275 | 0.00028572 | 0.11357 | 0.080053 |
| 63 | change | leg.L.knee.off_center | 275–282 | 276 | 0.10108 | 0.15563 | 0.05 |
| 64 | step | leg.L.knee.off_center | 275 | 275 | 0.00013624 | 0.054412 | 0.05 |
| 65 | step | leg.L.thigh.depth | 276, 282, 300, 316, 329 | 329 | 2.6282e-07 | -0.10759 | 0.074151 |
| 66 | change | leg.L.thigh.depth | 300–314, 325–327 | 325 | 0.74153 | 0.83675 | 0.074153 |
| 67 | change | leg.R.calf.min_radius | 275–282, 300–315, 324–328 | 300 | 0.27631 | 0.13792 | 0.038684 |
| 68 | step | leg.R.calf.min_radius | 275, 283, 300, 315 | 300 | 0.00020601 | -0.11097 | 0.038684 |
| 69 | change | leg.R.calf.off_center | 275–282, 300–315, 325–328 | 276 | 0.083447 | 0.22023 | 0.05 |
| 70 | step | leg.R.calf.off_center | 275, 283, 300 | 300 | -0.00012253 | 0.11811 | 0.05 |
| 71 | change | leg.R.knee.depth | 275–282, 300–315, 324–328 | 309 | 0.80095 | 0.91933 | 0.080095 |
| 72 | step | leg.R.knee.depth | 275 | 275 | -0.00053498 | 0.098714 | 0.081882 |
| 73 | change | leg.R.knee.off_center | 282, 308–311, 314–315, 325–328 | 309 | 0.10114 | 0.15735 | 0.05 |
| 74 | step | leg.R.thigh.depth | 276, 300 | 276 | 4.4574e-05 | 0.080518 | 0.074349 |
| 75 | change | rig.Elbow.L.turn_deg | 283–285, 299–300, 324–325 | 300 | 0.17243 | 77.748 | 15 |
| 76 | new risk | rig.Elbow.L.turn_deg | 283–284, 300 | 300 | 0.17243 | 77.748 | 35 |
| 77 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 283–285, 299–300, 324–325 | 300 | 5.1729 | 2332.5 | 450 |
| 78 | step | rig.Elbow.L.turn_deg | 283, 285–286, 299–301, 324, 326 | 301 | -0.0092321 | -77.475 | 15 |
| 79 | change | rig.Elbow.R.turn_deg | 300 | 300 | 0.16031 | 16.751 | 15 |
| 80 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 300 | 300 | 4.8092 | 502.54 | 450 |
| 81 | step | rig.Elbow.R.turn_deg | 301 | 301 | 0.00073698 | -16.588 | 15 |
| 82 | change | rig.Hand.L.turn_deg | 283–285, 299–300, 324–325 | 300 | 0.17124 | 77.748 | 15 |
| 83 | new risk | rig.Hand.L.turn_deg | 283–284, 300, 324–325 | 300 | 0.17124 | 77.748 | 35 |
| 84 | angular speed (deg/s) | rig.Hand.L.turn_deg | 283–285, 299–300, 324–325 | 300 | 5.1372 | 2332.5 | 450 |
| 85 | step | rig.Hand.L.turn_deg | 283, 285–286, 299–301, 324, 326 | 301 | -0.020472 | -77.475 | 15 |
| 86 | change | rig.Hand.R.turn_deg | 300 | 300 | 0.16744 | 16.714 | 15 |
| 87 | angular speed (deg/s) | rig.Hand.R.turn_deg | 300 | 300 | 5.0233 | 501.41 | 450 |
| 88 | step | rig.Hand.R.turn_deg | 301 | 301 | -0.027117 | -16.529 | 15 |
| 89 | change | rig.Head.turn_deg | 283–284, 300, 325 | 300 | 0.21091 | 29.348 | 15 |
| 90 | angular speed (deg/s) | rig.Head.turn_deg | 283–284, 300, 325 | 300 | 6.3273 | 880.45 | 450 |
| 91 | step | rig.Head.turn_deg | 300–301 | 301 | -0.027042 | -29.025 | 15 |
| 92 | change | rig.Hem.L.socket | 275–283, 299–329, 336–340 | 300 | 0.045666 | 0.30176 | 0.05 |
| 93 | step | rig.Hem.L.socket | 275–276, 283–284, 299–300, 316, 324, 329, 342 | 275 | -0.0011271 | 0.18143 | 0.05 |
| 94 | change | rig.Hem.R.socket | 275–283, 299–341 | 313 | 0.046453 | 0.34946 | 0.05 |
| 95 | step | rig.Hem.R.socket | 275–276, 283–284, 299–300, 315–316, 324–325, 329–330, 342 | 300 | 0.00038664 | 0.18354 | 0.05 |
| 96 | change | rig.Neck.turn_deg | 300 | 300 | 0.18136 | 16.8 | 15 |
| 97 | angular speed (deg/s) | rig.Neck.turn_deg | 300 | 300 | 5.4408 | 504.01 | 450 |
| 98 | step | rig.Neck.turn_deg | 301 | 301 | -0.0053828 | -16.526 | 15 |
| 99 | change | rig.Pelvis.socket | 275–283, 299–329, 336–340 | 313 | 0.029564 | 0.34704 | 0.05 |
| 100 | step | rig.Pelvis.socket | 275–276, 282–284, 299–300, 315–316, 324–325, 328–330 | 300 | 0.00034416 | 0.23274 | 0.05 |
| 101 | change | rig.Scarf.high.turn_deg | 300 | 300 | 0.17808 | 16.818 | 15 |
| 102 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 300 | 300 | 5.3425 | 504.55 | 450 |
| 103 | step | rig.Scarf.high.turn_deg | 301 | 301 | -0.0098684 | -16.545 | 15 |
| 104 | change | rig.Scarf.low.turn_deg | 300 | 300 | 0.17808 | 16.818 | 15 |
| 105 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 300 | 300 | 5.3424 | 504.55 | 450 |
| 106 | step | rig.Scarf.low.turn_deg | 301 | 301 | -0.0098617 | -16.545 | 15 |
| 107 | change | rig.Shin.L.turn_deg | 275, 283, 300 | 275 | 0.40721 | 31.668 | 15 |
| 108 | angular speed (deg/s) | rig.Shin.L.turn_deg | 275, 283, 300 | 275 | 12.216 | 950.04 | 450 |
| 109 | step | rig.Shin.L.turn_deg | 275–276, 301 | 275 | -0.024521 | 31.155 | 15 |
| 110 | change | rig.Shin.R.turn_deg | 275, 283, 299–300 | 275 | 0.30853 | 27.397 | 15 |
| 111 | angular speed (deg/s) | rig.Shin.R.turn_deg | 275, 283, 299–300 | 275 | 9.2559 | 821.92 | 450 |
| 112 | step | rig.Shin.R.turn_deg | 275–276, 299, 301 | 275 | 0.012553 | 27.097 | 15 |
| 113 | change | rig.Shoulder.L.socket | 283–319 | 295 | 5.9605e-08 | 0.149 | 0.05 |
| 114 | step | rig.Shoulder.L.socket | 284 | 284 | -4.2096e-07 | 0.052684 | 0.05 |
| 115 | change | rig.Shoulder.L.turn_deg | 283–284, 299–300, 324 | 300 | 0.15239 | 74.986 | 15 |
| 116 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 283–284, 299–300, 324 | 300 | 4.5716 | 2249.6 | 450 |
| 117 | step | rig.Shoulder.L.turn_deg | 283, 285, 299–301, 324 | 301 | -0.010432 | -74.713 | 15 |
| 118 | new risk | rig.Shoulder.L.turn_deg | 284, 300 | 300 | 0.15239 | 74.986 | 35 |
| 119 | change | rig.Shoulder.R.turn_deg | 300 | 300 | 0.15907 | 16.751 | 15 |
| 120 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 300 | 300 | 4.7722 | 502.54 | 450 |
| 121 | step | rig.Shoulder.R.turn_deg | 301 | 301 | -0.0020678 | -16.579 | 15 |
| 122 | change | rig.Thigh.L.turn_deg | 275, 300 | 275 | 0.23654 | 24.513 | 15 |
| 123 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 275, 300 | 275 | 7.0963 | 735.4 | 450 |
| 124 | step | rig.Thigh.L.turn_deg | 275–276, 301 | 275 | 0.00047158 | 24.208 | 15 |
| 125 | change | rig.Thigh.R.turn_deg | 275, 300 | 300 | 0.19433 | 21.193 | 15 |
| 126 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 275, 300 | 300 | 5.8299 | 635.78 | 450 |
| 127 | step | rig.Thigh.R.turn_deg | 275, 301 | 301 | 0.01519 | -20.787 | 15 |
| 128 | change | rig.Torso.turn_deg | 300 | 300 | 0.17808 | 16.818 | 15 |
| 129 | angular speed (deg/s) | rig.Torso.turn_deg | 300 | 300 | 5.3425 | 504.55 | 450 |
| 130 | step | rig.Torso.turn_deg | 301 | 301 | -0.0098703 | -16.545 | 15 |
| 131 | change | torso.waist.depth | 311–312 | 312 | 1.1599 | 1.3239 | 0.11599 |
| 132 | change | torso.waist.off_center | 284–287, 300–313, 325–327 | 312 | 0.0049633 | 0.13507 | 0.05 |
| 133 | step | torso.waist.off_center | 300, 314, 325 | 300 | 8.913e-05 | 0.085181 | 0.05 |
| 134 | change | upper.collar.intersects.tunic | 283–299 | 283 | 0 | 1 | 0.5 |
| 135 | new risk | upper.collar.intersects.tunic | 283–299 | 283 | 0 | 1 | 0.5 |
| 136 | step | upper.collar.intersects.tunic | 283, 300 | 283 | 0 | 1 | 0.5 |
| 137 | change | upper.cuff.L.intersects.strap.front | 300–316 | 300 | 0 | 1 | 0.5 |
| 138 | new risk | upper.cuff.L.intersects.strap.front | 300–316 | 300 | 0 | 1 | 0.5 |
| 139 | step | upper.cuff.L.intersects.strap.front | 300, 317 | 300 | 0 | 1 | 0.5 |
| 140 | change | upper.eye.L.center_x | 289–293, 367 | 293 | 0.62468 | 0.67015 | 0.04 |
| 141 | step | upper.eye.L.center_y | 284, 315, 360 | 315 | 6.116e-07 | 0.060625 | 0.04 |
| 142 | change | upper.eye.L.center_y | 335–339 | 336 | 0.77061 | 0.82856 | 0.04 |
| 143 | change | upper.eye.L.max_edge | 315–358 | 315 | 0.045672 | 0.079579 | 0.015 |
| 144 | step | upper.eye.L.max_edge | 315, 359 | 315 | -9.7781e-06 | 0.031647 | 0.015 |
| 145 | change | upper.eye.L.span_x | 315–358 | 317 | 0.43398 | 0.59244 | 0.052077 |
| 146 | step | upper.eye.L.span_x | 315, 359 | 315 | -0.00010975 | 0.13304 | 0.052104 |
| 147 | change | upper.eye.L.span_y | 275–284, 312–334, 336–338, 340–363 | 360 | 0.50676 | 0.093292 | 0.060812 |
| 148 | step | upper.eye.L.span_y | 275–276, 284, 312, 315, 359–360, 363–364 | 284 | 0.00077989 | 0.46762 | 0.059838 |
| 149 | change | upper.eye.L.span_z | 315–358 | 331 | 0.23602 | 0.28962 | 0.028322 |
| 150 | step | upper.eye.L.span_z | 315, 359 | 315 | -3.6826e-05 | 0.04147 | 0.028357 |
| 151 | change | upper.eye.R.center_x | 289–293, 300–301, 367 | 293 | -0.57022 | -0.51313 | 0.04 |
| 152 | step | upper.eye.R.center_y | 284, 315, 360 | 315 | -3.7115e-06 | 0.060677 | 0.04 |
| 153 | change | upper.eye.R.center_y | 335–339 | 336 | 0.77049 | 0.8285 | 0.04 |
| 154 | change | upper.eye.R.max_edge | 315–358 | 315 | 0.046049 | 0.079655 | 0.015 |
| 155 | step | upper.eye.R.max_edge | 315, 359 | 315 | -1.3945e-06 | 0.031767 | 0.015 |
| 156 | change | upper.eye.R.span_x | 315–358 | 317 | 0.43598 | 0.5923 | 0.052318 |
| 157 | step | upper.eye.R.span_x | 315, 359 | 315 | -5.5863e-05 | 0.134 | 0.052331 |
| 158 | change | upper.eye.R.span_y | 275–283, 312–334, 336–338, 340–363 | 276 | 0.51322 | 0.094076 | 0.061587 |
| 159 | step | upper.eye.R.span_y | 275–276, 284, 312, 315, 359–360, 363–364 | 284 | -0.00014351 | 0.47319 | 0.061481 |
| 160 | change | upper.eye.R.span_z | 315–358 | 331 | 0.23788 | 0.28952 | 0.028546 |
| 161 | step | upper.eye.R.span_z | 315, 359 | 315 | -5.8271e-06 | 0.04185 | 0.028551 |
| 162 | change | upper.satchel.intersects.tunic | 275–283, 299–341 | 275 | 0 | 1 | 0.5 |
| 163 | step | upper.satchel.intersects.tunic | 275, 284, 299, 342 | 275 | 0 | 1 | 0.5 |
| 164 | change | upper.scarf.high.center_z | 282–284, 287–293, 296–300, 302–308, 311–314, 317–323, 326–329, 332–338, 341–344, 348–352 | 320 | 0.096901 | 0.25594 | 0.04 |
| 165 | step | upper.scarf.high.center_z | 286–287, 301–303, 308–310, 316–318, 323–326, 331–333, 339 | 324 | -5.2417e-05 | -0.051758 | 0.04 |
| 166 | change | upper.scarf.high.intersects.hood | 318–324 | 318 | 0 | 1 | 0.5 |
| 167 | new risk | upper.scarf.high.intersects.hood | 318–324 | 318 | 0 | 1 | 0.5 |
| 168 | step | upper.scarf.high.intersects.hood | 318, 325 | 318 | 0 | 1 | 0.5 |
| 169 | change | upper.scarf.high.span_x | 290–291, 304–307, 319–323, 334–337 | 321 | 0.18523 | 0.24226 | 0.022228 |
| 170 | step | upper.scarf.high.span_x | 304, 319, 324 | 319 | 0.00010748 | 0.024075 | 0.022199 |
| 171 | change | upper.scarf.high.span_z | 282–286, 288–294, 297–301, 303–309, 311–316, 318, 322–325, 327–331, 333–339, 342–345, 348–353 | 313 | 0.57651 | 0.80642 | 0.069182 |
| 172 | step | upper.scarf.high.span_z | 282, 286–288, 295–297, 301–303, 310–312, 316–317, 326–327, 331–333, 340–341 | 326 | -2.8077e-05 | 0.14617 | 0.068554 |
| 173 | change | upper.scarf.low.center_z | 284–286, 290–294, 299–302, 305–310, 314–316, 320–325, 329–332, 335–340 | 323 | 0.082456 | 0.19661 | 0.04 |
| 174 | step | upper.scarf.low.span_x | 285, 300, 315, 330 | 330 | 0.00014221 | 0.02469 | 0.02 |
| 175 | change | upper.scarf.low.span_x | 286, 301–302, 316–317, 331–332 | 331 | 0.16078 | 0.1905 | 0.02 |
| 176 | change | upper.scarf.low.span_z | 285–287, 300–303, 306–309, 315–317, 321–324, 330–332, 336–338 | 301 | 0.43927 | 0.55478 | 0.052712 |
| 177 | step | upper.scarf.low.span_z | 285, 300, 315, 330 | 300 | 1.454e-05 | 0.063922 | 0.052711 |
| 178 | change | upper.sheath.intersects.tunic | 284–288, 292–298 | 284 | 0 | 1 | 0.5 |
| 179 | step | upper.sheath.intersects.tunic | 284, 289, 292, 299 | 284 | 0 | 1 | 0.5 |
| 180 | change | upper.strap.front.center_x | 300–313 | 300 | 0.14528 | 0.083815 | 0.04 |
| 181 | step | upper.strap.front.center_x | 300 | 300 | -0.0003223 | -0.052988 | 0.04 |
| 182 | change | upper.strap.front.intersects.buckle | 316–323 | 316 | 1 | 0 | 0.5 |
| 183 | step | upper.strap.front.intersects.buckle | 316, 324 | 316 | 0 | -1 | 0.5 |
| 184 | change | upper.strap.front.max_edge | 279–281, 283–298, 300–313, 316–323, 325–327 | 286 | 0.033473 | 0.070023 | 0.015 |
| 185 | step | upper.strap.front.max_edge | 283–284, 299 | 284 | 3.666e-05 | 0.018063 | 0.015 |
| 186 | change | upper.strap.front.span_y | 275–282, 300–314, 325–329 | 312 | 1.3088 | 1.0321 | 0.15706 |
| 187 | step | upper.strap.front.span_y | 300 | 300 | -0.00047799 | -0.21976 | 0.15607 |
| 188 | change | upper.strap.front.span_z | 275–282, 300–315, 324–329, 337–339 | 313 | 0.83108 | 0.99172 | 0.099729 |
| 189 | step | upper.strap.front.span_z | 275 | 275 | -0.00060321 | 0.10441 | 0.10208 |
| 190 | change | upper.strap.rear.max_edge | 285 | 285 | 0.03268 | 0.050034 | 0.015 |
