# Whole-body comparison

Frames 61–115 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\quiet-working-060-legacy.blend

Candidate ..\reach-quiet-working-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | unverified | arm.L.armhole_elbow_span | 61–115 | 61 | unknown | 0.30214 | unknown |
| 2 | change | arm.L.cuff_glove_axial_overlap | 95 | 95 | 0.16986 | 0.20989 | 0.04 |
| 3 | change | arm.L.cuff_glove_radial_offset | 86–98 | 95 | 0.00063261 | 0.14595 | 0.035 |
| 4 | step | arm.L.cuff_glove_radial_offset | 86, 95, 97 | 97 | -5.7984e-08 | -0.048753 | 0.035 |
| 5 | unverified | arm.L.cuff_sleeve_offset | 61–115 | 61 | unknown | 0.10178 | unknown |
| 6 | change | arm.L.elbow_angle_deg | 74–97 | 94 | 173.24 | 129.69 | 15 |
| 7 | change | arm.L.elbow_z | 66–72, 75–86, 88–97 | 93 | 2.2412 | 1.9279 | 0.05 |
| 8 | reversal | arm.L.elbow_z | 86–90 | 87 | 0.039291 | -0.075682 | 0.05 |
| 9 | step | arm.L.elbow_z | 96–97 | 96 | 0.0025973 | 0.10836 | 0.05 |
| 10 | change | arm.L.glove_length | 95 | 95 | 0.78503 | 0.87449 | 0.078503 |
| 11 | change | arm.L.shoulder_offset | 66–93 | 79 | 0.51944 | 0.0015544 | 0.077916 |
| 12 | unverified | arm.L.sleeve_50_area | 61–115 | 61 | unknown | 0.21867 | unknown |
| 13 | unverified | arm.L.sleeve_50_aspect | 61–115 | 61 | unknown | 1.0145 | unknown |
| 14 | unverified | arm.L.sleeve_50_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 15 | unverified | arm.L.sleeve_50_width | 61–115 | 61 | unknown | 0.52449 | unknown |
| 16 | unverified | arm.L.sleeve_80_area | 61–115 | 61 | unknown | 0.19336 | unknown |
| 17 | unverified | arm.L.sleeve_80_aspect | 61–115 | 61 | unknown | 1.0175 | unknown |
| 18 | unverified | arm.L.sleeve_80_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 19 | unverified | arm.L.sleeve_80_width | 61–115 | 61 | unknown | 0.49223 | unknown |
| 20 | step | arm.L.wrist_angle_deg | 86 | 86 | 2.3205e-06 | 19.318 | 18 |
| 21 | change | arm.L.wrist_angle_deg | 87–88, 93–96 | 95 | 19.099 | 48.161 | 18 |
| 22 | change | arm.L.wrist_z | 67–72, 74–85, 87–98, 102 | 93 | 2.1163 | 1.5819 | 0.05 |
| 23 | reversal | arm.L.wrist_z | 76, 84–91 | 87 | 0.04872 | -0.081476 | 0.05 |
| 24 | step | arm.L.wrist_z | 96–100 | 97 | 0.0030446 | 0.13365 | 0.05 |
| 25 | unverified | arm.R.armhole_elbow_span | 61–115 | 61 | unknown | 0.2983 | unknown |
| 26 | change | arm.R.cuff_glove_radial_offset | 72–115 | 82 | 0.0017851 | 0.072407 | 0.035 |
| 27 | unverified | arm.R.cuff_sleeve_offset | 61–115 | 61 | unknown | 0.10175 | unknown |
| 28 | change | arm.R.elbow_angle_deg | 65–84, 89–108, 110–115 | 115 | 118.36 | 172 | 15 |
| 29 | reversal | arm.R.elbow_angle_deg | 111–112 | 111 | -32.359 | 7.2843 | 15 |
| 30 | change | arm.R.elbow_z | 66–86, 95–109 | 80 | 2.3112 | 1.7716 | 0.05 |
| 31 | reversal | arm.R.elbow_z | 82–86 | 83 | -0.045145 | 0.073028 | 0.05 |
| 32 | change | arm.R.glove_width | 75–115 | 89 | 0.54205 | 0.60092 | 0.054205 |
| 33 | change | arm.R.shoulder_offset | 73–115 | 84 | 0.72781 | 0.025877 | 0.10917 |
| 34 | unverified | arm.R.sleeve_50_area | 61–115 | 61 | unknown | 0.21779 | unknown |
| 35 | unverified | arm.R.sleeve_50_aspect | 61–115 | 61 | unknown | 1.011 | unknown |
| 36 | unverified | arm.R.sleeve_50_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 37 | unverified | arm.R.sleeve_50_width | 61–115 | 61 | unknown | 0.52429 | unknown |
| 38 | unverified | arm.R.sleeve_80_area | 61–115 | 61 | unknown | 0.19227 | unknown |
| 39 | unverified | arm.R.sleeve_80_aspect | 61–115 | 61 | unknown | 1.0128 | unknown |
| 40 | unverified | arm.R.sleeve_80_fallback | 61–115 | 61 | unknown | 0 | unknown |
| 41 | unverified | arm.R.sleeve_80_width | 61–115 | 61 | unknown | 0.49203 | unknown |
| 42 | change | arm.R.wrist_angle_deg | 81–83, 97 | 82 | 19.044 | 41.987 | 18 |
| 43 | change | arm.R.wrist_z | 66–71, 74–83, 86–97, 103–108, 111–115 | 79 | 2.15 | 1.844 | 0.05 |
| 44 | reversal | arm.R.wrist_z | 81–83, 109 | 82 | -0.026157 | 0.089985 | 0.05 |
| 45 | change | boot.L.sole.ground_z | 69–84 | 81 | -7.3356e-09 | 0.09467 | 0.015 |
| 46 | step | boot.L.sole.ground_z | 69–71, 83–85 | 84 | 5.9605e-07 | -0.03769 | 0.015 |
| 47 | change | boot.L.sole.top_z | 69–84 | 81 | 0.078443 | 0.17311 | 0.015 |
| 48 | step | boot.L.sole.top_z | 69–71, 83–85 | 84 | 5.7734e-07 | -0.03769 | 0.015 |
| 49 | change | boot.L.sole.world_x | 70–84 | 81 | 0.79502 | 0.71733 | 0.015 |
| 50 | step | boot.L.sole.world_x | 83–85 | 84 | -1.2522e-08 | 0.030646 | 0.015 |
| 51 | unverified | hips.hem.depth | 72–85 | 72 | 1.3418 | unknown | unknown |
| 52 | change | hips.hem.drop.back | 85–96 | 94 | 0.51381 | 0.4336 | 0.04 |
| 53 | change | hips.hem.drop.front | 73–83, 86–96 | 91 | 0.5338 | 0.47482 | 0.04 |
| 54 | change | hips.hem.drop.left | 80–81 | 81 | 0.45065 | 0.40897 | 0.04 |
| 55 | change | hips.hem.drop.left_back | 76, 78–81 | 81 | 0.51216 | 0.47093 | 0.04 |
| 56 | change | hips.hem.drop.left_front | 71–97 | 81 | 0.52524 | 0.44181 | 0.04 |
| 57 | change | hips.hem.drop.right | 85–96 | 91 | 0.43801 | 0.33217 | 0.04 |
| 58 | change | hips.hem.drop.right_back | 84–96 | 91 | 0.50265 | 0.38507 | 0.04 |
| 59 | change | hips.hem.drop.right_front | 67–97 | 92 | 0.48 | 0.24125 | 0.04 |
| 60 | step | hips.hem.drop.right_front | 86, 96–97 | 97 | -0.00075744 | 0.049346 | 0.04 |
| 61 | unverified | hips.hem.min_radius | 72–85 | 72 | 0.6546 | unknown | unknown |
| 62 | change | hips.hem.min_radius | 86–95 | 92 | 0.65707 | 0.52523 | 0.09199 |
| 63 | change | hips.hem.off_center | 69–71, 86–97 | 92 | 0.024649 | 0.16795 | 0.05 |
| 64 | unverified | hips.hem.off_center | 72–85 | 72 | 0.033139 | unknown | unknown |
| 65 | unverified | hips.hem.width | 72–85 | 72 | 1.9873 | unknown | unknown |
| 66 | change | hips.lining.min_radius | 72–96 | 92 | 0.59189 | 0.41432 | 0.082865 |
| 67 | change | hips.lining.off_center | 72–96 | 92 | 0.022516 | 0.12049 | 0.05 |
| 68 | change | hips.tunic.min_radius | 86–94 | 92 | 0.61646 | 0.51023 | 0.086305 |
| 69 | change | hips.tunic.off_center | 71–97 | 92 | 0.014418 | 0.1501 | 0.05 |
| 70 | change | leg.L.calf.depth | 88–94 | 90 | 0.72785 | 0.64067 | 0.072785 |
| 71 | change | leg.L.calf.min_radius | 80–82, 86–96 | 91 | 0.278 | 0.16025 | 0.03892 |
| 72 | change | leg.L.calf.off_center | 88–94 | 91 | 0.077644 | 0.1492 | 0.05 |
| 73 | change | leg.R.calf.depth | 70–83 | 77 | 0.72053 | 0.62569 | 0.072053 |
| 74 | change | leg.R.calf.min_radius | 66–86 | 75 | 0.26977 | 0.0774 | 0.037767 |
| 75 | step | leg.R.calf.min_radius | 68, 86–87 | 86 | -0.00093283 | 0.053025 | 0.037156 |
| 76 | change | leg.R.calf.off_center | 67–86 | 83 | 0.08523 | 0.23268 | 0.05 |
| 77 | change | leg.R.cuff_overlap | 70–84 | 81 | 0.25941 | 0.37843 | 0.04 |
| 78 | step | leg.R.cuff_overlap | 85 | 85 | -2.2596e-07 | -0.058371 | 0.04 |
| 79 | change | leg.R.knee.depth | 68–84 | 71 | 0.82408 | 0.91791 | 0.082408 |
| 80 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 85–86, 97–98 | 97 | 88.208 | 576.29 | 450 |
| 81 | change | rig.Elbow.L.turn_deg | 97 | 97 | 2.9403 | 19.21 | 15 |
| 82 | change | rig.Hand.L.turn_deg | 95 | 95 | 1.0419 | 16.584 | 15 |
| 83 | angular speed (deg/s) | rig.Hand.L.turn_deg | 95 | 95 | 31.258 | 497.53 | 450 |
| 84 | change | rig.Hem.L.socket | 69–86 | 75 | 0.042058 | 0.18184 | 0.05 |
| 85 | change | rig.Hem.R.socket | 66–98 | 92 | 0.066143 | 0.38447 | 0.05 |
| 86 | step | rig.Hem.R.socket | 96–98 | 97 | 1.7629e-06 | -0.064007 | 0.05 |
| 87 | change | rig.Pelvis.socket | 66–96 | 81 | 0.018481 | 0.47779 | 0.05 |
| 88 | step | rig.Pelvis.socket | 67–70, 84–86 | 85 | 0.001122 | -0.084871 | 0.05 |
| 89 | change | rig.Satchel.socket | 68–96 | 81 | 0.21747 | 0.60172 | 0.05 |
| 90 | step | rig.Satchel.socket | 68–71, 83–85, 95–96 | 84 | 0.00078904 | -0.074593 | 0.05 |
| 91 | angular speed (deg/s) | rig.Shin.L.turn_deg | 85 | 85 | 9.2507 | 458.42 | 450 |
| 92 | change | rig.Shoulder.L.socket | 66–93 | 79 | 0.51944 | 0.0015544 | 0.05 |
| 93 | reversal | rig.Shoulder.L.socket | 87–88 | 88 | -0.03908 | 0.011752 | 0.05 |
| 94 | change | rig.Shoulder.L.turn_deg | 85–87 | 86 | 1.3808 | 22.804 | 15 |
| 95 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 85–87 | 86 | 41.424 | 684.13 | 450 |
| 96 | change | rig.Shoulder.R.socket | 73–115 | 84 | 0.72781 | 0.025877 | 0.05 |
| 97 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 84 | 84 | 62.187 | 452.32 | 450 |
| 98 | change | rig.Shoulder.R.turn_deg | 111 | 111 | 23.249 | 3.9538 | 15 |
| 99 | change | upper.collar.intersects.tunic | 68–83 | 68 | 1 | 0 | 0.5 |
| 100 | shared risk | upper.collar.intersects.tunic | 84–115 | 84 | 1 | 1 | 0.5 |
| 101 | step | upper.collar.intersects.tunic | 84 | 84 | 0 | 1 | 0.5 |
| 102 | change | upper.eye.L.center_x | 63–80, 84–97 | 70 | 0.64701 | 0.53413 | 0.04 |
| 103 | change | upper.eye.L.center_y | 65–71 | 69 | 0.79744 | 0.75363 | 0.04 |
| 104 | change | upper.eye.L.center_z | 70 | 70 | 1.1368 | 1.1774 | 0.04 |
| 105 | change | upper.eye.L.span_y | 61–115 | 88 | 0.18224 | 0.50707 | 0.021869 |
| 106 | step | upper.eye.L.span_y | 82–83, 85–86 | 83 | -0.00092437 | -0.04343 | 0.0221 |
| 107 | change | upper.eye.L.span_z | 64–79 | 70 | 0.2613 | 0.20484 | 0.031356 |
| 108 | change | upper.eye.R.center_x | 63–87, 95–97 | 69 | -0.56173 | -0.69253 | 0.04 |
| 109 | step | upper.eye.R.center_x | 63, 82–83 | 82 | -0.0020542 | 0.087193 | 0.04 |
| 110 | change | upper.eye.R.center_y | 65–71 | 69 | 0.79727 | 0.75362 | 0.04 |
| 111 | change | upper.eye.R.center_z | 65–78 | 70 | 1.1526 | 1.0972 | 0.04 |
| 112 | change | upper.eye.R.span_y | 61–115 | 85 | 0.18344 | 0.51323 | 0.022012 |
| 113 | change | upper.satchel.intersects.tunic | 70–84 | 70 | 0 | 1 | 0.5 |
| 114 | step | upper.satchel.intersects.tunic | 70, 85 | 70 | 0 | 1 | 0.5 |
| 115 | change | upper.strap.front.center_x | 71–83, 85–114 | 78 | 0.16129 | -0.084497 | 0.04 |
| 116 | step | upper.strap.front.center_x | 72–74, 83–86, 115 | 84 | 0.00047665 | 0.12015 | 0.04 |
| 117 | change | upper.strap.front.center_y | 67–73, 75, 80–114 | 87 | 0.50371 | 0.69017 | 0.04 |
| 118 | step | upper.strap.front.center_y | 84, 115 | 115 | -0.0017504 | -0.065816 | 0.04 |
| 119 | change | upper.strap.front.center_z | 69–87 | 73 | 0.52711 | 0.46227 | 0.04 |
| 120 | change | upper.strap.front.intersects.strap.rear | 88–91, 95–114 | 88 | 1 | 0 | 0.5 |
| 121 | step | upper.strap.front.intersects.strap.rear | 88, 92, 95, 115 | 88 | 0 | -1 | 0.5 |
| 122 | change | upper.strap.front.max_edge | 71–114 | 94 | 0.032924 | 0.12476 | 0.015 |
| 123 | step | upper.strap.front.max_edge | 88, 95, 115 | 115 | 1.2069e-05 | -0.072876 | 0.015 |
| 124 | change | upper.strap.front.span_x | 87–96 | 92 | 1.417 | 1.1176 | 0.17005 |
| 125 | change | upper.strap.front.span_y | 67–96 | 81 | 1.2891 | 0.87755 | 0.15469 |
| 126 | change | upper.strap.front.span_z | 67–85 | 71 | 0.90125 | 0.62163 | 0.10815 |
| 127 | step | upper.strap.rear.center_x | 69–71, 84–85 | 85 | -0.00034711 | 0.11636 | 0.04 |
| 128 | change | upper.strap.rear.center_x | 70–84 | 83 | -0.20286 | -0.43194 | 0.04 |
| 129 | step | upper.strap.rear.center_z | 69–70, 83–85 | 85 | 0.00045857 | -0.1094 | 0.04 |
| 130 | change | upper.strap.rear.center_z | 70–84 | 83 | -0.16478 | 0.012666 | 0.04 |
| 131 | change | upper.strap.rear.max_edge | 64–97 | 77 | 0.032642 | 0.15145 | 0.015 |
| 132 | step | upper.strap.rear.max_edge | 64, 72–73, 83–84 | 83 | 2.2107e-06 | -0.045825 | 0.015 |
| 133 | change | upper.strap.rear.span_y | 76–83 | 81 | 1.0983 | 0.95862 | 0.13179 |
| 134 | change | upper.strap.rear.span_z | 68–85 | 72 | 1.4567 | 1.0484 | 0.1748 |
