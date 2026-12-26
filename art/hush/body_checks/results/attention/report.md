# Whole-body comparison

Frames 1–298 at 30 fps. 538 measurements per frame. Loop comparison True.

Reference ..\..\..\landed\production\Landed-from-Attention.blend

Candidate ..\..\..\landed\updated\assisted\Landed-Recovered-174958.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 166–169, 172–203 | 198 | 1.4135 | 0.52517 | 0.16962 |
| 2 | change | arm.L.cuff_sleeve_offset | 202 | 202 | 0.08041 | 0.043189 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 165–170, 174–179, 188–189, 194–200 | 167 | 107.36 | 70.412 | 15 |
| 4 | step | arm.L.glove_depth | 177–178 | 177 | 3.7724e-07 | 0.060389 | 0.053876 |
| 5 | change | arm.L.glove_length | 167–196 | 176 | 0.80578 | 0.64933 | 0.080578 |
| 6 | step | arm.L.glove_surface_area | 177–178 | 177 | -1.2396e-06 | 0.23521 | 0.19121 |
| 7 | change | arm.L.glove_volume | 176, 178 | 176 | 0.1174 | 0.096682 | 0.018784 |
| 8 | step | arm.L.glove_volume | 177–178 | 177 | 1.7653e-07 | 0.031176 | 0.018784 |
| 9 | step | arm.L.glove_width | 177–178 | 177 | 3.686e-07 | 0.0625 | 0.054205 |
| 10 | change | arm.L.knuckle_crown_radius | 168–173, 177, 182–192 | 177 | 0.14676 | 0.18099 | 0.022014 |
| 11 | change | arm.L.shoulder_offset | 167–168, 171–205 | 199 | 1.259 | 0.21705 | 0.18885 |
| 12 | change | arm.L.sleeve_50_area | 167–204 | 182 | 0.13799 | 0.23672 | 0.022078 |
| 13 | change | arm.L.sleeve_50_aspect | 166–169, 174–181, 185–195 | 176 | 1.0871 | 1.5054 | 0.19567 |
| 14 | change | arm.L.sleeve_50_fallback | 174–181, 185–202 | 174 | 1 | 0 | 0.5 |
| 15 | reversal | arm.L.sleeve_50_fallback | 200 | 200 | -1 | 1 | 0.5 |
| 16 | change | arm.L.sleeve_50_width | 169–173, 182–184, 196–198, 200–202, 204 | 201 | 0.3501 | 0.46751 | 0.049014 |
| 17 | change | arm.L.sleeve_80_area | 164–165, 168–197, 202–204 | 184 | 0.13978 | 0.26233 | 0.022365 |
| 18 | step | arm.L.sleeve_80_area | 164, 168, 193 | 168 | 0.003789 | 0.081855 | 0.025416 |
| 19 | change | arm.L.sleeve_80_aspect | 164–167, 169–196, 198–199 | 193 | 1.0684 | 1.5376 | 0.19232 |
| 20 | change | arm.L.sleeve_80_fallback | 168–192 | 168 | 0 | 1 | 0.5 |
| 21 | step | arm.L.sleeve_80_fallback | 168, 193 | 168 | 0 | 1 | 0.5 |
| 22 | change | arm.L.sleeve_80_width | 164–166, 168, 170, 172–192, 203 | 165 | 0.43971 | 0.33793 | 0.061559 |
| 23 | step | arm.L.sleeve_80_width | 164 | 164 | -0.0012104 | -0.07284 | 0.062109 |
| 24 | reversal | arm.L.sleeve_80_width | 168 | 168 | -0.012843 | 0.097664 | 0.058606 |
| 25 | change | arm.L.thumb_tip_radius | 175–176, 178–179 | 176 | 0.06601 | 0.054855 | 0.0099015 |
| 26 | change | arm.L.wrist_angle_deg | 170–186 | 176 | 21.298 | 3.1762e-05 | 18 |
| 27 | change | rig.Elbow.L.turn_deg | 170–171 | 171 | 17.904 | 1.9078 | 15 |
| 28 | change | rig.Hand.L.length_ratio | 167–176, 178–196 | 176 | 1 | 0.895 | 0.025 |
| 29 | step | rig.Hand.L.length_ratio | 177–178 | 177 | 4.8432e-08 | 0.105 | 0.025 |
| 30 | change | rig.Hand.L.rest_scale_error | 167–176, 178–196 | 176 | 1.1921e-07 | 0.105 | 0.025 |
| 31 | new risk | rig.Hand.L.rest_scale_error | 173–176, 178–188 | 176 | 1.1921e-07 | 0.105 | 0.05 |
| 32 | step | rig.Hand.L.rest_scale_error | 177–178 | 177 | 0 | -0.105 | 0.025 |
| 33 | shared risk | rig.Shoulder.L.socket | 1–196, 256–298 | 167 | 0.68702 | 0.81698 | 0.344 |
| 34 | change | rig.Shoulder.L.socket | 165–168, 170–205 | 199 | 1.259 | 0.21705 | 0.05 |
| 35 | reversal | rig.Shoulder.L.socket | 169–170, 173–174, 195–198 | 170 | 0.091061 | -0.019316 | 0.05 |
| 36 | step | rig.Shoulder.L.socket | 193–194 | 194 | 0.0044629 | -0.064186 | 0.05 |
| 37 | change | upper.collar.intersects.tunic | 176–178 | 176 | 0 | 1 | 0.5 |
| 38 | new risk | upper.collar.intersects.tunic | 176–178 | 176 | 0 | 1 | 0.5 |
| 39 | step | upper.collar.intersects.tunic | 176, 179 | 176 | 0 | 1 | 0.5 |
| 40 | shared risk | upper.grip.intersects.hood | 181–247 | 181 | 1 | 1 | 0.5 |
| 41 | shared risk | upper.guard.intersects.hood | 182–189, 235–245 | 182 | 1 | 1 | 0.5 |
| 42 | shared risk | upper.scarf.high.intersects.hood | 1–81, 108–164, 256–298 | 1 | 1 | 1 | 0.5 |
| 43 | shared risk | upper.tip.intersects.hood | 185–188, 204–244 | 185 | 1 | 1 | 0.5 |
