# Whole-body comparison

Frames 220–274 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-attention-219.blend

Candidate ..\..\reach-working-quiet-219.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 232, 254–274 | 262 | 0.47799 | 0.30215 | 0.057359 |
| 2 | change | arm.L.cuff_glove_radial_offset | 231–232 | 231 | 0.014555 | 0.074413 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 231 | 231 | 0.0069577 | 0.050284 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 229–233, 259–274 | 230 | 155.91 | 129.79 | 15 |
| 5 | change | arm.L.elbow_z | 227–230, 232, 234–235, 253–274 | 262 | 2.4494 | 2.1507 | 0.05 |
| 6 | step | arm.L.elbow_z | 229, 234 | 234 | -0.024206 | -0.064905 | 0.05 |
| 7 | reversal | arm.L.elbow_z | 231–233 | 231 | -0.057507 | 0.072089 | 0.05 |
| 8 | reversal | arm.L.glove_length | 231 | 231 | -0.023192 | 0.082019 | 0.078549 |
| 9 | change | arm.L.shoulder_offset | 255–274 | 265 | 0.14448 | 2.9886e-07 | 0.055 |
| 10 | change | arm.L.sleeve_80_area | 232 | 232 | 0.20971 | 0.17614 | 0.033553 |
| 11 | step | arm.L.sleeve_80_area | 232 | 232 | 0.00076685 | -0.050734 | 0.033553 |
| 12 | step | arm.L.sleeve_80_aspect | 232 | 232 | 0.0086102 | -0.19742 | 0.19527 |
| 13 | change | arm.L.sleeve_80_fallback | 232 | 232 | 0 | 1 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 232 | 232 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 231 | 231 | -7.4249 | 20.693 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 232 | 232 | 3.3818 | 31.905 | 18 |
| 17 | change | arm.L.wrist_z | 227–235, 252–274 | 262 | 2.7647 | 1.9582 | 0.05 |
| 18 | step | arm.L.wrist_z | 228 | 228 | -0.010789 | -0.056406 | 0.05 |
| 19 | reversal | arm.L.wrist_z | 259–260 | 259 | 0.043524 | -0.0080373 | 0.05 |
| 20 | change | arm.R.cuff_glove_radial_offset | 223 | 223 | 0.020977 | 0.06014 | 0.035 |
| 21 | change | arm.R.elbow_angle_deg | 224–228 | 225 | 131.01 | 158.23 | 15 |
| 22 | change | arm.R.elbow_z | 226–228, 256–258 | 257 | 1.8701 | 1.7744 | 0.05 |
| 23 | reversal | arm.R.elbow_z | 250, 255 | 255 | 0.053114 | -0.016646 | 0.05 |
| 24 | step | arm.R.elbow_z | 259–260 | 259 | 0.052464 | 0.084536 | 0.077464 |
| 25 | change | arm.R.sleeve_80_fallback | 253, 257 | 253 | 1 | 0 | 0.5 |
| 26 | step | arm.R.sleeve_80_fallback | 254, 258 | 254 | 0 | 1 | 0.5 |
| 27 | change | arm.R.wrist_angle_deg | 223–225 | 223 | 7.3641 | 31.622 | 18 |
| 28 | step | arm.R.wrist_z | 222, 228 | 222 | -0.0084243 | -0.06199 | 0.05 |
| 29 | change | arm.R.wrist_z | 223–229, 231, 237–238, 249, 254, 260–261 | 225 | 2.4065 | 2.1424 | 0.05 |
| 30 | reversal | arm.R.wrist_z | 223–224, 229–231, 249–250 | 223 | 0.076227 | -0.077441 | 0.05 |
| 31 | change | boot.L.sole.ground_z | 255–258 | 257 | 0.026121 | 0.054187 | 0.015 |
| 32 | step | boot.L.sole.ground_z | 259 | 259 | -0.0049288 | -0.021285 | 0.015 |
| 33 | change | boot.L.sole.top_z | 255–258 | 257 | 0.10456 | 0.13263 | 0.015 |
| 34 | step | boot.L.sole.top_z | 259 | 259 | -0.0049287 | -0.021285 | 0.015 |
| 35 | change | boot.L.sole.world_x | 255–257 | 256 | 0.7611 | 0.73479 | 0.015 |
| 36 | step | boot.L.sole.world_x | 258 | 258 | 0.011305 | 0.020826 | 0.018805 |
| 37 | unverified | hips.hem.depth | 233–256 | 233 | 1.3952 | unknown | unknown |
| 38 | change | hips.hem.drop.right_front | 228–233 | 230 | 0.44788 | 0.38327 | 0.04 |
| 39 | unverified | hips.hem.min_radius | 233–256 | 233 | 0.57568 | unknown | unknown |
| 40 | change | hips.hem.off_center | 229 | 229 | 0.055462 | 0.10709 | 0.05 |
| 41 | unverified | hips.hem.off_center | 233–256 | 233 | 0.13207 | unknown | unknown |
| 42 | unverified | hips.hem.width | 233–256 | 233 | 1.9832 | unknown | unknown |
| 43 | change | leg.L.calf.min_radius | 230–233 | 231 | 0.24145 | 0.18713 | 0.033803 |
| 44 | change | leg.R.calf.min_radius | 256–259 | 258 | 0.21348 | 0.14803 | 0.029887 |
| 45 | step | leg.R.calf.min_radius | 259–260 | 259 | 0.037941 | 0.065463 | 0.055541 |
| 46 | change | leg.R.calf.off_center | 258 | 258 | 0.13358 | 0.18703 | 0.05 |
| 47 | change | leg.R.cuff_overlap | 256–257 | 257 | 0.25941 | 0.3265 | 0.04 |
| 48 | step | leg.R.cuff_overlap | 258 | 258 | -4.622e-08 | -0.067091 | 0.04 |
| 49 | change | rig.Elbow.L.turn_deg | 231, 233, 252–253 | 252 | 28.034 | 0.3539 | 15 |
| 50 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 231–233 | 231 | 268.09 | 953.02 | 450 |
| 51 | step | rig.Elbow.L.turn_deg | 231 | 231 | 3.8535 | 24.878 | 15 |
| 52 | reversal | rig.Elbow.L.turn_deg | 233 | 233 | 25.503 | -3.5474 | 15 |
| 53 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 222–223, 228–229, 250 | 223 | 470.22 | 806.78 | 450 |
| 54 | reversal | rig.Elbow.R.turn_deg | 222, 250 | 250 | -11.455 | 11.637 | 15 |
| 55 | angular speed (deg/s) | rig.Hand.L.turn_deg | 232 | 232 | 50.103 | 463.36 | 450 |
| 56 | reversal | rig.Hand.L.turn_deg | 234 | 234 | 12.877 | -5.5206 | 15 |
| 57 | change | rig.Hand.L.turn_deg | 252–253, 255 | 252 | 30.054 | 0.44888 | 15 |
| 58 | angular speed (deg/s) | rig.Hand.R.turn_deg | 222–223, 246, 250, 257 | 223 | 172.49 | 778.01 | 450 |
| 59 | change | rig.Hand.R.turn_deg | 223 | 223 | 5.7496 | 25.934 | 15 |
| 60 | step | rig.Hand.R.turn_deg | 224 | 224 | -5.0735 | -21.092 | 15 |
| 61 | reversal | rig.Hand.R.turn_deg | 250 | 250 | -8.989 | 9.4157 | 15 |
| 62 | change | rig.Hem.R.socket | 228–233, 256 | 230 | 0.1258 | 0.22087 | 0.05 |
| 63 | change | rig.Pelvis.socket | 229–231, 255–259 | 257 | 0.19781 | 0.30957 | 0.05 |
| 64 | step | rig.Pelvis.socket | 259–260 | 259 | -0.056045 | -0.095264 | 0.081045 |
| 65 | change | rig.Satchel.socket | 231–233, 255–258 | 256 | 0.35737 | 0.48386 | 0.05 |
| 66 | step | rig.Satchel.socket | 258 | 258 | -0.050746 | -0.12423 | 0.075746 |
| 67 | reversal | rig.Satchel.socket | 259 | 259 | 0.024628 | -0.052989 | 0.05 |
| 68 | angular speed (deg/s) | rig.Shin.L.turn_deg | 243–244 | 243 | 548.54 | 548.54 | 450 |
| 69 | angular speed (deg/s) | rig.Shin.R.turn_deg | 242–243 | 242 | 528.05 | 528.05 | 450 |
| 70 | change | rig.Shoulder.L.socket | 255–274 | 265 | 0.14448 | 2.9886e-07 | 0.05 |
| 71 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 231–233, 242–244 | 231 | 247.96 | 695.57 | 450 |
| 72 | reversal | rig.Shoulder.L.turn_deg | 233 | 233 | 16.684 | -2.1992 | 15 |
| 73 | shared risk | upper.collar.intersects.tunic | 220–244 | 220 | 1 | 1 | 0.5 |
| 74 | change | upper.collar.intersects.tunic | 255–274 | 255 | 1 | 0 | 0.5 |
| 75 | change | upper.eye.L.center_x | 223–227, 240, 253, 257–258 | 240 | 0.57202 | 0.50819 | 0.04 |
| 76 | step | upper.eye.L.center_x | 240 | 240 | -0.031089 | -0.063513 | 0.051089 |
| 77 | change | upper.eye.L.center_y | 222–228, 253–263 | 226 | 0.82498 | 0.74755 | 0.04 |
| 78 | change | upper.eye.L.span_y | 227–231, 256–263 | 229 | 0.093377 | 0.4869 | 0.02 |
| 79 | change | upper.eye.R.center_x | 222–230, 240, 253, 255–274 | 258 | -0.61332 | -0.48832 | 0.04 |
| 80 | step | upper.eye.R.center_x | 255–256 | 255 | -0.0018349 | 0.05855 | 0.04 |
| 81 | change | upper.eye.R.center_y | 222–228, 253–263 | 226 | 0.82498 | 0.74697 | 0.04 |
| 82 | change | upper.eye.R.span_y | 227–231 | 229 | 0.093377 | 0.51224 | 0.02 |
| 83 | change | upper.grip.intersects.hood | 253–257 | 253 | 1 | 0 | 0.5 |
| 84 | change | upper.guard.intersects.hood | 253–257 | 253 | 1 | 0 | 0.5 |
| 85 | change | upper.satchel.intersects.tunic | 257 | 257 | 0 | 1 | 0.5 |
| 86 | step | upper.satchel.intersects.tunic | 258 | 258 | 0 | -1 | 0.5 |
| 87 | change | upper.scarf.high.intersects.hood | 262–274 | 262 | 1 | 0 | 0.5 |
| 88 | change | upper.strap.front.center_x | 227–229, 233, 244, 254–256 | 256 | 0.15748 | 0.059861 | 0.04 |
| 89 | step | upper.strap.front.center_x | 227, 245–246, 257 | 257 | -0.0010555 | 0.092315 | 0.04 |
| 90 | reversal | upper.strap.front.center_x | 233 | 233 | 0.00599 | -0.049323 | 0.04 |
| 91 | change | upper.strap.front.center_y | 227–230, 244 | 228 | 0.53226 | 0.61775 | 0.04 |
| 92 | step | upper.strap.front.center_y | 227, 240, 245 | 245 | -0.039879 | -0.076827 | 0.059879 |
| 93 | reversal | upper.strap.front.center_y | 233 | 233 | 0.0089953 | -0.03837 | 0.04 |
| 94 | change | upper.strap.front.intersects.strap.rear | 226–227, 231–234, 236, 239–241 | 226 | 1 | 0 | 0.5 |
| 95 | step | upper.strap.front.intersects.strap.rear | 226, 231, 236–237 | 226 | 0 | -1 | 0.5 |
| 96 | change | upper.strap.front.max_edge | 226–227, 232, 234, 241, 243, 253–254, 256 | 227 | 0.032945 | 0.11979 | 0.015 |
| 97 | step | upper.strap.front.max_edge | 226–227, 242, 254–255 | 226 | -1.8703e-05 | 0.065784 | 0.015 |
| 98 | reversal | upper.strap.front.max_edge | 229, 233–234, 244 | 234 | 0.017274 | -0.039287 | 0.035629 |
| 99 | change | upper.strap.rear.center_x | 254, 256–257 | 256 | -0.29284 | -0.43501 | 0.04 |
| 100 | reversal | upper.strap.rear.center_x | 255 | 255 | 0.012312 | -0.038297 | 0.04 |
| 101 | step | upper.strap.rear.center_x | 257–258 | 257 | 0.044677 | 0.13902 | 0.064677 |
| 102 | change | upper.strap.rear.center_z | 256–257 | 256 | -0.12634 | -0.011453 | 0.04 |
| 103 | reversal | upper.strap.rear.center_z | 256 | 256 | -0.10379 | 0.016107 | 0.04 |
| 104 | step | upper.strap.rear.center_z | 257–258 | 257 | -0.036932 | -0.091413 | 0.056932 |
| 105 | change | upper.tip.intersects.hood | 253–256 | 253 | 1 | 0 | 0.5 |
