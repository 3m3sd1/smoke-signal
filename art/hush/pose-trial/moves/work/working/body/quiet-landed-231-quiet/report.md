# Whole-body comparison

Frames 232–331 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-231.blend

Candidate ..\..\route\quiet-landed-231-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 246–282 | 256 | 0.49765 | 0.30211 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 263–283 | 273 | 90.253 | 155.78 | 15 |
| 3 | change | arm.L.elbow_z | 238–278, 280–294, 298–303, 308–322 | 248 | 2.8142 | 2.1491 | 0.05 |
| 4 | change | arm.L.glove_length | 238–287 | 267 | 0.71287 | 0.79563 | 0.071287 |
| 5 | change | arm.L.knuckle_crown_radius | 239–286 | 269 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 246–282 | 258 | 0.149 | 6.0822e-08 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 248–261 | 261 | 0.26096 | 0.21861 | 0.041753 |
| 8 | change | arm.L.sleeve_80_fallback | 271–276 | 271 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 239–286 | 267 | 8.5803e-06 | 24.874 | 18 |
| 10 | change | arm.L.wrist_z | 238–277, 279–303, 307–323 | 248 | 3.1523 | 1.9414 | 0.05 |
| 11 | change | arm.R.elbow_z | 238–291, 293–297, 299–304, 312–318 | 282 | 2.3699 | 2.0491 | 0.05 |
| 12 | change | arm.R.wrist_z | 238–291, 293–297, 299–304, 310–320 | 282 | 2.1328 | 1.797 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 279–286, 293–298 | 283 | 0.37531 | 3.5029e-07 | 0.015 |
| 14 | change | boot.L.sole.top_z | 279–286, 293–298 | 283 | 0.45375 | 0.078443 | 0.015 |
| 15 | change | boot.R.sole.ground_z | 279–286, 293–298 | 283 | 0.37531 | 8.3136e-08 | 0.015 |
| 16 | change | boot.R.sole.top_z | 279–286, 293–298 | 283 | 0.45375 | 0.078443 | 0.015 |
| 17 | change | hips.hem.drop.back | 239–245, 263–278, 287–291, 301–302 | 276 | 0.42627 | 0.51615 | 0.04 |
| 18 | change | hips.hem.drop.front | 238–245, 262–292, 299–304 | 276 | 0.38405 | 0.5223 | 0.04 |
| 19 | change | hips.hem.drop.left | 238–245, 263–278, 288–291 | 270 | 0.37045 | 0.44413 | 0.04 |
| 20 | change | hips.hem.drop.left_back | 238–245, 263–278, 287–291 | 276 | 0.42777 | 0.51086 | 0.04 |
| 21 | change | hips.hem.drop.left_front | 238–246, 262–296, 299–303 | 276 | 0.31708 | 0.51513 | 0.04 |
| 22 | change | hips.hem.drop.right | 238–245, 263–278, 287–291, 300–302 | 276 | 0.33894 | 0.4448 | 0.04 |
| 23 | change | hips.hem.drop.right_back | 238–245, 263–278, 287–291, 300–302 | 276 | 0.40237 | 0.50934 | 0.04 |
| 24 | change | hips.hem.drop.right_front | 238–246, 262–305 | 276 | 0.27593 | 0.50782 | 0.04 |
| 25 | change | hips.hem.min_radius | 239–244, 263–278, 287–291 | 276 | 0.55414 | 0.66733 | 0.07758 |
| 26 | change | hips.hem.off_center | 238–246, 262–304 | 276 | 0.22595 | 0.017403 | 0.05 |
| 27 | change | hips.lining.depth | 263–277, 288–290 | 276 | 1.0817 | 1.2213 | 0.10817 |
| 28 | change | hips.lining.min_radius | 238–245, 263–279, 287–291, 300–302 | 276 | 0.46994 | 0.61 | 0.065792 |
| 29 | change | hips.lining.off_center | 239–244, 263–277, 288–291 | 276 | 0.082074 | 0.010161 | 0.05 |
| 30 | change | hips.tunic.min_radius | 263–277, 288–290 | 276 | 0.5384 | 0.62969 | 0.075376 |
| 31 | change | hips.tunic.off_center | 238–246, 262–304 | 276 | 0.19928 | 0.0094586 | 0.05 |
| 32 | change | leg.L.calf.min_radius | 238–245, 262–297, 299–304 | 276 | 0.098478 | 0.27626 | 0.02 |
| 33 | change | leg.L.calf.off_center | 238–245, 263–292, 299–303 | 276 | 0.23972 | 0.079516 | 0.05 |
| 34 | change | leg.L.cuff_overlap | 267–270, 275–277, 288–289 | 276 | 0.32655 | 0.26122 | 0.04 |
| 35 | change | leg.L.knee.depth | 238–245, 272–273, 278–284, 287, 291–292 | 245 | 0.91718 | 0.80059 | 0.091718 |
| 36 | change | leg.L.knee.off_center | 238–245, 278–279, 287 | 245 | 0.15682 | 0.10095 | 0.05 |
| 37 | change | leg.L.thigh.depth | 263–271, 273–277, 288–290 | 288 | 0.83675 | 0.74376 | 0.083675 |
| 38 | change | leg.R.calf.min_radius | 238–245, 263–278, 287–291, 300–302 | 239 | 0.13255 | 0.26349 | 0.02 |
| 39 | change | leg.R.calf.off_center | 238–245, 263–278, 288–291 | 239 | 0.22293 | 0.08723 | 0.05 |
| 40 | change | leg.R.knee.depth | 271–274, 277–278, 287–291, 300–302 | 290 | 0.91877 | 0.80718 | 0.091877 |
| 41 | change | leg.R.knee.off_center | 288–291 | 290 | 0.15703 | 0.10402 | 0.05 |
| 42 | change | rig.Elbow.L.turn_deg | 246–248, 262–263, 287–288 | 263 | 77.748 | 0.43018 | 15 |
| 43 | change | rig.Elbow.R.turn_deg | 263 | 263 | 16.751 | 0.24642 | 15 |
| 44 | change | rig.Hand.L.turn_deg | 246–248, 262–263, 287–288 | 263 | 77.748 | 0.49041 | 15 |
| 45 | change | rig.Hand.R.turn_deg | 263 | 263 | 16.714 | 0.20131 | 15 |
| 46 | change | rig.Head.turn_deg | 246–247, 263, 288 | 263 | 29.348 | 0.20475 | 15 |
| 47 | change | rig.Hem.L.socket | 238–246, 262–304 | 276 | 0.29431 | 0.032957 | 0.05 |
| 48 | change | rig.Hem.R.socket | 238–246, 262–304 | 276 | 0.34946 | 0.034517 | 0.05 |
| 49 | change | rig.Neck.turn_deg | 263 | 263 | 16.8 | 0.2781 | 15 |
| 50 | change | rig.Pelvis.socket | 238–246, 262–304 | 276 | 0.34704 | 0.013913 | 0.05 |
| 51 | change | rig.Scarf.high.turn_deg | 263 | 263 | 16.818 | 0.23793 | 15 |
| 52 | change | rig.Scarf.low.turn_deg | 263 | 263 | 16.818 | 0.23793 | 15 |
| 53 | change | rig.Shin.L.turn_deg | 238, 246, 263 | 238 | 30.408 | 0.23327 | 15 |
| 54 | change | rig.Shin.R.turn_deg | 238, 246, 262–263 | 263 | 26.672 | 0.27008 | 15 |
| 55 | change | rig.Shoulder.L.socket | 246–282 | 258 | 0.149 | 6.0822e-08 | 0.05 |
| 56 | change | rig.Shoulder.L.turn_deg | 246–247, 262–263, 287 | 263 | 74.986 | 0.18087 | 15 |
| 57 | change | rig.Shoulder.R.turn_deg | 263 | 263 | 16.751 | 0.2294 | 15 |
| 58 | change | rig.Thigh.L.turn_deg | 238, 263 | 238 | 24.553 | 0.19981 | 15 |
| 59 | change | rig.Thigh.R.turn_deg | 238, 263 | 263 | 21.193 | 0.28397 | 15 |
| 60 | change | rig.Torso.turn_deg | 263 | 263 | 16.818 | 0.23794 | 15 |
| 61 | change | torso.waist.depth | 274–275 | 275 | 1.3239 | 1.1572 | 0.13239 |
| 62 | change | torso.waist.off_center | 239–243, 263–276, 288–291 | 275 | 0.13507 | 0.0033088 | 0.05 |
| 63 | change | upper.buckle.span_z | 265–278 | 269 | 0.13355 | 0.15672 | 0.02 |
| 64 | change | upper.collar.intersects.tunic | 246–262 | 246 | 1 | 0 | 0.5 |
| 65 | change | upper.cuff.L.intersects.strap.front | 263–279 | 263 | 1 | 0 | 0.5 |
| 66 | change | upper.eye.L.center_x | 252–256, 330–331 | 330 | 0.66807 | 0.62562 | 0.04 |
| 67 | change | upper.eye.L.center_y | 247 | 247 | 0.8198 | 0.7747 | 0.04 |
| 68 | change | upper.eye.L.max_edge | 278–321 | 278 | 0.079579 | 0.044931 | 0.019895 |
| 69 | change | upper.eye.L.span_x | 278–321 | 278 | 0.59224 | 0.42685 | 0.071069 |
| 70 | change | upper.eye.L.span_y | 238–244, 247–249, 275–326 | 242 | 0.089965 | 0.50398 | 0.02 |
| 71 | step | upper.eye.L.span_y | 243–244, 248–249 | 244 | -0.00037431 | -0.19891 | 0.02 |
| 72 | reversal | upper.eye.L.span_y | 245, 250 | 245 | 0.0023341 | -0.10532 | 0.02 |
| 73 | change | upper.eye.L.span_z | 278–321 | 278 | 0.28933 | 0.23336 | 0.03472 |
| 74 | change | upper.eye.R.center_x | 277–287, 330–331 | 279 | -0.60369 | -0.55125 | 0.04 |
| 75 | change | upper.eye.R.center_y | 247 | 247 | 0.81931 | 0.77449 | 0.04 |
| 76 | change | upper.eye.R.max_edge | 278–321 | 278 | 0.079655 | 0.045995 | 0.019914 |
| 77 | change | upper.eye.R.span_x | 278–321 | 278 | 0.59203 | 0.43241 | 0.071043 |
| 78 | change | upper.eye.R.span_y | 238–244, 247–249, 275–326 | 277 | 0.093567 | 0.51315 | 0.02 |
| 79 | step | upper.eye.R.span_y | 243–245, 248–249 | 244 | 1.1206e-05 | -0.20169 | 0.02 |
| 80 | change | upper.eye.R.span_z | 278–321 | 321 | 0.2896 | 0.23794 | 0.034752 |
| 81 | change | upper.satchel.intersects.tunic | 238–246, 262–304 | 238 | 1 | 0 | 0.5 |
| 82 | change | upper.scarf.high.center_z | 245–247, 250–256, 259–262, 265–271, 274–277, 280–287, 289–292, 295–301, 304–307, 311–314 | 283 | 0.25593 | 0.085719 | 0.04 |
| 83 | change | upper.scarf.high.intersects.hood | 281–287 | 281 | 1 | 0 | 0.5 |
| 84 | change | upper.scarf.high.span_x | 253, 267–270, 282–286, 297–300 | 284 | 0.24226 | 0.18542 | 0.029071 |
| 85 | change | upper.scarf.high.span_z | 245–249, 251–257, 260–264, 266–272, 274–279, 281–288, 290–294, 296–302, 305–308, 311–316 | 276 | 0.80639 | 0.57645 | 0.096767 |
| 86 | change | upper.scarf.low.center_z | 247–250, 253–258, 262–265, 268–273, 277–279, 283–289, 292–295, 298–303 | 286 | 0.19661 | 0.07496 | 0.04 |
| 87 | change | upper.scarf.low.span_x | 264–265, 279–280, 294–295 | 294 | 0.19049 | 0.16085 | 0.022859 |
| 88 | change | upper.scarf.low.span_z | 248–250, 263–265, 269–272, 278–280, 284–287, 293–295, 300 | 264 | 0.55476 | 0.43748 | 0.066571 |
| 89 | change | upper.sheath.intersects.tunic | 248–251, 255–261 | 248 | 1 | 0 | 0.5 |
| 90 | change | upper.strap.front.center_x | 263–277, 288–290 | 275 | 0.074813 | 0.15851 | 0.04 |
| 91 | change | upper.strap.front.center_y | 248–260 | 254 | 0.47823 | 0.52191 | 0.04 |
| 92 | change | upper.strap.front.center_z | 263–277, 288–289 | 275 | 0.56853 | 0.51986 | 0.04 |
| 93 | change | upper.strap.front.intersects.buckle | 247–249, 279–286 | 247 | 0 | 1 | 0.5 |
| 94 | change | upper.strap.front.max_edge | 241–244, 246–261, 263–276, 279–286, 288–290 | 249 | 0.069946 | 0.032868 | 0.017486 |
| 95 | change | upper.strap.front.span_y | 238–244, 263–277, 288–292 | 275 | 1.0321 | 1.3044 | 0.12385 |
| 96 | change | upper.strap.front.span_z | 263–277, 287–291 | 289 | 0.98955 | 0.83778 | 0.11875 |
| 97 | change | upper.strap.rear.max_edge | 248–249 | 249 | 0.049527 | 0.031755 | 0.015 |
