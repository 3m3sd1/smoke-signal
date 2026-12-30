# Whole-body comparison

Frames 61–115 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\reach-working-quiet-060.blend

Candidate ..\..\reach-working-attention-060.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 95–115 | 103 | 0.30206 | 0.47799 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 72–73 | 72 | 0.07121 | 0.015164 | 0.035 |
| 3 | step | arm.L.cuff_glove_radial_offset | 74 | 74 | 0.0010754 | 0.064638 | 0.035 |
| 4 | change | arm.L.elbow_angle_deg | 70–74, 101–115 | 71 | 128.48 | 153.81 | 15 |
| 5 | change | arm.L.elbow_z | 69–71, 73, 75–76, 94–115 | 103 | 2.1935 | 2.5017 | 0.05 |
| 6 | reversal | arm.L.elbow_z | 72–74 | 72 | 0.072991 | -0.052219 | 0.05 |
| 7 | step | arm.L.elbow_z | 77, 96–98 | 97 | 0.018711 | 0.063657 | 0.05 |
| 8 | reversal | arm.L.glove_length | 72 | 72 | 0.07845 | -0.022749 | 0.082999 |
| 9 | change | arm.L.shoulder_offset | 96–115 | 110 | 7.4506e-09 | 0.14448 | 0.055 |
| 10 | change | arm.L.sleeve_50_area | 104–115 | 115 | 0.2185 | 0.25432 | 0.03496 |
| 11 | change | arm.L.sleeve_80_area | 73 | 73 | 0.17613 | 0.21005 | 0.02818 |
| 12 | step | arm.L.sleeve_80_area | 74 | 74 | -3.8447e-05 | -0.03384 | 0.02818 |
| 13 | change | arm.L.sleeve_80_fallback | 73 | 73 | 1 | 0 | 0.5 |
| 14 | step | arm.L.sleeve_80_fallback | 74 | 74 | 0 | 1 | 0.5 |
| 15 | reversal | arm.L.wrist_angle_deg | 72 | 72 | 18.475 | -7.1369 | 18 |
| 16 | change | arm.L.wrist_angle_deg | 73 | 73 | 31.003 | 3.9006 | 18 |
| 17 | step | arm.L.wrist_angle_deg | 74 | 74 | 1.5021 | 30.786 | 18 |
| 18 | change | arm.L.wrist_z | 68–76, 93–115 | 103 | 2.0174 | 2.8286 | 0.05 |
| 19 | step | arm.L.wrist_z | 73–74, 77, 93–100 | 97 | 0.017083 | 0.13747 | 0.05 |
| 20 | change | arm.R.elbow_z | 67–72, 97–99 | 70 | 2.1754 | 2.2747 | 0.05 |
| 21 | reversal | arm.R.elbow_z | 96 | 96 | -0.017109 | 0.049445 | 0.05 |
| 22 | step | arm.R.elbow_z | 97 | 97 | 0.047947 | 0.086347 | 0.072947 |
| 23 | change | arm.R.sleeve_80_area | 98 | 98 | 0.17619 | 0.20685 | 0.028191 |
| 24 | step | arm.R.sleeve_80_area | 98 | 98 | 0.0001023 | 0.030687 | 0.028191 |
| 25 | reversal | arm.R.sleeve_80_area | 99 | 99 | 0.02336 | -0.0094424 | 0.031929 |
| 26 | change | arm.R.sleeve_80_fallback | 94, 98 | 94 | 0 | 1 | 0.5 |
| 27 | step | arm.R.sleeve_80_fallback | 94, 98 | 94 | 0 | 1 | 0.5 |
| 28 | change | arm.R.wrist_angle_deg | 64–66 | 65 | 25.877 | 3.1215 | 18 |
| 29 | reversal | arm.R.wrist_z | 63–64, 90 | 64 | -0.058647 | 0.046273 | 0.05 |
| 30 | change | arm.R.wrist_z | 64–72, 88, 95, 100–102 | 69 | 2.1862 | 2.4128 | 0.05 |
| 31 | step | arm.R.wrist_z | 71–73, 88 | 72 | -0.01944 | -0.10012 | 0.05 |
| 32 | change | boot.L.sole.ground_z | 96–99 | 97 | 0.078292 | 0.051274 | 0.015 |
| 33 | step | boot.L.sole.ground_z | 96–97 | 96 | -0.0050396 | -0.018339 | 0.015 |
| 34 | change | boot.L.sole.top_z | 96–99 | 97 | 0.15674 | 0.12972 | 0.015 |
| 35 | step | boot.L.sole.top_z | 96–97 | 96 | -0.0050397 | -0.018339 | 0.015 |
| 36 | change | boot.L.sole.world_x | 96–98 | 97 | 0.73533 | 0.76196 | 0.015 |
| 37 | step | boot.L.sole.world_x | 96 | 96 | 0.0063492 | 0.021556 | 0.015 |
| 38 | unverified | hips.hem.depth | 82–96 | 82 | unknown | unknown | unknown |
| 39 | change | hips.hem.drop.right_front | 69–74 | 71 | 0.38491 | 0.4549 | 0.04 |
| 40 | unverified | hips.hem.min_radius | 82–96 | 82 | unknown | unknown | unknown |
| 41 | change | hips.hem.off_center | 70 | 70 | 0.10185 | 0.051829 | 0.05 |
| 42 | unverified | hips.hem.off_center | 82–96 | 82 | unknown | unknown | unknown |
| 43 | unverified | hips.hem.width | 82–96 | 82 | unknown | unknown | unknown |
| 44 | change | leg.L.calf.min_radius | 70–74 | 72 | 0.18457 | 0.23424 | 0.02584 |
| 45 | step | leg.L.calf.min_radius | 74 | 74 | -0.01035 | -0.024226 | 0.02406 |
| 46 | change | leg.R.calf.min_radius | 97–100 | 99 | 0.14888 | 0.21417 | 0.020843 |
| 47 | step | leg.R.calf.min_radius | 97–99 | 99 | 0.042227 | 0.06493 | 0.052649 |
| 48 | change | leg.R.calf.off_center | 99 | 99 | 0.18763 | 0.13737 | 0.05 |
| 49 | change | leg.R.cuff_overlap | 97–98 | 98 | 0.32439 | 0.25941 | 0.04 |
| 50 | step | leg.R.cuff_overlap | 97–98 | 97 | -0.015085 | -0.044242 | 0.04 |
| 51 | change | rig.Elbow.L.turn_deg | 72, 74, 93–94, 96 | 93 | 0.29963 | 27.887 | 15 |
| 52 | new risk | rig.Elbow.L.turn_deg | 74 | 74 | 18.67 | 36.963 | 35 |
| 53 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 74–75, 84, 93–94, 96–99 | 74 | 560.09 | 1108.9 | 450 |
| 54 | reversal | rig.Elbow.L.turn_deg | 74 | 74 | -1.9838 | 25.249 | 15 |
| 55 | step | rig.Elbow.L.turn_deg | 75, 93 | 93 | -0.2341 | 19.392 | 15 |
| 56 | reversal | rig.Elbow.R.turn_deg | 91 | 91 | 5.5826 | -9.8832 | 15 |
| 57 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 96 | 96 | 333.93 | 456.45 | 450 |
| 58 | angular speed (deg/s) | rig.Hand.L.turn_deg | 75, 93–94, 96–100 | 93 | 8.7048 | 914.2 | 450 |
| 59 | reversal | rig.Hand.L.turn_deg | 75 | 75 | -5.6217 | 12.301 | 15 |
| 60 | change | rig.Hand.L.turn_deg | 93–94, 96–97 | 93 | 0.29016 | 30.473 | 15 |
| 61 | step | rig.Hand.L.turn_deg | 93 | 93 | -0.14601 | 21.735 | 15 |
| 62 | angular speed (deg/s) | rig.Hand.R.turn_deg | 97 | 97 | 336.01 | 494.42 | 450 |
| 63 | change | rig.Hem.R.socket | 69–74 | 71 | 0.21786 | 0.11457 | 0.05 |
| 64 | change | rig.Pelvis.socket | 71, 96–100 | 98 | 0.303 | 0.19472 | 0.05 |
| 65 | step | rig.Pelvis.socket | 96–97 | 96 | -0.017336 | -0.063906 | 0.05 |
| 66 | change | rig.Satchel.socket | 72–74, 96–99 | 97 | 0.51076 | 0.3832 | 0.05 |
| 67 | step | rig.Satchel.socket | 96–97 | 96 | -0.021713 | -0.081194 | 0.05 |
| 68 | reversal | rig.Satchel.socket | 100 | 100 | -0.05114 | 0.023416 | 0.05 |
| 69 | angular speed (deg/s) | rig.Shin.L.turn_deg | 84 | 84 | 558.77 | 558.77 | 450 |
| 70 | angular speed (deg/s) | rig.Shin.R.turn_deg | 83–84 | 83 | 529.91 | 529.91 | 450 |
| 71 | change | rig.Shoulder.L.socket | 96–115 | 110 | 7.4506e-09 | 0.14448 | 0.05 |
| 72 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 74, 82–84 | 74 | 533.66 | 770.75 | 450 |
| 73 | step | rig.Shoulder.L.turn_deg | 74 | 74 | -0.57302 | 15.879 | 15 |
| 74 | shared risk | upper.collar.intersects.tunic | 61–85 | 61 | 1 | 1 | 0.5 |
| 75 | change | upper.collar.intersects.tunic | 96–115 | 96 | 0 | 1 | 0.5 |
| 76 | new risk | upper.collar.intersects.tunic | 96–115 | 96 | 0 | 1 | 0.5 |
| 77 | step | upper.collar.intersects.tunic | 96 | 96 | 0 | 1 | 0.5 |
| 78 | change | upper.eye.L.center_x | 63–68, 93–94, 98–103 | 65 | 0.67249 | 0.61332 | 0.04 |
| 79 | change | upper.eye.L.center_y | 63–69, 95–104 | 67 | 0.74755 | 0.82498 | 0.04 |
| 80 | change | upper.eye.L.span_y | 68–72, 90–94, 96–100 | 92 | 0.50707 | 0.093597 | 0.060848 |
| 81 | step | upper.eye.L.span_y | 68–73, 90–94 | 94 | -3.0707e-07 | 0.1608 | 0.060848 |
| 82 | reversal | upper.eye.L.span_y | 95 | 95 | -0.0067396 | 0.15715 | 0.060848 |
| 83 | change | upper.eye.R.center_x | 63–71, 79, 93, 96–107 | 98 | -0.47298 | -0.61332 | 0.04 |
| 84 | step | upper.eye.R.center_x | 63 | 63 | 0.00023788 | -0.046198 | 0.04 |
| 85 | change | upper.eye.R.center_y | 63–69, 95–104 | 67 | 0.74677 | 0.82498 | 0.04 |
| 86 | change | upper.eye.R.span_y | 68–72, 90–94 | 70 | 0.51313 | 0.093377 | 0.061575 |
| 87 | step | upper.eye.R.span_y | 68–73, 90–95 | 94 | 0.0010585 | 0.16076 | 0.060993 |
| 88 | change | upper.grip.intersects.hood | 94–98 | 94 | 0 | 1 | 0.5 |
| 89 | new risk | upper.grip.intersects.hood | 94–98 | 94 | 0 | 1 | 0.5 |
| 90 | step | upper.grip.intersects.hood | 94, 99 | 94 | 0 | 1 | 0.5 |
| 91 | change | upper.guard.intersects.hood | 94–98 | 94 | 0 | 1 | 0.5 |
| 92 | new risk | upper.guard.intersects.hood | 94–98 | 94 | 0 | 1 | 0.5 |
| 93 | step | upper.guard.intersects.hood | 94, 99 | 94 | 0 | 1 | 0.5 |
| 94 | change | upper.satchel.intersects.tunic | 97 | 97 | 1 | 0 | 0.5 |
| 95 | step | upper.satchel.intersects.tunic | 97 | 97 | 0 | -1 | 0.5 |
| 96 | change | upper.scarf.high.intersects.hood | 64–70, 109–115 | 64 | 0 | 1 | 0.5 |
| 97 | new risk | upper.scarf.high.intersects.hood | 64–70, 109–115 | 64 | 0 | 1 | 0.5 |
| 98 | step | upper.scarf.high.intersects.hood | 64, 71, 109 | 64 | 0 | 1 | 0.5 |
| 99 | change | upper.strap.front.center_x | 67–70, 74, 95–97 | 97 | 0.067671 | 0.19137 | 0.04 |
| 100 | step | upper.strap.front.center_x | 71, 75, 80, 96 | 96 | 0.069005 | 0.10907 | 0.089005 |
| 101 | reversal | upper.strap.front.center_x | 74, 95, 98 | 98 | 0.096943 | -0.02469 | 0.04 |
| 102 | change | upper.strap.front.center_y | 67–71 | 69 | 0.60504 | 0.52121 | 0.04 |
| 103 | step | upper.strap.front.center_y | 71, 80 | 80 | 0.054606 | 0.084271 | 0.074606 |
| 104 | reversal | upper.strap.front.center_y | 74, 98 | 98 | 0.012396 | -0.040501 | 0.04 |
| 105 | change | upper.strap.front.intersects.strap.rear | 67–68, 71 | 67 | 0 | 1 | 0.5 |
| 106 | reversal | upper.strap.front.intersects.strap.rear | 68 | 68 | 1 | -1 | 0.5 |
| 107 | step | upper.strap.front.intersects.strap.rear | 69, 71–72 | 69 | 0 | 1 | 0.5 |
| 108 | change | upper.strap.front.max_edge | 67, 73, 75 | 75 | 0.072677 | 0.14588 | 0.018169 |
| 109 | step | upper.strap.front.max_edge | 68, 76, 98 | 76 | -0.006766 | -0.078849 | 0.018169 |
| 110 | reversal | upper.strap.front.max_edge | 75, 85–86, 96 | 75 | -0.063158 | 0.027026 | 0.033959 |
| 111 | step | upper.strap.front.span_z | 97 | 97 | 0.00060593 | 0.07729 | 0.076855 |
| 112 | change | upper.strap.front.span_z | 98 | 98 | 0.7052 | 0.80115 | 0.084624 |
| 113 | change | upper.strap.rear.center_x | 95–98 | 97 | -0.46 | -0.35 | 0.04 |
| 114 | step | upper.strap.rear.center_x | 95 | 95 | -0.0046577 | -0.042085 | 0.04 |
| 115 | reversal | upper.strap.rear.center_x | 97, 99 | 97 | -0.023286 | 0.13303 | 0.04 |
| 116 | reversal | upper.strap.rear.center_y | 97 | 97 | -0.0070431 | 0.040574 | 0.04 |
| 117 | change | upper.strap.rear.center_z | 97–98 | 97 | 0.011381 | -0.10298 | 0.04 |
| 118 | reversal | upper.strap.rear.center_z | 97, 99 | 97 | 0.04665 | -0.1076 | 0.04 |
| 119 | change | upper.strap.rear.max_edge | 104–105, 114 | 104 | 0.099856 | 0.047576 | 0.024964 |
| 120 | step | upper.strap.rear.max_edge | 104 | 104 | -0.0066851 | -0.051961 | 0.026635 |
| 121 | reversal | upper.strap.rear.max_edge | 114 | 114 | 0.0049138 | -0.010425 | 0.015 |
| 122 | change | upper.tip.intersects.hood | 94–98 | 94 | 0 | 1 | 0.5 |
| 123 | new risk | upper.tip.intersects.hood | 94–98 | 94 | 0 | 1 | 0.5 |
| 124 | step | upper.tip.intersects.hood | 94, 99 | 94 | 0 | 1 | 0.5 |
