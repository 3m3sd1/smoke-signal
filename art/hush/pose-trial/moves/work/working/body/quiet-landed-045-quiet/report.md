# Whole-body comparison

Frames 46–145 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-045.blend

Candidate ..\..\route\quiet-landed-045-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 60–96 | 65 | 0.49765 | 0.30216 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 77–97 | 87 | 90.253 | 155.88 | 15 |
| 3 | change | arm.L.elbow_z | 52–92, 94–99, 101–120 | 62 | 2.8098 | 2.1079 | 0.05 |
| 4 | change | arm.L.glove_length | 53–101 | 78 | 0.71287 | 0.79607 | 0.071287 |
| 5 | change | arm.L.knuckle_crown_radius | 53–100 | 75 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 60–96 | 72 | 0.149 | 6.0069e-08 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 62–75 | 75 | 0.26096 | 0.21833 | 0.041753 |
| 8 | change | arm.L.sleeve_80_fallback | 85–90 | 85 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 53–100 | 77 | 1.0526e-05 | 25.08 | 18 |
| 10 | change | arm.L.wrist_z | 51–58, 60–91, 93–123 | 62 | 3.1474 | 1.8974 | 0.05 |
| 11 | reversal | arm.L.wrist_z | 76–77 | 77 | -1.1657 | 0.0054634 | 0.05 |
| 12 | change | arm.R.elbow_z | 52–100, 102–104, 106–112, 119–123 | 97 | 2.3693 | 1.9602 | 0.05 |
| 13 | change | arm.R.wrist_z | 52–86, 88–91, 93–100, 106–113, 119–124 | 97 | 2.1324 | 1.6858 | 0.05 |
| 14 | change | boot.L.sole.ground_z | 93–100, 107–112 | 97 | 0.37531 | 2.3108e-07 | 0.015 |
| 15 | change | boot.L.sole.top_z | 93–100, 107–112 | 97 | 0.45375 | 0.078443 | 0.015 |
| 16 | change | boot.R.sole.ground_z | 93–100, 107–112 | 97 | 0.37531 | 5.5997e-07 | 0.015 |
| 17 | change | boot.R.sole.top_z | 93–100, 107–112 | 97 | 0.45375 | 0.078444 | 0.015 |
| 18 | change | hips.hem.drop.back | 52–59, 77–92, 101–105 | 90 | 0.42627 | 0.51401 | 0.04 |
| 19 | change | hips.hem.drop.front | 52–59, 76–118 | 89 | 0.38422 | 0.53265 | 0.04 |
| 20 | change | hips.hem.drop.left | 52–59, 77–92, 102–105 | 84 | 0.37045 | 0.4563 | 0.04 |
| 21 | change | hips.hem.drop.left_back | 52–59, 77–92, 101–105 | 77 | 0.42392 | 0.51029 | 0.04 |
| 22 | change | hips.hem.drop.left_front | 52–60, 76–118 | 89 | 0.31718 | 0.52756 | 0.04 |
| 23 | change | hips.hem.drop.right | 52–59, 77–92, 101–105 | 90 | 0.33894 | 0.43719 | 0.04 |
| 24 | change | hips.hem.drop.right_back | 52–59, 77–92, 101–105, 114–116 | 90 | 0.40237 | 0.50176 | 0.04 |
| 25 | change | hips.hem.drop.right_front | 52–60, 76–93, 101–106, 113–118 | 90 | 0.27593 | 0.4797 | 0.04 |
| 26 | change | hips.hem.min_radius | 53–58, 77–91, 102–104 | 83 | 0.55591 | 0.66102 | 0.077827 |
| 27 | change | hips.hem.off_center | 52–60, 76–118 | 90 | 0.22595 | 0.024917 | 0.05 |
| 28 | change | hips.lining.depth | 77–91, 102–104 | 90 | 1.0817 | 1.2157 | 0.10817 |
| 29 | change | hips.lining.min_radius | 52–59, 77–92, 101–105 | 77 | 0.47589 | 0.60386 | 0.066625 |
| 30 | change | hips.lining.off_center | 53–58, 77–85, 88–91, 102–104 | 77 | 0.077019 | 0.014469 | 0.05 |
| 31 | change | hips.tunic.min_radius | 77–84, 89–90 | 79 | 0.54143 | 0.62129 | 0.0758 |
| 32 | change | hips.tunic.off_center | 52–59, 76–111, 113–118 | 90 | 0.19928 | 0.014612 | 0.05 |
| 33 | change | leg.L.calf.min_radius | 52–59, 76–118 | 90 | 0.098478 | 0.27801 | 0.02 |
| 34 | change | leg.L.calf.off_center | 52–59, 77–106, 113–117 | 90 | 0.23972 | 0.077665 | 0.05 |
| 35 | change | leg.L.cuff_overlap | 81–84, 89–91, 102–103 | 90 | 0.32655 | 0.26122 | 0.04 |
| 36 | change | leg.L.knee.depth | 85–87, 92–101, 105–106, 113–117 | 92 | 0.91497 | 0.79521 | 0.091497 |
| 37 | change | leg.L.knee.off_center | 92–93, 101, 105–106, 114–116 | 92 | 0.15545 | 0.0983 | 0.05 |
| 38 | change | leg.L.thigh.depth | 77–85, 87–89, 91, 102–104 | 102 | 0.83675 | 0.74502 | 0.083675 |
| 39 | change | leg.R.calf.depth | 102 | 102 | 0.79564 | 0.71607 | 0.079564 |
| 40 | change | leg.R.calf.min_radius | 52–59, 77–92, 101–105 | 77 | 0.13792 | 0.26945 | 0.02 |
| 41 | change | leg.R.calf.off_center | 52–59, 77–91, 102–105 | 77 | 0.21564 | 0.083807 | 0.05 |
| 42 | change | leg.R.knee.depth | 52, 59 | 52 | 0.91973 | 0.81786 | 0.091973 |
| 43 | change | rig.Elbow.L.turn_deg | 60–62, 76–77, 101–102 | 77 | 77.748 | 0.3069 | 15 |
| 44 | change | rig.Elbow.R.turn_deg | 77 | 77 | 16.751 | 0.25208 | 15 |
| 45 | change | rig.Hand.L.turn_deg | 60–62, 76–77, 101–102 | 77 | 77.748 | 0.35142 | 15 |
| 46 | change | rig.Hand.R.turn_deg | 77 | 77 | 16.714 | 0.26542 | 15 |
| 47 | change | rig.Head.turn_deg | 60–61, 77, 102 | 77 | 29.348 | 0.48888 | 15 |
| 48 | change | rig.Hem.L.socket | 52–60, 76–109, 113–118 | 77 | 0.30176 | 0.045633 | 0.05 |
| 49 | change | rig.Hem.R.socket | 52–60, 76–118 | 90 | 0.34946 | 0.066751 | 0.05 |
| 50 | change | rig.Neck.turn_deg | 77 | 77 | 16.8 | 0.31289 | 15 |
| 51 | change | rig.Pelvis.socket | 52–60, 76–106, 113–118 | 90 | 0.34704 | 0.026165 | 0.05 |
| 52 | change | rig.Scarf.high.turn_deg | 77 | 77 | 16.818 | 0.29286 | 15 |
| 53 | change | rig.Scarf.low.turn_deg | 77 | 77 | 16.818 | 0.29286 | 15 |
| 54 | change | rig.Shin.L.turn_deg | 52, 60, 77 | 77 | 27.302 | 0.81513 | 15 |
| 55 | change | rig.Shin.R.turn_deg | 52, 60, 76–77 | 52 | 26.967 | 0.13782 | 15 |
| 56 | change | rig.Shoulder.L.socket | 60–96 | 72 | 0.149 | 6.0069e-08 | 0.05 |
| 57 | change | rig.Shoulder.L.turn_deg | 60–61, 76–77, 101 | 77 | 74.986 | 0.2932 | 15 |
| 58 | change | rig.Shoulder.R.turn_deg | 77 | 77 | 16.751 | 0.24116 | 15 |
| 59 | change | rig.Thigh.L.turn_deg | 52, 77 | 52 | 19.005 | 0.17214 | 15 |
| 60 | change | rig.Thigh.R.turn_deg | 52, 77 | 77 | 21.193 | 0.18623 | 15 |
| 61 | change | rig.Torso.turn_deg | 77 | 77 | 16.818 | 0.29286 | 15 |
| 62 | change | torso.waist.depth | 88–89 | 89 | 1.3239 | 1.1575 | 0.13239 |
| 63 | change | torso.waist.off_center | 53–55, 77–90, 102–104 | 89 | 0.13507 | 0.0091514 | 0.05 |
| 64 | change | upper.buckle.center_x | 85–121 | 103 | 0.27182 | 0.34298 | 0.04 |
| 65 | change | upper.buckle.center_y | 100–110 | 105 | 0.60364 | 0.64882 | 0.04 |
| 66 | change | upper.buckle.span_z | 75–123 | 99 | 0.13316 | 0.17305 | 0.02 |
| 67 | change | upper.collar.intersects.tunic | 60–76 | 60 | 1 | 0 | 0.5 |
| 68 | change | upper.cuff.L.intersects.strap.front | 77–93 | 77 | 1 | 0 | 0.5 |
| 69 | change | upper.eye.L.center_x | 66–67, 75–102, 144–145 | 93 | 0.61616 | 0.66748 | 0.04 |
| 70 | change | upper.eye.L.center_y | 128–132 | 130 | 0.82858 | 0.77063 | 0.04 |
| 71 | change | upper.eye.L.max_edge | 92–135 | 92 | 0.079579 | 0.046173 | 0.019895 |
| 72 | change | upper.eye.L.span_x | 92–135 | 92 | 0.59224 | 0.43039 | 0.071069 |
| 73 | change | upper.eye.L.span_y | 52–60, 89–131, 133–140 | 58 | 0.090658 | 0.50685 | 0.02 |
| 74 | step | upper.eye.L.span_y | 127–129, 131–134 | 128 | 3.5302e-08 | -0.19986 | 0.03555 |
| 75 | change | upper.eye.L.span_z | 92–135 | 135 | 0.29013 | 0.23484 | 0.034816 |
| 76 | change | upper.eye.R.center_x | 65–68, 84–103, 144–145 | 93 | -0.60369 | -0.51872 | 0.04 |
| 77 | change | upper.eye.R.center_y | 128–132 | 130 | 0.82852 | 0.77051 | 0.04 |
| 78 | change | upper.eye.R.max_edge | 92–135 | 92 | 0.079655 | 0.045418 | 0.019914 |
| 79 | change | upper.eye.R.span_x | 92–135 | 92 | 0.59203 | 0.43329 | 0.071043 |
| 80 | change | upper.eye.R.span_y | 52–60, 89–131, 133–140 | 139 | 0.093896 | 0.51305 | 0.02 |
| 81 | step | upper.eye.R.span_y | 127–129, 131–134 | 128 | -1.6647e-05 | -0.20138 | 0.035519 |
| 82 | change | upper.eye.R.span_z | 92–135 | 92 | 0.28933 | 0.2208 | 0.03472 |
| 83 | change | upper.satchel.intersects.tunic | 52–60, 76–118 | 52 | 1 | 0 | 0.5 |
| 84 | change | upper.scarf.high.center_z | 59–61, 64–70, 73–77, 79–85, 88–91, 94–100, 103–106, 109–115, 118–121, 125–129 | 97 | 0.25594 | 0.089221 | 0.04 |
| 85 | change | upper.scarf.high.intersects.hood | 95–101 | 95 | 1 | 0 | 0.5 |
| 86 | change | upper.scarf.high.span_x | 67, 81–84, 96–100, 111–114 | 98 | 0.24226 | 0.18488 | 0.029071 |
| 87 | change | upper.scarf.high.span_z | 59–63, 65–71, 74–78, 80–87, 89–92, 95–102, 104–108, 110–116, 119–122, 125–130 | 106 | 0.799 | 0.56917 | 0.09588 |
| 88 | change | upper.scarf.low.center_z | 61–63, 67–71, 76–79, 82–87, 91–93, 97–102, 106–109, 112–117 | 100 | 0.19661 | 0.079603 | 0.04 |
| 89 | change | upper.scarf.low.span_x | 78–79, 93–94, 108–109 | 108 | 0.1905 | 0.16102 | 0.02286 |
| 90 | change | upper.scarf.low.span_z | 62–64, 77–79, 83–86, 92–94, 98–101, 107–109, 114 | 78 | 0.55478 | 0.43907 | 0.066573 |
| 91 | change | upper.sheath.intersects.tunic | 61–65, 69–75 | 61 | 1 | 0 | 0.5 |
| 92 | change | upper.strap.front.center_x | 77–114 | 89 | 0.074817 | 0.1666 | 0.04 |
| 93 | change | upper.strap.front.center_y | 93–100 | 100 | 0.46259 | 0.52591 | 0.04 |
| 94 | change | upper.strap.front.center_z | 79–90, 102–104 | 89 | 0.56853 | 0.52303 | 0.04 |
| 95 | change | upper.strap.front.intersects.buckle | 93–100 | 93 | 0 | 1 | 0.5 |
| 96 | change | upper.strap.front.max_edge | 60–75, 77–90, 93–100, 102–105 | 63 | 0.070013 | 0.033535 | 0.017503 |
| 97 | change | upper.strap.front.span_y | 52–59, 77–91, 102–105 | 82 | 1.0376 | 1.2891 | 0.12451 |
| 98 | change | upper.strap.front.span_z | 53–58 | 54 | 1.0105 | 0.87461 | 0.12126 |
