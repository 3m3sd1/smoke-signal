# Whole-body comparison

Frames 195–294 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-landed-194.blend

Candidate ..\..\route\quiet-landed-194-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 209–245 | 224 | 0.49765 | 0.30227 | 0.059718 |
| 2 | change | arm.L.elbow_angle_deg | 226–246 | 236 | 90.253 | 158.54 | 15 |
| 3 | change | arm.L.elbow_z | 201–241, 243–268 | 211 | 2.8145 | 2.1617 | 0.05 |
| 4 | change | arm.L.glove_length | 202–250 | 237 | 0.71287 | 0.7934 | 0.071287 |
| 5 | change | arm.L.knuckle_crown_radius | 202–249 | 221 | 0.18099 | 0.14676 | 0.027148 |
| 6 | change | arm.L.shoulder_offset | 209–245 | 220 | 0.149 | 1.1921e-07 | 0.055 |
| 7 | change | arm.L.sleeve_50_area | 210–224 | 211 | 0.26095 | 0.21823 | 0.041753 |
| 8 | change | arm.L.sleeve_80_fallback | 234–239 | 234 | 1 | 0 | 0.5 |
| 9 | change | arm.L.wrist_angle_deg | 202–249 | 238 | 8.7486e-06 | 24.055 | 18 |
| 10 | change | arm.L.wrist_z | 201–240, 242–270 | 211 | 3.1534 | 1.9659 | 0.05 |
| 11 | change | arm.R.elbow_z | 201–254, 256–261, 263–266 | 245 | 2.3699 | 2.0016 | 0.05 |
| 12 | change | arm.R.wrist_z | 201–249, 251–254, 256–261, 263–266 | 245 | 2.1328 | 1.7293 | 0.05 |
| 13 | change | boot.L.sole.ground_z | 242–249, 256–261 | 246 | 0.37531 | -2.4575e-07 | 0.015 |
| 14 | change | boot.L.sole.top_z | 242–249, 256–261 | 246 | 0.45375 | 0.078443 | 0.015 |
| 15 | change | boot.R.sole.ground_z | 242–249, 256–261 | 246 | 0.37531 | 2.0234e-07 | 0.015 |
| 16 | change | boot.R.sole.top_z | 242–249, 256–261 | 246 | 0.45375 | 0.078443 | 0.015 |
| 17 | change | hips.hem.drop.back | 201–208, 226–241, 250–254, 263–265 | 239 | 0.42627 | 0.51184 | 0.04 |
| 18 | change | hips.hem.drop.front | 201–209, 225–242, 244–255, 262–267 | 226 | 0.38312 | 0.52413 | 0.04 |
| 19 | change | hips.hem.drop.left | 202–208, 226–240, 251–254 | 226 | 0.36624 | 0.44302 | 0.04 |
| 20 | change | hips.hem.drop.left_back | 201–208, 226–241, 250–254 | 226 | 0.42392 | 0.50872 | 0.04 |
| 21 | change | hips.hem.drop.left_front | 201–209, 225–267 | 226 | 0.31264 | 0.5163 | 0.04 |
| 22 | change | hips.hem.drop.right | 201–208, 226–241, 250–254, 263–265 | 239 | 0.33894 | 0.43919 | 0.04 |
| 23 | change | hips.hem.drop.right_back | 201–208, 226–241, 250–254, 263–266 | 239 | 0.40237 | 0.50369 | 0.04 |
| 24 | change | hips.hem.drop.right_front | 201–209, 226–242, 245–267 | 239 | 0.27593 | 0.48226 | 0.04 |
| 25 | change | hips.hem.min_radius | 202–207, 226–240, 251–254 | 226 | 0.55605 | 0.65207 | 0.077847 |
| 26 | change | hips.hem.off_center | 201–209, 225–267 | 239 | 0.22595 | 0.040188 | 0.05 |
| 27 | change | hips.lining.depth | 203–207, 226–234, 237–240, 251–253 | 226 | 1.0859 | 1.2079 | 0.10859 |
| 28 | change | hips.lining.min_radius | 201–208, 226–241, 250–254, 263–265 | 239 | 0.46994 | 0.59235 | 0.065792 |
| 29 | change | hips.lining.off_center | 202–207, 226–240, 251–254 | 239 | 0.082074 | 0.014594 | 0.05 |
| 30 | change | hips.tunic.min_radius | 238–239, 253 | 239 | 0.5384 | 0.61615 | 0.075376 |
| 31 | change | hips.tunic.off_center | 201–209, 225–267 | 239 | 0.19928 | 0.023765 | 0.05 |
| 32 | change | leg.L.calf.min_radius | 201–208, 225–267 | 239 | 0.098478 | 0.27625 | 0.02 |
| 33 | change | leg.L.calf.off_center | 201–208, 226–255, 262–266 | 239 | 0.23972 | 0.078755 | 0.05 |
| 34 | change | leg.L.cuff_overlap | 230–233, 238–240, 251–252 | 239 | 0.32655 | 0.26122 | 0.04 |
| 35 | change | leg.L.knee.depth | 201–208, 235–236, 241–250, 254–255, 262–266 | 250 | 0.91747 | 0.80051 | 0.091747 |
| 36 | change | leg.L.knee.off_center | 201, 204–208, 241–242, 250, 254–255, 263–266 | 250 | 0.15674 | 0.10091 | 0.05 |
| 37 | change | leg.L.thigh.depth | 226–234, 236–240, 251–253 | 251 | 0.83675 | 0.74484 | 0.083675 |
| 38 | change | leg.R.calf.min_radius | 201–208, 226–241, 250–254 | 226 | 0.13792 | 0.26921 | 0.02 |
| 39 | change | leg.R.calf.off_center | 201–208, 226–241, 251–254 | 226 | 0.21564 | 0.084654 | 0.05 |
| 40 | change | leg.R.knee.depth | 201–203, 208 | 201 | 0.91907 | 0.8139 | 0.091907 |
| 41 | change | leg.R.knee.off_center | 201 | 201 | 0.15738 | 0.10709 | 0.05 |
| 42 | change | rig.Elbow.L.turn_deg | 209–211, 225–226, 250–251 | 226 | 77.748 | 0.22367 | 15 |
| 43 | change | rig.Elbow.R.turn_deg | 226 | 226 | 16.751 | 0.25865 | 15 |
| 44 | change | rig.Hand.L.turn_deg | 209–211, 225–226, 250–251 | 226 | 77.748 | 0.33087 | 15 |
| 45 | change | rig.Hand.R.turn_deg | 226 | 226 | 16.714 | 0.15752 | 15 |
| 46 | change | rig.Head.turn_deg | 209–210, 226, 251 | 226 | 29.348 | 0.31793 | 15 |
| 47 | change | rig.Hem.L.socket | 201–209, 225–267 | 226 | 0.30176 | 0.054822 | 0.05 |
| 48 | change | rig.Hem.R.socket | 201–209, 225–268 | 239 | 0.34946 | 0.058716 | 0.05 |
| 49 | change | rig.Neck.turn_deg | 226 | 226 | 16.8 | 0.30448 | 15 |
| 50 | change | rig.Pelvis.socket | 201–209, 225–267 | 239 | 0.34704 | 0.030284 | 0.05 |
| 51 | change | rig.Scarf.high.turn_deg | 226 | 226 | 16.818 | 0.27348 | 15 |
| 52 | change | rig.Scarf.low.turn_deg | 226 | 226 | 16.818 | 0.27349 | 15 |
| 53 | change | rig.Shin.L.turn_deg | 201, 209, 226 | 201 | 28.51 | 0.59776 | 15 |
| 54 | change | rig.Shin.R.turn_deg | 201, 225–226 | 201 | 27.645 | 0.6156 | 15 |
| 55 | change | rig.Shoulder.L.socket | 209–245 | 220 | 0.149 | 1.1921e-07 | 0.05 |
| 56 | change | rig.Shoulder.L.turn_deg | 209–210, 225–226, 250 | 226 | 74.986 | 0.088364 | 15 |
| 57 | change | rig.Shoulder.R.turn_deg | 226 | 226 | 16.751 | 0.27041 | 15 |
| 58 | change | rig.Thigh.L.turn_deg | 201, 226 | 201 | 21.364 | 0.45062 | 15 |
| 59 | change | rig.Thigh.R.turn_deg | 201, 226 | 201 | 21.898 | 0.32218 | 15 |
| 60 | change | rig.Torso.turn_deg | 226 | 226 | 16.818 | 0.27349 | 15 |
| 61 | change | torso.waist.depth | 238 | 238 | 1.3239 | 1.1606 | 0.13239 |
| 62 | change | torso.waist.off_center | 210–212, 226–239, 251–253 | 238 | 0.13507 | 0.012294 | 0.05 |
| 63 | change | upper.buckle.center_x | 234–257 | 246 | 0.27143 | 0.32871 | 0.04 |
| 64 | change | upper.buckle.span_z | 225–250, 267–268 | 238 | 0.13328 | 0.15672 | 0.02 |
| 65 | change | upper.collar.intersects.tunic | 209–225 | 209 | 1 | 0 | 0.5 |
| 66 | change | upper.cuff.L.intersects.strap.front | 226–242 | 226 | 1 | 0 | 0.5 |
| 67 | change | upper.eye.L.center_x | 201–220, 293–294 | 215 | 0.67002 | 0.57221 | 0.04 |
| 68 | change | upper.eye.L.center_y | 215, 243–248 | 246 | 0.82846 | 0.7706 | 0.04 |
| 69 | change | upper.eye.L.center_z | 215–219 | 215 | 1.1198 | 1.1634 | 0.04 |
| 70 | change | upper.eye.L.max_edge | 241–284 | 243 | 0.079551 | 0.045334 | 0.019888 |
| 71 | change | upper.eye.L.span_x | 241–284 | 242 | 0.59239 | 0.43511 | 0.071086 |
| 72 | change | upper.eye.L.span_y | 201–209, 238–247, 249–289 | 207 | 0.09181 | 0.50707 | 0.02 |
| 73 | step | upper.eye.L.span_y | 243–245, 247–250 | 244 | -0.014812 | -0.19891 | 0.039105 |
| 74 | change | upper.eye.L.span_z | 215–219, 241–284 | 261 | 0.28944 | 0.23012 | 0.034733 |
| 75 | change | upper.eye.R.center_x | 201–223, 226–230, 246–280, 293–294 | 218 | -0.51282 | -0.64157 | 0.04 |
| 76 | change | upper.eye.R.center_y | 215, 243–248 | 246 | 0.82843 | 0.77047 | 0.04 |
| 77 | change | upper.eye.R.center_z | 215–219 | 216 | 1.1669 | 1.1184 | 0.04 |
| 78 | change | upper.eye.R.max_edge | 241–284 | 243 | 0.079603 | 0.045769 | 0.019901 |
| 79 | change | upper.eye.R.span_x | 241–284 | 242 | 0.59222 | 0.43656 | 0.071066 |
| 80 | change | upper.eye.R.span_y | 201–209, 238–247, 249–289 | 286 | 0.09372 | 0.51197 | 0.02 |
| 81 | step | upper.eye.R.span_y | 243–245, 247–250 | 244 | -0.014779 | -0.20169 | 0.039079 |
| 82 | change | upper.eye.R.span_z | 214–219, 241–284 | 283 | 0.2896 | 0.23773 | 0.034753 |
| 83 | change | upper.satchel.intersects.tunic | 201–209, 225–267 | 201 | 1 | 0 | 0.5 |
| 84 | change | upper.scarf.high.center_z | 208–210, 213–219, 222–226, 228–234, 237–240, 243–249, 252–255, 258–264, 267–270, 274–278 | 246 | 0.25593 | 0.097584 | 0.04 |
| 85 | change | upper.scarf.high.intersects.hood | 244–250 | 244 | 1 | 0 | 0.5 |
| 86 | change | upper.scarf.high.span_x | 216, 230–233, 245–249, 260–263 | 247 | 0.24226 | 0.18546 | 0.029071 |
| 87 | change | upper.scarf.high.span_z | 208–212, 214–220, 223–227, 229–236, 238–242, 244, 247–251, 253–257, 259–265, 268–271, 274–279 | 255 | 0.799 | 0.56631 | 0.09588 |
| 88 | change | upper.scarf.low.center_z | 210–212, 216–221, 225–228, 231–236, 240–242, 246–251, 255–258, 261–266 | 249 | 0.19661 | 0.084842 | 0.04 |
| 89 | change | upper.scarf.low.span_x | 227–228, 242–243, 257–258 | 227 | 0.18878 | 0.15949 | 0.022654 |
| 90 | change | upper.scarf.low.span_z | 211–213, 226–228, 232–235, 241–243, 247–250, 256–258, 263 | 227 | 0.55476 | 0.43791 | 0.066572 |
| 91 | change | upper.sheath.intersects.tunic | 210–214, 218–224 | 210 | 1 | 0 | 0.5 |
| 92 | change | upper.strap.front.center_x | 226–240, 251–255 | 238 | 0.074814 | 0.16276 | 0.04 |
| 93 | change | upper.strap.front.center_y | 237–238, 241–249 | 245 | 0.46412 | 0.53132 | 0.04 |
| 94 | change | upper.strap.front.center_z | 237–238, 251–253 | 251 | 0.56607 | 0.52437 | 0.04 |
| 95 | change | upper.strap.front.intersects.buckle | 242–249 | 242 | 0 | 1 | 0.5 |
| 96 | change | upper.strap.front.max_edge | 209–224, 226–239, 242–249, 251–254 | 212 | 0.070032 | 0.033173 | 0.017508 |
| 97 | change | upper.strap.front.span_y | 201–208, 226–239, 251–254 | 205 | 1.0697 | 1.2917 | 0.12837 |
| 98 | change | upper.strap.front.span_z | 202–207, 253 | 202 | 1.0041 | 0.86214 | 0.12049 |
| 99 | change | upper.strap.rear.max_edge | 210–211 | 210 | 0.049822 | 0.032624 | 0.015 |
