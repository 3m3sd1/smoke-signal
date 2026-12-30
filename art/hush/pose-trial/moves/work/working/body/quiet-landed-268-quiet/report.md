# Whole-body comparison

Frames 269–368 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-268.blend

Candidate ..\..\route\quiet-landed-268-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 283–319 | 298 | 0.49765 | 0.30228 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 300–320 | 310 | 90.253 | 157.94 | 15 |
| 3 | change | arm.L.elbow_z | 275–329, 336–340, 343–352 | 286 | 2.8095 | 2.1309 | 0.05 |
| 4 | change | arm.L.glove_length | 276–323 | 276 | 0.71339 | 0.79469 | 0.071339 |
| 5 | change | arm.L.knuckle_crown_radius | 276–323 | 278 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 283–319 | 295 | 0.149 | 5.9605e-08 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 284–298 | 285 | 0.26095 | 0.21829 | 0.041752 |
| 8 | change | arm.L.sleeve_80_fallback | 308–313 | 308 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 276–323 | 277 | 0.25661 | 24.448 | 18 |
| 10 | change | arm.L.wrist_z | 275–313, 315–330, 336–339, 343–355 | 286 | 3.1474 | 1.9285 | 0.05 |
| 11 | change | arm.R.elbow_z | 275–315, 317–322, 324–329, 331–334, 336–341 | 313 | 1.8382 | 2.1027 | 0.05 |
| 12 | change | arm.R.wrist_z | 275–315, 317–322, 324–329, 331–334, 336–341 | 285 | 1.5158 | 1.8047 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 316–323, 330–335 | 320 | 0.37531 | 4.695e-07 | 0.015 |
| 14 | change | boot.L.sole.top_z | 316–323, 330–335 | 320 | 0.45375 | 0.078443 | 0.015 |
| 15 | change | boot.R.sole.ground_z | 316–323, 330–335 | 320 | 0.37531 | -2.1489e-07 | 0.015 |
| 16 | change | boot.R.sole.top_z | 316–323, 330–335 | 320 | 0.45375 | 0.078443 | 0.015 |
| 17 | change | hips.hem.drop.back | 276–282, 300–315, 324–328 | 313 | 0.42627 | 0.51609 | 0.04 |
| 18 | change | hips.hem.drop.front | 275–283, 299–329, 336–340 | 307 | 0.38571 | 0.52215 | 0.04 |
| 19 | change | hips.hem.drop.left | 275–282, 300–315, 325–328 | 300 | 0.36624 | 0.44282 | 0.04 |
| 20 | change | hips.hem.drop.left_back | 275–282, 300–315, 325–328 | 300 | 0.42392 | 0.50549 | 0.04 |
| 21 | change | hips.hem.drop.left_front | 275–283, 299–318, 324–329, 336–340 | 300 | 0.31264 | 0.49224 | 0.04 |
| 22 | change | hips.hem.drop.right | 275–282, 300–315, 324–328, 337–339 | 313 | 0.33894 | 0.44064 | 0.04 |
| 23 | change | hips.hem.drop.right_back | 275–282, 300–315, 324–328, 337–339 | 313 | 0.40237 | 0.50926 | 0.04 |
| 24 | change | hips.hem.drop.right_front | 275–283, 299–341 | 313 | 0.27593 | 0.51288 | 0.04 |
| 25 | change | hips.hem.min_radius | 276–282, 300–314, 325–327 | 305 | 0.55604 | 0.66017 | 0.077846 |
| 26 | change | hips.hem.off_center | 275–283, 299–341 | 312 | 0.22512 | 0.029379 | 0.05 |
| 27 | change | hips.lining.depth | 276–281, 300–314, 325–327 | 307 | 1.0846 | 1.2115 | 0.10846 |
| 28 | change | hips.lining.min_radius | 275–282, 300–315, 324–328 | 304 | 0.47554 | 0.60188 | 0.066575 |
| 29 | change | hips.lining.off_center | 276–281, 300–314, 325–327 | 313 | 0.082074 | 0.015156 | 0.05 |
| 30 | change | hips.tunic.min_radius | 280–281, 300–314, 325–327 | 312 | 0.53869 | 0.62959 | 0.075417 |
| 31 | change | hips.tunic.off_center | 275–283, 299–329, 336–340 | 313 | 0.19928 | 0.021263 | 0.05 |
| 32 | change | leg.L.calf.min_radius | 275–282, 299–329, 336–340 | 313 | 0.098478 | 0.26095 | 0.02 |
| 33 | change | leg.L.calf.off_center | 275–282, 300–316, 318–329, 337–340 | 313 | 0.23972 | 0.08815 | 0.05 |
| 34 | change | leg.L.cuff_overlap | 304–307, 312–314, 325–326 | 313 | 0.32655 | 0.26122 | 0.04 |
| 35 | change | leg.L.knee.depth | 275–282 | 276 | 0.91532 | 0.80086 | 0.091532 |
| 36 | change | leg.L.knee.off_center | 275–282 | 276 | 0.15563 | 0.10108 | 0.05 |
| 37 | change | leg.L.thigh.depth | 300–314, 325–327 | 325 | 0.83675 | 0.74153 | 0.083675 |
| 38 | change | leg.R.calf.min_radius | 275–282, 300–315, 324–328 | 300 | 0.13792 | 0.27631 | 0.02 |
| 39 | change | leg.R.calf.off_center | 275–282, 300–315, 325–328 | 276 | 0.22023 | 0.083447 | 0.05 |
| 40 | change | leg.R.knee.depth | 275, 278–282, 300–315, 324–328 | 309 | 0.91933 | 0.80095 | 0.091933 |
| 41 | change | leg.R.knee.off_center | 282, 308–311, 314–315, 325–328 | 309 | 0.15735 | 0.10114 | 0.05 |
| 42 | change | rig.Elbow.L.turn_deg | 283–285, 299–300, 324–325 | 300 | 77.748 | 0.17243 | 15 |
| 43 | change | rig.Elbow.R.turn_deg | 300 | 300 | 16.751 | 0.16031 | 15 |
| 44 | change | rig.Hand.L.turn_deg | 283–285, 299–300, 324–325 | 300 | 77.748 | 0.17124 | 15 |
| 45 | change | rig.Hand.R.turn_deg | 300 | 300 | 16.714 | 0.16744 | 15 |
| 46 | change | rig.Head.turn_deg | 283–284, 300, 325 | 300 | 29.348 | 0.21091 | 15 |
| 47 | change | rig.Hem.L.socket | 275–283, 299–329, 336–340 | 300 | 0.30176 | 0.045666 | 0.05 |
| 48 | change | rig.Hem.R.socket | 275–283, 299–341 | 313 | 0.34946 | 0.046453 | 0.05 |
| 49 | change | rig.Neck.turn_deg | 300 | 300 | 16.8 | 0.18136 | 15 |
| 50 | change | rig.Pelvis.socket | 275–283, 299–329, 336–340 | 313 | 0.34704 | 0.029564 | 0.05 |
| 51 | change | rig.Scarf.high.turn_deg | 300 | 300 | 16.818 | 0.17808 | 15 |
| 52 | change | rig.Scarf.low.turn_deg | 300 | 300 | 16.818 | 0.17808 | 15 |
| 53 | change | rig.Shin.L.turn_deg | 275, 283, 300 | 275 | 31.668 | 0.40721 | 15 |
| 54 | change | rig.Shin.R.turn_deg | 275, 283, 299–300 | 275 | 27.397 | 0.30853 | 15 |
| 55 | change | rig.Shoulder.L.socket | 283–319 | 295 | 0.149 | 5.9605e-08 | 0.05 |
| 56 | change | rig.Shoulder.L.turn_deg | 283–284, 299–300, 324 | 300 | 74.986 | 0.15239 | 15 |
| 57 | change | rig.Shoulder.R.turn_deg | 300 | 300 | 16.751 | 0.15907 | 15 |
| 58 | change | rig.Thigh.L.turn_deg | 275, 300 | 275 | 24.513 | 0.23654 | 15 |
| 59 | change | rig.Thigh.R.turn_deg | 275, 300 | 300 | 21.193 | 0.19433 | 15 |
| 60 | change | rig.Torso.turn_deg | 300 | 300 | 16.818 | 0.17808 | 15 |
| 61 | change | torso.waist.depth | 312 | 312 | 1.3239 | 1.1599 | 0.13239 |
| 62 | change | torso.waist.off_center | 284–287, 300–313, 325–327 | 312 | 0.13507 | 0.0049633 | 0.05 |
| 63 | change | upper.collar.intersects.tunic | 283–299 | 283 | 1 | 0 | 0.5 |
| 64 | change | upper.cuff.L.intersects.strap.front | 300–316 | 300 | 1 | 0 | 0.5 |
| 65 | change | upper.eye.L.center_x | 289–293, 367 | 293 | 0.67015 | 0.62468 | 0.04 |
| 66 | change | upper.eye.L.center_y | 335–339 | 336 | 0.82856 | 0.77061 | 0.04 |
| 67 | change | upper.eye.L.max_edge | 315–358 | 315 | 0.079579 | 0.045672 | 0.019895 |
| 68 | change | upper.eye.L.span_x | 315–358 | 317 | 0.59244 | 0.43398 | 0.071093 |
| 69 | change | upper.eye.L.span_y | 275–283, 312–334, 336–338, 340–363 | 360 | 0.093292 | 0.50676 | 0.02 |
| 70 | step | upper.eye.L.span_y | 335–336, 338–341 | 335 | -3.921e-08 | -0.20576 | 0.03555 |
| 71 | change | upper.eye.L.span_z | 315–358 | 331 | 0.28962 | 0.23602 | 0.034755 |
| 72 | change | upper.eye.R.center_x | 289–293, 300–301, 367 | 293 | -0.51313 | -0.57022 | 0.04 |
| 73 | change | upper.eye.R.center_y | 335–339 | 336 | 0.8285 | 0.77049 | 0.04 |
| 74 | change | upper.eye.R.max_edge | 315–358 | 315 | 0.079655 | 0.046049 | 0.019914 |
| 75 | change | upper.eye.R.span_x | 315–358 | 317 | 0.5923 | 0.43598 | 0.071076 |
| 76 | change | upper.eye.R.span_y | 275–283, 312–334, 336–338, 340–363 | 276 | 0.094076 | 0.51322 | 0.02 |
| 77 | step | upper.eye.R.span_y | 335–336, 338–341 | 335 | 2.9998e-05 | -0.20974 | 0.03551 |
| 78 | change | upper.eye.R.span_z | 315–358 | 331 | 0.28952 | 0.23788 | 0.034743 |
| 79 | change | upper.satchel.intersects.tunic | 275–283, 299–341 | 275 | 1 | 0 | 0.5 |
| 80 | change | upper.scarf.high.center_z | 282–284, 287–293, 296–300, 302–308, 311–314, 317–323, 326–329, 332–338, 341–344, 348–352 | 320 | 0.25594 | 0.096901 | 0.04 |
| 81 | change | upper.scarf.high.intersects.hood | 318–324 | 318 | 1 | 0 | 0.5 |
| 82 | change | upper.scarf.high.span_x | 290, 304–307, 319–323, 334–337 | 321 | 0.24226 | 0.18523 | 0.029071 |
| 83 | change | upper.scarf.high.span_z | 282–285, 288–294, 297–301, 303–310, 312–316, 318, 321–325, 327–331, 333–339, 342–345, 348–353 | 313 | 0.80642 | 0.57651 | 0.096771 |
| 84 | change | upper.scarf.low.center_z | 284–286, 290–294, 299–302, 305–310, 314–316, 320–325, 329–332, 335–340 | 323 | 0.19661 | 0.082456 | 0.04 |
| 85 | change | upper.scarf.low.span_x | 301–302, 316–317, 331–332 | 331 | 0.1905 | 0.16078 | 0.02286 |
| 86 | change | upper.scarf.low.span_z | 285–287, 300–302, 306–309, 315–317, 321–324, 330–332, 337 | 301 | 0.55478 | 0.43927 | 0.066573 |
| 87 | change | upper.sheath.intersects.tunic | 284–288, 292–298 | 284 | 1 | 0 | 0.5 |
| 88 | change | upper.strap.front.center_x | 300–313 | 300 | 0.083815 | 0.14528 | 0.04 |
| 89 | change | upper.strap.front.intersects.buckle | 316–323 | 316 | 0 | 1 | 0.5 |
| 90 | change | upper.strap.front.max_edge | 279–281, 283–298, 300–313, 316–323, 325–327 | 286 | 0.070023 | 0.033473 | 0.017506 |
| 91 | change | upper.strap.front.span_y | 275–282, 300–314, 325–329, 331–334 | 312 | 1.0321 | 1.3088 | 0.12385 |
| 92 | change | upper.strap.front.span_z | 276–282, 300–315, 324–328 | 313 | 0.99172 | 0.83108 | 0.11901 |
| 93 | change | upper.strap.rear.max_edge | 285 | 285 | 0.050034 | 0.03268 | 0.015 |
