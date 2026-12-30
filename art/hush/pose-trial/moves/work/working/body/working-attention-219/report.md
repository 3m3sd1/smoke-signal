# Whole-body comparison

Frames 220–274 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-219.blend

Candidate ..\..\reach-working-attention-219.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 254–274 | 262 | 0.30215 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 231–232 | 231 | 0.074413 | 0.014555 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 233 | 233 | -0.0014349 | 0.066917 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 229–233, 259–274 | 230 | 129.79 | 155.91 | 15 |
| 5 | change | arm.L.elbow_z | 227–230, 232, 234–235, 253–274 | 262 | 2.1507 | 2.4494 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 231–233 | 231 | 0.072089 | -0.057507 | 0.05 |
| 7 | step | arm.L.elbow_z | 236, 256 | 236 | -0.022874 | -0.056902 | 0.05 |
| 8 | reversal | arm.L.glove_length | 231 | 231 | 0.082019 | -0.023192 | 0.083382 |
| 9 | change | arm.L.shoulder_offset | 255–274 | 265 | 2.9886e-07 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 262–274 | 274 | 0.21822 | 0.25432 | 0.034915 |
| 11 | change | arm.L.sleeve_80_area | 232 | 232 | 0.17614 | 0.20971 | 0.028182 |
| 12 | step | arm.L.sleeve_80_area | 233 | 233 | -4.1725e-05 | -0.033486 | 0.028182 |
| 13 | change | arm.L.sleeve_80_fallback | 232 | 232 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 233 | 233 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 231 | 231 | 20.693 | -7.4249 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 232 | 232 | 31.905 | 3.3818 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 233 | 233 | 0.79531 | 31.822 | 18 |
| 18 | change | arm.L.wrist_z | 227–235, 252–274 | 262 | 1.9582 | 2.7647 | 0.05 |
| 19 | step | arm.L.wrist_z | 232–233, 236, 252–258 | 256 | 0.014126 | 0.12642 | 0.05 |
| 20 | reversal | arm.L.wrist_z | 259–260 | 259 | -0.0080373 | 0.043524 | 0.05 |
| 21 | change | arm.R.cuff_glove_radial_offset | 223 | 223 | 0.06014 | 0.020977 | 0.035 |
| 22 | change | arm.R.elbow_angle_deg | 224–228 | 225 | 158.23 | 131.01 | 15 |
| 23 | change | arm.R.elbow_z | 226–228, 256–258 | 257 | 1.7744 | 1.8701 | 0.05 |
| 24 | reversal | arm.R.elbow_z | 250, 255 | 255 | -0.016646 | 0.053114 | 0.05 |
| 25 | step | arm.R.elbow_z | 256 | 256 | 0.051683 | 0.096902 | 0.076683 |
| 26 | change | arm.R.sleeve_80_area | 257 | 257 | 0.1762 | 0.20472 | 0.028192 |
| 27 | step | arm.R.sleeve_80_area | 257 | 257 | 0.00010628 | 0.028556 | 0.028192 |
| 28 | change | arm.R.sleeve_80_fallback | 253, 257 | 253 | 0 | 1 | 0.5 |
| 29 | step | arm.R.sleeve_80_fallback | 253, 257 | 253 | 0 | 1 | 0.5 |
| 30 | change | arm.R.wrist_angle_deg | 223–225 | 223 | 31.622 | 7.3641 | 18 |
| 31 | change | arm.R.wrist_z | 223–229, 231, 237–238, 249, 254, 260–261 | 225 | 2.1424 | 2.4065 | 0.05 |
| 32 | reversal | arm.R.wrist_z | 223–224, 229–231, 249–250 | 223 | -0.077441 | 0.076227 | 0.05 |
| 33 | change | boot.L.sole.ground_z | 255–258 | 257 | 0.054187 | 0.026121 | 0.015 |
| 34 | step | boot.L.sole.ground_z | 255–256 | 256 | -0.016942 | -0.026379 | 0.024442 |
| 35 | change | boot.L.sole.top_z | 255–258 | 257 | 0.13263 | 0.10456 | 0.015 |
| 36 | step | boot.L.sole.top_z | 255–256 | 256 | -0.016942 | -0.026379 | 0.024442 |
| 37 | change | boot.L.sole.world_x | 255–257 | 256 | 0.73479 | 0.7611 | 0.015 |
| 38 | step | boot.L.sole.world_x | 255 | 255 | 0.0053143 | 0.019932 | 0.015 |
| 39 | unverified | hips.hem.depth | 233–256 | 233 | unknown | 1.3952 | unknown |
| 40 | change | hips.hem.drop.right_front | 228–233 | 230 | 0.38327 | 0.44788 | 0.04 |
| 41 | unverified | hips.hem.min_radius | 233–256 | 233 | unknown | 0.57568 | unknown |
| 42 | change | hips.hem.off_center | 229 | 229 | 0.10709 | 0.055462 | 0.05 |
| 43 | unverified | hips.hem.off_center | 233–256 | 233 | unknown | 0.13207 | unknown |
| 44 | unverified | hips.hem.width | 233–256 | 233 | unknown | 1.9832 | unknown |
| 45 | change | leg.L.calf.min_radius | 229–233 | 231 | 0.18713 | 0.24145 | 0.026198 |
| 46 | step | leg.L.calf.min_radius | 233 | 233 | -0.012029 | -0.027509 | 0.024033 |
| 47 | change | leg.R.calf.min_radius | 256–259 | 258 | 0.14803 | 0.21348 | 0.020725 |
| 48 | step | leg.R.calf.min_radius | 256–258 | 258 | 0.043143 | 0.06532 | 0.053505 |
| 49 | change | leg.R.calf.off_center | 258 | 258 | 0.18703 | 0.13358 | 0.05 |
| 50 | change | leg.R.cuff_overlap | 256–257 | 257 | 0.3265 | 0.25941 | 0.04 |
| 51 | step | leg.R.cuff_overlap | 256–257 | 256 | -0.014362 | -0.043702 | 0.04 |
| 52 | change | rig.Elbow.L.turn_deg | 231, 233, 252–253 | 252 | 0.3539 | 28.034 | 15 |
| 53 | new risk | rig.Elbow.L.turn_deg | 233 | 233 | 16.776 | 36.996 | 35 |
| 54 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 233–234, 243, 252–253, 255–257 | 233 | 503.27 | 1109.9 | 450 |
| 55 | reversal | rig.Elbow.L.turn_deg | 233 | 233 | -3.5474 | 25.503 | 15 |
| 56 | step | rig.Elbow.L.turn_deg | 234, 252 | 252 | -0.27217 | 19.489 | 15 |
| 57 | reversal | rig.Elbow.R.turn_deg | 222, 250 | 250 | 11.637 | -11.455 | 15 |
| 58 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 223, 231, 249, 255 | 249 | 270.44 | 604.16 | 450 |
| 59 | angular speed (deg/s) | rig.Hand.L.turn_deg | 234, 252–253, 255–259 | 252 | 13.466 | 901.62 | 450 |
| 60 | reversal | rig.Hand.L.turn_deg | 234 | 234 | -5.5206 | 12.877 | 15 |
| 61 | change | rig.Hand.L.turn_deg | 252–253, 255 | 252 | 0.44888 | 30.054 | 15 |
| 62 | step | rig.Hand.L.turn_deg | 252 | 252 | -0.14666 | 21.703 | 15 |
| 63 | change | rig.Hand.R.turn_deg | 223 | 223 | 25.934 | 5.7496 | 15 |
| 64 | angular speed (deg/s) | rig.Hand.R.turn_deg | 231, 246, 249, 256 | 249 | 303.24 | 570.43 | 450 |
| 65 | reversal | rig.Hand.R.turn_deg | 250 | 250 | 9.4157 | -8.989 | 15 |
| 66 | change | rig.Hem.R.socket | 228–233, 256 | 230 | 0.22087 | 0.1258 | 0.05 |
| 67 | change | rig.Pelvis.socket | 229–231, 255–259 | 257 | 0.30957 | 0.19781 | 0.05 |
| 68 | step | rig.Pelvis.socket | 255–256 | 255 | -0.017463 | -0.065278 | 0.05 |
| 69 | change | rig.Satchel.socket | 231–233, 255–258 | 256 | 0.48386 | 0.35737 | 0.05 |
| 70 | step | rig.Satchel.socket | 255–256 | 255 | -0.015391 | -0.073954 | 0.05 |
| 71 | reversal | rig.Satchel.socket | 259 | 259 | -0.052989 | 0.024628 | 0.05 |
| 72 | angular speed (deg/s) | rig.Shin.L.turn_deg | 243–244 | 243 | 548.54 | 548.54 | 450 |
| 73 | angular speed (deg/s) | rig.Shin.R.turn_deg | 242–243 | 242 | 528.05 | 528.05 | 450 |
| 74 | change | rig.Shoulder.L.socket | 255–274 | 265 | 2.9886e-07 | 0.14448 | 0.05 |
| 75 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 233, 241–243 | 233 | 490.83 | 784.99 | 450 |
| 76 | reversal | rig.Shoulder.L.turn_deg | 233 | 233 | -2.1992 | 16.684 | 15 |
| 77 | shared risk | upper.collar.intersects.tunic | 220–244 | 220 | 1 | 1 | 0.5 |
| 78 | change | upper.collar.intersects.tunic | 255–274 | 255 | 0 | 1 | 0.5 |
| 79 | new risk | upper.collar.intersects.tunic | 255–274 | 255 | 0 | 1 | 0.5 |
| 80 | step | upper.collar.intersects.tunic | 255 | 255 | 0 | 1 | 0.5 |
| 81 | change | upper.eye.L.center_x | 223–227, 240, 253, 257–258 | 240 | 0.50819 | 0.57202 | 0.04 |
| 82 | step | upper.eye.L.center_x | 241 | 241 | -0.014435 | -0.054256 | 0.04 |
| 83 | change | upper.eye.L.center_y | 222–228, 253–263 | 226 | 0.74755 | 0.82498 | 0.04 |
| 84 | change | upper.eye.L.span_y | 227–231, 256–264 | 229 | 0.4869 | 0.093377 | 0.058427 |
| 85 | step | upper.eye.L.span_y | 227–232 | 228 | -0.0087008 | -0.15669 | 0.059557 |
| 86 | change | upper.eye.R.center_x | 222–230, 240, 253, 255–274 | 258 | -0.48832 | -0.61332 | 0.04 |
| 87 | change | upper.eye.R.center_y | 222–228, 253–263 | 226 | 0.74697 | 0.82498 | 0.04 |
| 88 | change | upper.eye.R.span_y | 227–231 | 229 | 0.51224 | 0.093377 | 0.061468 |
| 89 | step | upper.eye.R.span_y | 227–232 | 228 | 0.00036361 | -0.15669 | 0.061523 |
| 90 | change | upper.grip.intersects.hood | 253–257 | 253 | 0 | 1 | 0.5 |
| 91 | new risk | upper.grip.intersects.hood | 253–257 | 253 | 0 | 1 | 0.5 |
| 92 | step | upper.grip.intersects.hood | 253, 258 | 253 | 0 | 1 | 0.5 |
| 93 | change | upper.guard.intersects.hood | 253–257 | 253 | 0 | 1 | 0.5 |
| 94 | new risk | upper.guard.intersects.hood | 253–257 | 253 | 0 | 1 | 0.5 |
| 95 | step | upper.guard.intersects.hood | 253, 258 | 253 | 0 | 1 | 0.5 |
| 96 | change | upper.satchel.intersects.tunic | 257 | 257 | 1 | 0 | 0.5 |
| 97 | step | upper.satchel.intersects.tunic | 257 | 257 | 0 | -1 | 0.5 |
| 98 | change | upper.scarf.high.intersects.hood | 262–274 | 262 | 0 | 1 | 0.5 |
| 99 | new risk | upper.scarf.high.intersects.hood | 262–274 | 262 | 0 | 1 | 0.5 |
| 100 | step | upper.scarf.high.intersects.hood | 262 | 262 | 0 | 1 | 0.5 |
| 101 | change | upper.strap.front.center_x | 227–229, 233, 244, 254–256 | 256 | 0.059861 | 0.15748 | 0.04 |
| 102 | step | upper.strap.front.center_x | 230, 239, 244, 254 | 239 | 0.071249 | 0.10814 | 0.091249 |
| 103 | reversal | upper.strap.front.center_x | 233 | 233 | -0.049323 | 0.00599 | 0.04 |
| 104 | change | upper.strap.front.center_y | 227–230, 244 | 228 | 0.61775 | 0.53226 | 0.04 |
| 105 | step | upper.strap.front.center_y | 230, 239 | 239 | 0.056776 | 0.095324 | 0.076776 |
| 106 | reversal | upper.strap.front.center_y | 233 | 233 | -0.03837 | 0.0089953 | 0.04 |
| 107 | change | upper.strap.front.intersects.strap.rear | 226–227, 231–234, 236, 239–241 | 226 | 0 | 1 | 0.5 |
| 108 | step | upper.strap.front.intersects.strap.rear | 228, 235, 239, 242 | 228 | 0 | -1 | 0.5 |
| 109 | change | upper.strap.front.max_edge | 226–227, 232, 234, 253, 256 | 227 | 0.11979 | 0.032945 | 0.029948 |
| 110 | step | upper.strap.front.max_edge | 228, 235, 253, 256 | 235 | -0.0064744 | -0.07649 | 0.018264 |
| 111 | reversal | upper.strap.front.max_edge | 229, 233–234, 244 | 234 | -0.039287 | 0.017274 | 0.028085 |
| 112 | change | upper.strap.front.span_y | 257 | 257 | 0.94733 | 1.0666 | 0.11368 |
| 113 | change | upper.strap.front.span_z | 257 | 257 | 0.66723 | 0.75396 | 0.080068 |
| 114 | step | upper.strap.front.span_z | 257 | 257 | 0.03796 | 0.087025 | 0.080068 |
| 115 | change | upper.strap.rear.center_x | 254, 256–257 | 256 | -0.43501 | -0.29284 | 0.04 |
| 116 | reversal | upper.strap.rear.center_x | 255 | 255 | -0.038297 | 0.012312 | 0.04 |
| 117 | step | upper.strap.rear.center_x | 256 | 256 | 0.0067416 | 0.13845 | 0.04 |
| 118 | change | upper.strap.rear.center_z | 256–257 | 256 | -0.011453 | -0.12634 | 0.04 |
| 119 | reversal | upper.strap.rear.center_z | 256 | 256 | 0.016107 | -0.10379 | 0.04 |
| 120 | change | upper.tip.intersects.hood | 253–256 | 253 | 0 | 1 | 0.5 |
| 121 | new risk | upper.tip.intersects.hood | 253–256 | 253 | 0 | 1 | 0.5 |
| 122 | step | upper.tip.intersects.hood | 253, 257 | 253 | 0 | 1 | 0.5 |
