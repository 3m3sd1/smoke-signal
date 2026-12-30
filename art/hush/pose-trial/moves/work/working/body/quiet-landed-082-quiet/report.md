# Whole-body comparison

Frames 83–182 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-082.blend

Candidate ..\..\route\quiet-landed-082-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 97–133 | 107 | 0.49765 | 0.30204 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 114–134 | 124 | 90.253 | 156.87 | 15 |
| 3 | change | arm.L.elbow_z | 89–129, 131–146, 148–154, 159–174 | 99 | 2.8176 | 2.1955 | 0.05 |
| 4 | change | arm.L.glove_length | 90–138 | 133 | 0.71287 | 0.79558 | 0.071287 |
| 5 | change | arm.L.knuckle_crown_radius | 90–137 | 116 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 97–133 | 109 | 0.149 | 6.0069e-08 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 99–112 | 112 | 0.26096 | 0.21853 | 0.041753 |
| 8 | change | arm.L.sleeve_80_fallback | 122–127 | 122 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 90–137 | 131 | 1.6222e-05 | 24.761 | 18 |
| 10 | change | arm.L.wrist_z | 89–128, 130–154, 158–175 | 99 | 3.1569 | 2.0098 | 0.05 |
| 11 | reversal | arm.L.wrist_z | 155–156 | 156 | 0.049619 | -0.0064543 | 0.05 |
| 12 | change | arm.R.elbow_z | 89–142, 144–148, 150–156, 159–170 | 133 | 2.3699 | 2.0376 | 0.05 |
| 13 | change | arm.R.wrist_z | 89–142, 144–148, 150–156, 158–172 | 133 | 2.1328 | 1.7774 | 0.05 |
| 14 | change | boot.L.sole.ground_z | 130–137, 144–149 | 134 | 0.37531 | 3.5029e-07 | 0.015 |
| 15 | change | boot.L.sole.top_z | 130–137, 144–149 | 134 | 0.45375 | 0.078443 | 0.015 |
| 16 | change | boot.R.sole.ground_z | 130–137, 144–149 | 134 | 0.37531 | 3.2155e-07 | 0.015 |
| 17 | change | boot.R.sole.top_z | 130–137, 144–149 | 134 | 0.45375 | 0.078444 | 0.015 |
| 18 | change | hips.hem.drop.back | 89–96, 114–129, 138–142, 151–153 | 127 | 0.42627 | 0.51139 | 0.04 |
| 19 | change | hips.hem.drop.front | 89–97, 113–143, 150–155 | 114 | 0.38312 | 0.52011 | 0.04 |
| 20 | change | hips.hem.drop.left | 89–96, 114–128, 139–142 | 94 | 0.37775 | 0.45242 | 0.04 |
| 21 | change | hips.hem.drop.left_back | 89–96, 114–129, 138–142 | 114 | 0.42392 | 0.50554 | 0.04 |
| 22 | change | hips.hem.drop.left_front | 89–97, 113–148, 150–154 | 114 | 0.31264 | 0.51013 | 0.04 |
| 23 | change | hips.hem.drop.right | 89–96, 114–129, 138–142, 151–153 | 127 | 0.33894 | 0.43858 | 0.04 |
| 24 | change | hips.hem.drop.right_back | 89–96, 114–129, 138–142, 151–154 | 127 | 0.40237 | 0.50309 | 0.04 |
| 25 | change | hips.hem.drop.right_front | 89–97, 114–156 | 127 | 0.27593 | 0.4828 | 0.04 |
| 26 | change | hips.hem.min_radius | 90–95, 114–128, 139–142 | 127 | 0.55414 | 0.65168 | 0.07758 |
| 27 | change | hips.hem.off_center | 89–97, 113–155 | 127 | 0.22595 | 0.034956 | 0.05 |
| 28 | change | hips.lining.depth | 90–95, 114–122, 125–128, 139–141 | 127 | 1.0817 | 1.2056 | 0.10817 |
| 29 | change | hips.lining.min_radius | 89–96, 114–129, 138–142, 151–153 | 127 | 0.46994 | 0.59557 | 0.065792 |
| 30 | change | hips.lining.off_center | 114–128, 139–142 | 141 | 0.075271 | 0.0057469 | 0.05 |
| 31 | change | hips.tunic.min_radius | 126–127, 139–141 | 127 | 0.5384 | 0.61695 | 0.075376 |
| 32 | change | hips.tunic.off_center | 89–97, 113–155 | 127 | 0.19928 | 0.022805 | 0.05 |
| 33 | change | leg.L.calf.min_radius | 89–96, 113–155 | 127 | 0.098478 | 0.27349 | 0.02 |
| 34 | change | leg.L.calf.off_center | 89–96, 114–143, 150–154 | 127 | 0.23972 | 0.080015 | 0.05 |
| 35 | change | leg.L.cuff_overlap | 118–121, 126–128, 139–140 | 127 | 0.32655 | 0.26122 | 0.04 |
| 36 | change | leg.L.knee.depth | 89–96, 123–124, 129–138, 142–143, 151 | 90 | 0.91777 | 0.79521 | 0.091777 |
| 37 | change | leg.L.knee.off_center | 89–96, 129–130, 138 | 90 | 0.1569 | 0.098301 | 0.05 |
| 38 | change | leg.L.thigh.depth | 114–122, 124–128, 139–141 | 139 | 0.83675 | 0.74415 | 0.083675 |
| 39 | change | leg.R.calf.min_radius | 89–96, 114–129, 138–142, 151–153 | 90 | 0.13079 | 0.26155 | 0.02 |
| 40 | change | leg.R.calf.off_center | 89–96, 114–129, 139–142 | 90 | 0.22408 | 0.088223 | 0.05 |
| 41 | change | leg.R.knee.depth | 139–142, 151–153 | 141 | 0.91877 | 0.8113 | 0.091877 |
| 42 | change | leg.R.knee.off_center | 140–142 | 141 | 0.15703 | 0.1059 | 0.05 |
| 43 | change | rig.Elbow.L.turn_deg | 97–99, 113–114, 138–139 | 114 | 77.748 | 0.23063 | 15 |
| 44 | change | rig.Elbow.R.turn_deg | 114 | 114 | 16.751 | 0.18486 | 15 |
| 45 | change | rig.Hand.L.turn_deg | 97–99, 113–114, 138–139 | 114 | 77.748 | 0.33287 | 15 |
| 46 | change | rig.Hand.R.turn_deg | 114 | 114 | 16.714 | 0.20106 | 15 |
| 47 | change | rig.Head.turn_deg | 97–98, 114, 139 | 114 | 29.348 | 0.2464 | 15 |
| 48 | change | rig.Hem.L.socket | 89–97, 113–155 | 127 | 0.29431 | 0.046782 | 0.05 |
| 49 | change | rig.Hem.R.socket | 89–97, 113–155 | 127 | 0.34946 | 0.06019 | 0.05 |
| 50 | change | rig.Neck.turn_deg | 114 | 114 | 16.8 | 0.1601 | 15 |
| 51 | change | rig.Pelvis.socket | 89–97, 113–155 | 127 | 0.34704 | 0.022804 | 0.05 |
| 52 | change | rig.Scarf.high.turn_deg | 114 | 114 | 16.818 | 0.20326 | 15 |
| 53 | change | rig.Scarf.low.turn_deg | 114 | 114 | 16.818 | 0.20326 | 15 |
| 54 | change | rig.Shin.L.turn_deg | 89, 97, 114 | 89 | 34.029 | 0.1924 | 15 |
| 55 | change | rig.Shin.R.turn_deg | 89, 97, 113–114 | 114 | 26.672 | 0.31084 | 15 |
| 56 | change | rig.Shoulder.L.socket | 97–133 | 109 | 0.149 | 6.0069e-08 | 0.05 |
| 57 | change | rig.Shoulder.L.turn_deg | 97–98, 113–114, 138 | 114 | 74.986 | 0.24758 | 15 |
| 58 | change | rig.Shoulder.R.turn_deg | 114 | 114 | 16.751 | 0.14999 | 15 |
| 59 | change | rig.Thigh.L.turn_deg | 89, 114 | 89 | 26.528 | 0.19153 | 15 |
| 60 | change | rig.Thigh.R.turn_deg | 89, 114 | 114 | 21.193 | 0.16136 | 15 |
| 61 | change | rig.Torso.turn_deg | 114 | 114 | 16.818 | 0.20326 | 15 |
| 62 | change | torso.waist.depth | 125–126 | 126 | 1.3239 | 1.1575 | 0.13239 |
| 63 | change | torso.waist.off_center | 114–127, 139–142 | 126 | 0.13507 | 0.0076785 | 0.05 |
| 64 | change | upper.buckle.center_x | 101–126 | 109 | 0.28711 | 0.34439 | 0.04 |
| 65 | change | upper.buckle.center_y | 105–114 | 109 | 0.60415 | 0.6489 | 0.04 |
| 66 | change | upper.buckle.span_z | 99–130 | 109 | 0.14034 | 0.17186 | 0.02 |
| 67 | change | upper.collar.intersects.tunic | 97–113 | 97 | 1 | 0 | 0.5 |
| 68 | change | upper.cuff.L.intersects.strap.front | 114–130 | 114 | 1 | 0 | 0.5 |
| 69 | change | upper.eye.L.center_x | 97–98, 106–107, 181–182 | 107 | 0.67015 | 0.62134 | 0.04 |
| 70 | change | upper.eye.L.center_y | 129–132 | 129 | 0.83143 | 0.77064 | 0.04 |
| 71 | reversal | upper.eye.L.center_y | 129 | 129 | 0.060625 | -0.0068239 | 0.04 |
| 72 | change | upper.eye.L.max_edge | 129–172 | 131 | 0.079551 | 0.046746 | 0.019888 |
| 73 | change | upper.eye.L.span_x | 129–172 | 131 | 0.59244 | 0.44788 | 0.071093 |
| 74 | change | upper.eye.L.span_y | 89–97, 126–131, 133–177 | 174 | 0.093357 | 0.50707 | 0.02 |
| 75 | step | upper.eye.L.span_y | 127–128, 131, 134 | 128 | 8.2016e-05 | -0.19986 | 0.02 |
| 76 | reversal | upper.eye.L.span_y | 129, 132–133 | 129 | 0.23256 | -0.10574 | 0.039105 |
| 77 | change | upper.eye.L.span_z | 129–172 | 144 | 0.28963 | 0.23254 | 0.034756 |
| 78 | change | upper.eye.R.center_x | 97–98, 104–108, 114–119, 132–152, 181–182 | 107 | -0.51313 | -0.58291 | 0.04 |
| 79 | change | upper.eye.R.center_y | 129–132 | 129 | 0.83139 | 0.77053 | 0.04 |
| 80 | reversal | upper.eye.R.center_y | 129 | 129 | 0.060677 | -0.006726 | 0.04 |
| 81 | change | upper.eye.R.max_edge | 129–172 | 131 | 0.079603 | 0.047271 | 0.019901 |
| 82 | change | upper.eye.R.span_x | 129–172 | 131 | 0.5923 | 0.45016 | 0.071076 |
| 83 | change | upper.eye.R.span_y | 89–97, 126–131, 133–177 | 90 | 0.094048 | 0.51259 | 0.02 |
| 84 | step | upper.eye.R.span_y | 127–128, 131, 134 | 128 | -8.7496e-05 | -0.20138 | 0.02 |
| 85 | reversal | upper.eye.R.span_y | 129, 132–133 | 129 | 0.232 | -0.10679 | 0.039068 |
| 86 | change | upper.eye.R.span_z | 129–172 | 148 | 0.28946 | 0.23778 | 0.034735 |
| 87 | change | upper.satchel.intersects.tunic | 89–97, 113–155 | 89 | 1 | 0 | 0.5 |
| 88 | change | upper.scarf.high.center_z | 96–98, 101–107, 110–114, 116–122, 125–128, 131–137, 140–143, 146–152, 155–158, 162–165 | 134 | 0.25594 | 0.094523 | 0.04 |
| 89 | change | upper.scarf.high.intersects.hood | 132–138 | 132 | 1 | 0 | 0.5 |
| 90 | change | upper.scarf.high.span_x | 104, 118–121, 133–137, 148–151 | 135 | 0.24226 | 0.1854 | 0.029071 |
| 91 | change | upper.scarf.high.span_z | 96–100, 102–108, 111–115, 117–124, 126–130, 132, 135–139, 141–145, 147–153, 156–159, 162–167 | 127 | 0.80642 | 0.58156 | 0.09677 |
| 92 | change | upper.scarf.low.center_z | 98–100, 104–108, 113–116, 119–124, 128–130, 134–140, 143–145, 149–154 | 137 | 0.19661 | 0.081351 | 0.04 |
| 93 | change | upper.scarf.low.span_x | 115–116, 130–131, 145–146 | 130 | 0.1879 | 0.15919 | 0.022548 |
| 94 | change | upper.scarf.low.span_z | 99–101, 114–116, 120–123, 129–131, 135–138, 144–146, 151 | 115 | 0.55477 | 0.43818 | 0.066573 |
| 95 | change | upper.sheath.intersects.tunic | 99–102, 106–112 | 99 | 1 | 0 | 0.5 |
| 96 | change | upper.strap.front.center_x | 105–112, 114–128, 139–141 | 114 | 0.083807 | 0.1746 | 0.04 |
| 97 | change | upper.strap.front.center_y | 101–117 | 110 | 0.47272 | 0.53017 | 0.04 |
| 98 | change | upper.strap.front.center_z | 114–122, 125–126, 139 | 126 | 0.56853 | 0.52584 | 0.04 |
| 99 | change | upper.strap.front.intersects.buckle | 130–137 | 130 | 0 | 1 | 0.5 |
| 100 | change | upper.strap.front.max_edge | 95, 97–112, 114–127, 130–137, 139–141 | 100 | 0.070041 | 0.032832 | 0.01751 |
| 101 | change | upper.strap.front.span_y | 89–96, 114–128, 139–148 | 141 | 1.0614 | 1.3168 | 0.12737 |
| 102 | change | upper.strap.front.span_z | 90, 103–112, 138–143, 150–154 | 141 | 0.98994 | 0.8332 | 0.11879 |
| 103 | change | upper.strap.rear.max_edge | 99–100 | 100 | 0.049516 | 0.032201 | 0.015 |
