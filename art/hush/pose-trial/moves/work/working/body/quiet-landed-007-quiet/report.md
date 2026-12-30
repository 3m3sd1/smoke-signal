# Whole-body comparison

Frames 8–107 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-007.blend

Candidate ..\..\route\quiet-landed-007-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 22–58 | 36 | 0.49765 | 0.30211 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 39–59 | 49 | 90.253 | 159.32 | 15 |
| 3 | change | arm.L.elbow_z | 14–91 | 25 | 2.8046 | 2.0327 | 0.05 |
| 4 | change | arm.L.glove_length | 15–63 | 62 | 0.71287 | 0.79333 | 0.071287 |
| 5 | change | arm.L.knuckle_crown_radius | 15–62 | 18 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 22–58 | 34 | 0.149 | 5.9605e-08 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 24–37 | 24 | 0.26097 | 0.21882 | 0.041755 |
| 8 | change | arm.L.sleeve_80_fallback | 47–52 | 47 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 15–62 | 62 | 1.1861e-05 | 24.111 | 18 |
| 10 | change | arm.L.wrist_z | 13–20, 22–93 | 25 | 3.1412 | 1.7989 | 0.05 |
| 11 | change | arm.R.elbow_z | 14–54, 56–67, 69–74, 76–78, 82–94 | 59 | 2.3693 | 2.0515 | 0.05 |
| 12 | change | arm.R.wrist_z | 14–67, 69–74, 76–78, 81–95 | 25 | 1.5224 | 1.8646 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 55–62, 69–74 | 58 | 0.37531 | 2.9069e-07 | 0.015 |
| 14 | change | boot.L.sole.top_z | 55–62, 69–74 | 58 | 0.45375 | 0.078443 | 0.015 |
| 15 | change | boot.R.sole.ground_z | 55–62, 69–74 | 59 | 0.37531 | -3.937e-07 | 0.015 |
| 16 | change | boot.R.sole.top_z | 55–62, 69–74 | 59 | 0.45375 | 0.078443 | 0.015 |
| 17 | change | hips.hem.drop.back | 14–21, 39–54, 63–67 | 52 | 0.42627 | 0.5134 | 0.04 |
| 18 | change | hips.hem.drop.front | 14–22, 38–55, 63–68, 75–80 | 39 | 0.38312 | 0.51284 | 0.04 |
| 19 | change | hips.hem.drop.left | 14–21, 39–54, 64–67 | 39 | 0.36624 | 0.43812 | 0.04 |
| 20 | change | hips.hem.drop.left_back | 14–21, 39–54, 63–67 | 39 | 0.42392 | 0.50063 | 0.04 |
| 21 | change | hips.hem.drop.left_front | 14–21, 38–81 | 39 | 0.31264 | 0.48227 | 0.04 |
| 22 | change | hips.hem.drop.right | 14–21, 39–54, 63–67, 76–78 | 52 | 0.33894 | 0.44132 | 0.04 |
| 23 | change | hips.hem.drop.right_back | 14–21, 39–54, 63–67, 76–78 | 52 | 0.40237 | 0.50572 | 0.04 |
| 24 | change | hips.hem.drop.right_front | 14–22, 38–68, 75–80 | 52 | 0.27593 | 0.49402 | 0.04 |
| 25 | change | hips.hem.min_radius | 15–20, 39–53, 64–66 | 52 | 0.55414 | 0.65006 | 0.07758 |
| 26 | change | hips.hem.off_center | 14–22, 38–80 | 52 | 0.22595 | 0.040423 | 0.05 |
| 27 | change | hips.lining.depth | 39–47, 50–53, 66 | 52 | 1.0817 | 1.2009 | 0.10817 |
| 28 | change | hips.lining.min_radius | 14–21, 39–54, 63–67, 76–78 | 52 | 0.46994 | 0.59087 | 0.065792 |
| 29 | change | hips.lining.off_center | 15–20, 39–53, 64–67 | 52 | 0.082074 | 0.012089 | 0.05 |
| 30 | change | hips.tunic.min_radius | 15–20, 39–47, 50–53 | 52 | 0.5384 | 0.62148 | 0.075376 |
| 31 | change | hips.tunic.off_center | 14–22, 38–68, 74–80 | 52 | 0.19928 | 0.0282 | 0.05 |
| 32 | change | leg.L.calf.min_radius | 14–21, 39–80 | 52 | 0.098478 | 0.26095 | 0.02 |
| 33 | change | leg.L.calf.off_center | 14–21, 39–68, 75–79 | 52 | 0.23972 | 0.087164 | 0.05 |
| 34 | change | leg.L.cuff_overlap | 43–46, 51–53, 64–65 | 52 | 0.32655 | 0.26122 | 0.04 |
| 35 | change | leg.L.knee.depth | 68, 75–79 | 78 | 0.9117 | 0.80032 | 0.09117 |
| 36 | change | leg.L.knee.off_center | 76–78 | 78 | 0.15416 | 0.10082 | 0.05 |
| 37 | change | leg.L.thigh.depth | 39–53, 64–66 | 44 | 0.83636 | 0.74169 | 0.083636 |
| 38 | change | leg.R.calf.min_radius | 14–21, 39–54, 63–67 | 39 | 0.13792 | 0.27096 | 0.02 |
| 39 | change | leg.R.calf.off_center | 14–21, 39–54, 64–67 | 39 | 0.21564 | 0.081198 | 0.05 |
| 40 | change | leg.R.knee.depth | 14–21, 47–50, 53–54, 64–67 | 14 | 0.91704 | 0.8024 | 0.091704 |
| 41 | change | leg.R.knee.off_center | 14–17, 21 | 14 | 0.15644 | 0.10182 | 0.05 |
| 42 | change | rig.Elbow.L.turn_deg | 22–24, 38–39, 63–64 | 39 | 77.748 | 0.11568 | 15 |
| 43 | change | rig.Elbow.R.turn_deg | 39 | 39 | 16.751 | 0.11479 | 15 |
| 44 | change | rig.Hand.L.turn_deg | 22–24, 38–39, 63–64 | 39 | 77.748 | 0.11434 | 15 |
| 45 | change | rig.Hand.R.turn_deg | 39 | 39 | 16.714 | 0.12216 | 15 |
| 46 | change | rig.Head.turn_deg | 22–23, 39, 64 | 39 | 29.348 | 0.14094 | 15 |
| 47 | change | rig.Hem.L.socket | 14–22, 38–80 | 39 | 0.30176 | 0.067335 | 0.05 |
| 48 | change | rig.Hem.R.socket | 14–22, 38–80 | 52 | 0.34946 | 0.045926 | 0.05 |
| 49 | change | rig.Neck.turn_deg | 39 | 39 | 16.8 | 0.11029 | 15 |
| 50 | change | rig.Pelvis.socket | 14–22, 38–80 | 52 | 0.34704 | 0.036407 | 0.05 |
| 51 | change | rig.Scarf.high.turn_deg | 39 | 39 | 16.818 | 0.11808 | 15 |
| 52 | change | rig.Scarf.low.turn_deg | 39 | 39 | 16.818 | 0.11807 | 15 |
| 53 | change | rig.Shin.L.turn_deg | 14, 22, 39 | 39 | 27.302 | 0.11394 | 15 |
| 54 | change | rig.Shin.R.turn_deg | 14, 22, 38–39 | 14 | 29.827 | 0.30754 | 15 |
| 55 | change | rig.Shoulder.L.socket | 22–58 | 34 | 0.149 | 5.9605e-08 | 0.05 |
| 56 | change | rig.Shoulder.L.turn_deg | 22–23, 38–39, 63 | 39 | 74.986 | 0.10843 | 15 |
| 57 | change | rig.Shoulder.R.turn_deg | 39 | 39 | 16.751 | 0.11216 | 15 |
| 58 | change | rig.Thigh.L.turn_deg | 14, 39 | 14 | 19.095 | 0.18664 | 15 |
| 59 | change | rig.Thigh.R.turn_deg | 14, 39 | 14 | 23.279 | 0.21592 | 15 |
| 60 | change | rig.Torso.turn_deg | 39 | 39 | 16.818 | 0.11808 | 15 |
| 61 | change | torso.waist.depth | 51 | 51 | 1.3239 | 1.1587 | 0.13239 |
| 62 | change | torso.waist.off_center | 15–20, 39–52, 64–66 | 51 | 0.13507 | 0.0060507 | 0.05 |
| 63 | change | upper.buckle.span_z | 73–91 | 83 | 0.13858 | 0.16714 | 0.02 |
| 64 | change | upper.collar.intersects.tunic | 22–38 | 22 | 1 | 0 | 0.5 |
| 65 | change | upper.cuff.L.intersects.strap.front | 39–55 | 39 | 1 | 0 | 0.5 |
| 66 | change | upper.eye.L.center_x | 28–32, 69–100, 106–107 | 80 | 0.61697 | 0.66962 | 0.04 |
| 67 | change | upper.eye.L.center_y | 38–40 | 39 | 0.81981 | 0.77062 | 0.04 |
| 68 | change | upper.eye.L.max_edge | 54–97 | 54 | 0.079579 | 0.046043 | 0.019895 |
| 69 | change | upper.eye.L.span_x | 54–97 | 55 | 0.59239 | 0.43898 | 0.071086 |
| 70 | change | upper.eye.L.span_y | 14–22, 37–42, 51–102 | 51 | 0.093047 | 0.5066 | 0.02 |
| 71 | step | upper.eye.L.span_y | 37, 41–42 | 37 | 0.0010355 | -0.20576 | 0.061289 |
| 72 | reversal | upper.eye.L.span_y | 38, 43 | 38 | 0.02282 | -0.20406 | 0.064028 |
| 73 | change | upper.eye.L.span_z | 54–68, 78–97 | 66 | 0.28951 | 0.2378 | 0.034741 |
| 74 | change | upper.eye.R.center_x | 28–32, 69–101, 106–107 | 85 | -0.60229 | -0.51268 | 0.04 |
| 75 | change | upper.eye.R.center_y | 39–40 | 39 | 0.81862 | 0.7705 | 0.04 |
| 76 | change | upper.eye.R.max_edge | 54–97 | 54 | 0.079655 | 0.0461 | 0.019914 |
| 77 | change | upper.eye.R.span_x | 54–97 | 56 | 0.5923 | 0.43876 | 0.071076 |
| 78 | change | upper.eye.R.span_y | 14–22, 37–42, 51–102 | 39 | 0.5708 | 0.093845 | 0.068496 |
| 79 | step | upper.eye.R.span_y | 37, 41–42 | 37 | -0.00019833 | -0.20974 | 0.062814 |
| 80 | reversal | upper.eye.R.span_y | 38, 43 | 38 | 0.022368 | -0.20791 | 0.065474 |
| 81 | change | upper.eye.R.span_z | 54–98 | 70 | 0.28952 | 0.2192 | 0.034743 |
| 82 | change | upper.satchel.intersects.tunic | 14–22, 38–80 | 14 | 1 | 0 | 0.5 |
| 83 | change | upper.scarf.high.center_z | 21–23, 26–32, 35–39, 41–47, 50–53, 56–62, 65–68, 71–77, 80–83, 87–91 | 59 | 0.25594 | 0.093977 | 0.04 |
| 84 | change | upper.scarf.high.intersects.hood | 57–63 | 57 | 1 | 0 | 0.5 |
| 85 | change | upper.scarf.high.span_x | 29, 43–46, 58–62, 73–76 | 60 | 0.24226 | 0.18564 | 0.029071 |
| 86 | change | upper.scarf.high.span_z | 21–25, 27–33, 36–40, 42–49, 51–55, 57, 60–64, 66–70, 72–78, 81–84, 87–93 | 52 | 0.80642 | 0.57893 | 0.096771 |
| 87 | change | upper.scarf.low.center_z | 23–25, 29–33, 38–41, 44–49, 53–55, 59–65, 68–71, 74–79, 91 | 62 | 0.19661 | 0.079956 | 0.04 |
| 88 | change | upper.scarf.low.span_x | 40–41, 55–56, 70–71 | 70 | 0.1905 | 0.16127 | 0.02286 |
| 89 | change | upper.scarf.low.span_z | 24–26, 39–41, 45–48, 54–56, 60–63, 69–71, 76 | 40 | 0.55478 | 0.43801 | 0.066573 |
| 90 | change | upper.sheath.intersects.tunic | 23–27, 31–37 | 23 | 1 | 0 | 0.5 |
| 91 | change | upper.strap.front.center_x | 39–52, 64–67 | 51 | 0.074817 | 0.13819 | 0.04 |
| 92 | change | upper.strap.front.center_y | 21 | 21 | 0.52068 | 0.4796 | 0.04 |
| 93 | change | upper.strap.front.intersects.buckle | 23–25, 55–62 | 23 | 0 | 1 | 0.5 |
| 94 | change | upper.strap.front.max_edge | 22–37, 39–52, 55–62, 64–66 | 25 | 0.069955 | 0.033919 | 0.017489 |
| 95 | change | upper.strap.front.span_y | 14–21, 39–53, 64–68 | 40 | 1.0386 | 1.3236 | 0.12463 |
| 96 | change | upper.strap.front.span_z | 15–21, 39–52 | 39 | 0.98882 | 0.83546 | 0.11866 |
| 97 | change | upper.strap.rear.span_y | 21 | 21 | 1.0283 | 1.1576 | 0.1234 |
