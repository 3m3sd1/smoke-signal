# Whole-body comparison

Frames 61–115 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\working-quiet-060-legacy.blend

Candidate ..\reach-working-quiet-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | unverified | arm.L.armhole_elbow_span | 61–115 | 61 | unknown | 0.44295 | unknown |
| 2 | change | arm.L.cuff_glove_radial_offset | 72–84 | 83 | 0.00063313 | 0.098397 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 72, 84 | 72 | 7.0508e-08 | 0.046562 | 0.035 |
| 4 | unverified | arm.L.cuff_sleeve_offset | 61–115 | 61 | unknown | 0.10178 | unknown |
| 5 | change | arm.L.elbow_angle_deg | 71–101 | 82 | 173.36 | 116.57 | 15 |
| 6 | change | arm.L.elbow_z | 69–85, 88–102, 105–110 | 80 | 2.2579 | 1.9451 | 0.05 |
| 7 | step | arm.L.elbow_z | 72 | 72 | 0.0052028 | 0.072991 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 75–76, 84–86 | 84 | -0.021525 | 0.065685 | 0.05 |
| 9 | change | arm.L.shoulder_offset | 82–110 | 95 | 0.52576 | 1.0745e-07 | 0.078864 |
| 10 | reversal | arm.L.shoulder_offset | 87 | 87 | 0.037914 | -0.017388 | 0.055 |
| 11 | unverified | arm.L.sleeve_50_area | 61–115 | 61 | unknown | 0.26265 | unknown |
| 12 | unverified | arm.L.sleeve_50_aspect | 61–115 | 61 | unknown | 1.0517 | unknown |
| 13 | unverified | arm.L.sleeve_50_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 14 | unverified | arm.L.sleeve_50_width | 61–115 | 61 | unknown | 0.56375 | unknown |
| 15 | unverified | arm.L.sleeve_80_area | 61–115 | 61 | unknown | 0.21116 | unknown |
| 16 | unverified | arm.L.sleeve_80_aspect | 61–115 | 61 | unknown | 1.0734 | unknown |
| 17 | unverified | arm.L.sleeve_80_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 18 | unverified | arm.L.sleeve_80_width | 61–115 | 61 | unknown | 0.50113 | unknown |
| 19 | step | arm.L.wrist_angle_deg | 72 | 72 | 1.7739e-05 | 18.475 | 18 |
| 20 | change | arm.L.wrist_z | 68–86, 89–103, 106–109 | 79 | 2.1535 | 1.5916 | 0.05 |
| 21 | reversal | arm.L.wrist_z | 70–72, 74–75, 84–90 | 85 | -0.040491 | 0.081865 | 0.05 |
| 22 | unverified | arm.R.armhole_elbow_span | 61–115 | 61 | unknown | 0.45178 | unknown |
| 23 | change | arm.R.cuff_glove_radial_offset | 63–67, 82–100 | 86 | 0.00063415 | 0.084445 | 0.035 |
| 24 | unverified | arm.R.cuff_sleeve_offset | 61–115 | 61 | unknown | 0.10166 | unknown |
| 25 | change | arm.R.elbow_angle_deg | 61–64, 67–79, 84–101 | 96 | 169.81 | 102.71 | 15 |
| 26 | reversal | arm.R.elbow_angle_deg | 67 | 67 | 26.207 | -2.3973 | 15 |
| 27 | change | arm.R.elbow_z | 61–103 | 96 | 2.2858 | 1.6277 | 0.05 |
| 28 | reversal | arm.R.elbow_z | 68, 80, 93–95, 98–102 | 99 | -0.032928 | 0.089209 | 0.05 |
| 29 | step | arm.R.elbow_z | 86–87 | 87 | -0.0030138 | -0.070779 | 0.05 |
| 30 | change | arm.R.glove_width | 61–94 | 61 | 0.54205 | 0.60092 | 0.054205 |
| 31 | change | arm.R.shoulder_offset | 61–103 | 87 | 0.74858 | 0.0008204 | 0.11229 |
| 32 | unverified | arm.R.sleeve_50_area | 61–115 | 61 | unknown | 0.24375 | unknown |
| 33 | unverified | arm.R.sleeve_50_aspect | 61–115 | 61 | unknown | 1.1442 | unknown |
| 34 | unverified | arm.R.sleeve_50_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 35 | unverified | arm.R.sleeve_50_width | 61–115 | 61 | unknown | 0.522 | unknown |
| 36 | unverified | arm.R.sleeve_80_area | 61–115 | 61 | unknown | 0.19468 | unknown |
| 37 | unverified | arm.R.sleeve_80_aspect | 61–115 | 61 | unknown | 1.1771 | unknown |
| 38 | unverified | arm.R.sleeve_80_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 39 | unverified | arm.R.sleeve_80_width | 61–115 | 61 | unknown | 0.48345 | unknown |
| 40 | change | arm.R.wrist_angle_deg | 85–87, 91–92, 99–100 | 86 | 19.099 | 47.05 | 18 |
| 41 | change | arm.R.wrist_z | 61–83, 87–102 | 71 | 2.6757 | 2.1753 | 0.05 |
| 42 | reversal | arm.R.wrist_z | 64, 68, 80–81, 93, 95, 98–100 | 80 | -0.055983 | 0.051377 | 0.05 |
| 43 | step | arm.R.wrist_z | 87, 89 | 87 | -0.0032549 | -0.063169 | 0.05 |
| 44 | change | boot.L.sole.ground_z | 85–99 | 95 | 2.9069e-07 | 0.10187 | 0.015 |
| 45 | step | boot.L.sole.ground_z | 85–87, 97–100 | 85 | -5.9605e-07 | 0.038322 | 0.015 |
| 46 | change | boot.L.sole.top_z | 85–99 | 95 | 0.078443 | 0.18031 | 0.015 |
| 47 | step | boot.L.sole.top_z | 85–87, 97–100 | 85 | -5.7267e-07 | 0.038322 | 0.015 |
| 48 | change | boot.L.sole.world_x | 85–98 | 95 | 0.79502 | 0.70722 | 0.015 |
| 49 | step | boot.L.sole.world_x | 85–87, 97–99 | 86 | 8.2108e-08 | -0.033374 | 0.015 |
| 50 | unverified | hips.hem.depth | 82–96 | 82 | 1.3389 | unknown | unknown |
| 51 | change | hips.hem.drop.back | 72–84 | 82 | 0.51504 | 0.42456 | 0.04 |
| 52 | change | hips.hem.drop.front | 73–84, 86–97 | 95 | 0.53131 | 0.46759 | 0.04 |
| 53 | change | hips.hem.drop.left | 86–95 | 88 | 0.45525 | 0.40854 | 0.04 |
| 54 | change | hips.hem.drop.left_back | 87–95 | 90 | 0.51265 | 0.47003 | 0.04 |
| 55 | change | hips.hem.drop.left_front | 71–97 | 95 | 0.52524 | 0.43545 | 0.04 |
| 56 | change | hips.hem.drop.right | 72–84 | 82 | 0.44027 | 0.32467 | 0.04 |
| 57 | change | hips.hem.drop.right_back | 71–85 | 82 | 0.50482 | 0.37789 | 0.04 |
| 58 | change | hips.hem.drop.right_front | 69–98 | 82 | 0.48704 | 0.22646 | 0.04 |
| 59 | step | hips.hem.drop.right_front | 84–85 | 84 | -0.0010899 | 0.065834 | 0.04 |
| 60 | change | hips.hem.min_radius | 73–81 | 81 | 0.66082 | 0.52895 | 0.092515 |
| 61 | unverified | hips.hem.min_radius | 82–96 | 82 | 0.66103 | unknown | unknown |
| 62 | change | hips.hem.off_center | 70–81, 97–98 | 81 | 0.022027 | 0.1639 | 0.05 |
| 63 | unverified | hips.hem.off_center | 82–96 | 82 | 0.021308 | unknown | unknown |
| 64 | unverified | hips.hem.width | 82–96 | 82 | 1.9817 | unknown | unknown |
| 65 | change | hips.lining.depth | 82 | 82 | 1.2185 | 1.0962 | 0.12185 |
| 66 | change | hips.lining.min_radius | 71–96 | 82 | 0.60011 | 0.4076 | 0.084016 |
| 67 | change | hips.lining.off_center | 71–96 | 82 | 0.020695 | 0.12509 | 0.05 |
| 68 | change | hips.tunic.min_radius | 74–84 | 82 | 0.62049 | 0.50645 | 0.086868 |
| 69 | change | hips.tunic.off_center | 70–97 | 82 | 0.011585 | 0.15519 | 0.05 |
| 70 | change | leg.L.calf.depth | 74–82 | 81 | 0.72675 | 0.63231 | 0.072675 |
| 71 | change | leg.L.calf.min_radius | 70–84, 86–96 | 77 | 0.27376 | 0.15113 | 0.038327 |
| 72 | step | leg.L.calf.min_radius | 84 | 84 | 0.00029896 | 0.046738 | 0.038897 |
| 73 | change | leg.L.calf.off_center | 72–82 | 76 | 0.080231 | 0.16065 | 0.05 |
| 74 | change | leg.L.calf.width | 89–95 | 95 | 0.62055 | 0.55388 | 0.062055 |
| 75 | change | leg.R.calf.depth | 85–97 | 88 | 0.71731 | 0.62653 | 0.071731 |
| 76 | change | leg.R.calf.min_radius | 83–100 | 87 | 0.26358 | 0.073078 | 0.036901 |
| 77 | step | leg.R.calf.min_radius | 83–84, 99–101 | 83 | -0.00062545 | -0.067432 | 0.037485 |
| 78 | change | leg.R.calf.off_center | 83–99 | 85 | 0.086111 | 0.23742 | 0.05 |
| 79 | step | leg.R.calf.off_center | 83 | 83 | 0.00034809 | 0.062784 | 0.05 |
| 80 | change | leg.R.cuff_overlap | 84–98 | 92 | 0.25941 | 0.38716 | 0.04 |
| 81 | step | leg.R.cuff_overlap | 84–85, 98–99 | 99 | 3.5838e-08 | -0.064976 | 0.04 |
| 82 | change | leg.R.knee.depth | 83–84 | 83 | 0.83262 | 0.91811 | 0.083262 |
| 83 | change | rig.Elbow.L.turn_deg | 72–74 | 72 | 0.2453 | 30.893 | 15 |
| 84 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 72–74, 84 | 72 | 7.359 | 926.78 | 450 |
| 85 | step | rig.Elbow.L.turn_deg | 72 | 72 | 0.0027934 | 24.332 | 15 |
| 86 | change | rig.Hand.L.turn_deg | 73 | 73 | 0.24767 | 15.71 | 15 |
| 87 | angular speed (deg/s) | rig.Hand.L.turn_deg | 73 | 73 | 7.4302 | 471.31 | 450 |
| 88 | change | rig.Hem.L.socket | 70–77, 83–98 | 95 | 0.069548 | 0.1866 | 0.05 |
| 89 | change | rig.Hem.R.socket | 69–99 | 82 | 0.053993 | 0.39714 | 0.05 |
| 90 | step | rig.Hem.R.socket | 84–85 | 84 | 0.0022965 | -0.066861 | 0.05 |
| 91 | change | rig.Pelvis.socket | 70–100 | 88 | 0.02463 | 0.48048 | 0.05 |
| 92 | step | rig.Pelvis.socket | 84–86, 97–101 | 99 | 0.00095594 | -0.10777 | 0.05 |
| 93 | change | rig.Satchel.socket | 72–98 | 95 | 0.22029 | 0.61373 | 0.05 |
| 94 | step | rig.Satchel.socket | 85–86, 97–100 | 98 | 0.000233 | -0.12781 | 0.05 |
| 95 | change | rig.Shin.L.turn_deg | 84 | 84 | 0.46071 | 18.626 | 15 |
| 96 | angular speed (deg/s) | rig.Shin.L.turn_deg | 84 | 84 | 13.821 | 558.77 | 450 |
| 97 | change | rig.Shin.R.turn_deg | 83–84 | 83 | 0.48304 | 17.664 | 15 |
| 98 | angular speed (deg/s) | rig.Shin.R.turn_deg | 83–84 | 83 | 14.491 | 529.91 | 450 |
| 99 | change | rig.Shoulder.L.socket | 82–110 | 95 | 0.52576 | 1.0745e-07 | 0.05 |
| 100 | reversal | rig.Shoulder.L.socket | 85–88 | 87 | 0.037914 | -0.017388 | 0.05 |
| 101 | change | rig.Shoulder.L.turn_deg | 72–74, 83–84 | 72 | 0.24531 | 22.296 | 15 |
| 102 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 72–74, 83–85 | 72 | 7.3594 | 668.88 | 450 |
| 103 | change | rig.Shoulder.R.socket | 61–103 | 87 | 0.74858 | 0.0008204 | 0.05 |
| 104 | shared risk | upper.collar.intersects.tunic | 61–85 | 61 | 1 | 1 | 0.5 |
| 105 | change | upper.collar.intersects.tunic | 86–108 | 86 | 1 | 0 | 0.5 |
| 106 | step | upper.collar.intersects.tunic | 86 | 86 | 0 | -1 | 0.5 |
| 107 | change | upper.eye.L.center_x | 78–95 | 82 | 0.67194 | 0.53184 | 0.04 |
| 108 | change | upper.eye.L.center_z | 81–94 | 92 | 1.1259 | 1.1774 | 0.04 |
| 109 | change | upper.eye.L.span_y | 61–115 | 82 | 0.16414 | 0.50737 | 0.02 |
| 110 | reversal | upper.eye.L.span_y | 96–97 | 96 | 0.0027556 | -0.028495 | 0.020769 |
| 111 | change | upper.eye.L.span_z | 81–94 | 92 | 0.25043 | 0.20484 | 0.030051 |
| 112 | change | upper.eye.R.center_x | 74–95 | 84 | -0.4864 | -0.69253 | 0.04 |
| 113 | step | upper.eye.R.center_x | 79, 95–97 | 96 | -0.0033725 | 0.062806 | 0.04 |
| 114 | change | upper.eye.R.center_z | 80–94 | 92 | 1.1715 | 1.0973 | 0.04 |
| 115 | change | upper.eye.R.span_y | 61–115 | 69 | 0.17699 | 0.51365 | 0.021239 |
| 116 | change | upper.eye.R.span_z | 80–94 | 90 | 0.22352 | 0.27493 | 0.026823 |
| 117 | change | upper.satchel.intersects.tunic | 84–97 | 84 | 0 | 1 | 0.5 |
| 118 | step | upper.satchel.intersects.tunic | 84, 98 | 84 | 0 | 1 | 0.5 |
| 119 | change | upper.strap.front.center_x | 67–76, 78–84, 86–97 | 95 | 0.17318 | -0.089734 | 0.04 |
| 120 | step | upper.strap.front.center_x | 67–68, 74, 80–81, 84–87, 96–98 | 86 | 0.00076826 | -0.15891 | 0.04 |
| 121 | change | upper.strap.front.center_y | 67–87, 96–99 | 83 | 0.4993 | 0.70813 | 0.04 |
| 122 | step | upper.strap.front.center_y | 67–68, 74, 80–81, 85–86 | 86 | 0.0012388 | -0.061445 | 0.04 |
| 123 | change | upper.strap.front.center_z | 82–98 | 84 | 0.52305 | 0.44874 | 0.04 |
| 124 | change | upper.strap.front.intersects.strap.rear | 67 | 67 | 1 | 0 | 0.5 |
| 125 | step | upper.strap.front.intersects.strap.rear | 67–68 | 67 | 0 | -1 | 0.5 |
| 126 | change | upper.strap.front.max_edge | 67–97 | 74 | 0.033275 | 0.13583 | 0.015 |
| 127 | step | upper.strap.front.max_edge | 67, 73, 75, 80, 83, 85, 88, 96 | 67 | -1.9813e-05 | 0.075831 | 0.015 |
| 128 | change | upper.strap.front.span_x | 72–82 | 80 | 1.4242 | 1.1408 | 0.17091 |
| 129 | change | upper.strap.front.span_y | 71–99 | 86 | 1.2816 | 0.87318 | 0.15379 |
| 130 | change | upper.strap.front.span_z | 84–99 | 97 | 0.92308 | 0.64046 | 0.11077 |
| 131 | change | upper.strap.rear.center_x | 84–103 | 97 | -0.20568 | -0.46 | 0.04 |
| 132 | step | upper.strap.rear.center_x | 84–85, 98–99 | 98 | -5.6597e-05 | 0.14088 | 0.04 |
| 133 | change | upper.strap.rear.center_y | 82–83, 94–97 | 97 | 0.53585 | 0.48271 | 0.04 |
| 134 | step | upper.strap.rear.center_y | 98 | 98 | 0.00039185 | 0.043932 | 0.04 |
| 135 | step | upper.strap.rear.center_z | 84–85, 97–99 | 85 | 0.00045857 | 0.12279 | 0.04 |
| 136 | change | upper.strap.rear.center_z | 85–98 | 97 | -0.16317 | 0.011381 | 0.04 |
| 137 | change | upper.strap.rear.max_edge | 71–114 | 89 | 0.032602 | 0.14964 | 0.015 |
| 138 | step | upper.strap.rear.max_edge | 85–87, 96, 106, 115 | 86 | -7.6673e-06 | 0.044904 | 0.015 |
| 139 | change | upper.strap.rear.span_y | 85–95 | 88 | 1.081 | 0.94224 | 0.12972 |
| 140 | change | upper.strap.rear.span_z | 84–98 | 86 | 1.4653 | 1.0828 | 0.17584 |
