# Whole-body comparison

Frames 1–298 at 30 fps. 542 measurements per frame. Loop comparison True.

Reference ..\attention-legacy-reference.blend

Candidate ..\attention.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | unverified | arm.L.armhole_elbow_span | 1–298 | 1 | unknown | 0.4766 | unknown |
| 2 | change | arm.L.cuff_glove_radial_offset | 1–12, 15–23, 26–33, 59–76, 90–131, 159–202, 207–259, 297–298 | 244 | 0.00063236 | 0.041027 | 0.035 |
| 3 | unverified | arm.L.cuff_sleeve_offset | 1–298 | 1 | unknown | 0.10174 | unknown |
| 4 | change | arm.L.elbow_angle_deg | 1–13, 24–35, 46–88, 104–170, 180–298 | 165 | 114.81 | 139.31 | 15 |
| 5 | change | arm.L.elbow_z | 1–298 | 90 | 2.6723 | 2.4879 | 0.05 |
| 6 | change | arm.L.shoulder_offset | 1–298 | 94 | 0.77564 | 0.14448 | 0.11635 |
| 7 | unverified | arm.L.sleeve_50_area | 1–298 | 1 | unknown | 0.25432 | unknown |
| 8 | unverified | arm.L.sleeve_50_aspect | 1–298 | 1 | unknown | 1.0205 | unknown |
| 9 | unverified | arm.L.sleeve_50_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 10 | unverified | arm.L.sleeve_50_width | 1–298 | 1 | unknown | 0.56343 | unknown |
| 11 | unverified | arm.L.sleeve_80_area | 1–298 | 1 | unknown | 0.19597 | unknown |
| 12 | unverified | arm.L.sleeve_80_aspect | 1–298 | 1 | unknown | 1.0125 | unknown |
| 13 | unverified | arm.L.sleeve_80_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 14 | unverified | arm.L.sleeve_80_width | 1–298 | 1 | unknown | 0.49668 | unknown |
| 15 | change | arm.L.wrist_z | 1–298 | 89 | 2.992 | 2.7978 | 0.05 |
| 16 | unverified | arm.R.armhole_elbow_span | 1–298 | 1 | unknown | 0.2983 | unknown |
| 17 | unverified | arm.R.cuff_sleeve_offset | 1–298 | 1 | unknown | 0.10175 | unknown |
| 18 | unverified | arm.R.sleeve_50_area | 1–298 | 1 | unknown | 0.21767 | unknown |
| 19 | unverified | arm.R.sleeve_50_aspect | 1–298 | 1 | unknown | 1.0115 | unknown |
| 20 | unverified | arm.R.sleeve_50_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 21 | unverified | arm.R.sleeve_50_width | 1–298 | 1 | unknown | 0.52399 | unknown |
| 22 | unverified | arm.R.sleeve_80_area | 1–298 | 1 | unknown | 0.19232 | unknown |
| 23 | unverified | arm.R.sleeve_80_aspect | 1–298 | 1 | unknown | 1.0132 | unknown |
| 24 | unverified | arm.R.sleeve_80_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 25 | unverified | arm.R.sleeve_80_width | 1–298 | 1 | unknown | 0.49196 | unknown |
| 26 | change | rig.Shoulder.L.socket | 1–298 | 94 | 0.77564 | 0.14448 | 0.05 |
| 27 | shared risk | upper.collar.intersects.tunic | 1–298 | 1 | 1 | 1 | 0.5 |
| 28 | change | upper.eye.L.span_x | 1–36, 43–126, 134–242, 250–298 | 151 | 0.38489 | 0.43891 | 0.046187 |
| 29 | change | upper.eye.L.span_y | 1–298 | 76 | 0.35282 | 0.50866 | 0.042338 |
| 30 | step | upper.eye.L.span_y | 37–38, 40–42, 127–129, 131–133, 243–245, 247–249 | 38 | -0.14476 | -0.20688 | 0.15476 |
| 31 | change | upper.eye.L.span_z | 1–36, 43–126, 134–242, 250–298 | 1 | 0.20822 | 0.236 | 0.024986 |
| 32 | change | upper.eye.R.span_x | 1–36, 43–126, 134–242, 250–298 | 1 | 0.38489 | 0.43891 | 0.046187 |
| 33 | change | upper.eye.R.span_y | 1–298 | 76 | 0.35282 | 0.50866 | 0.042338 |
| 34 | step | upper.eye.R.span_y | 37–38, 40–42, 127–129, 131–133, 243–245, 247–249 | 38 | -0.14475 | -0.20688 | 0.15475 |
| 35 | change | upper.eye.R.span_z | 1–36, 43–126, 134–242, 250–298 | 2 | 0.20822 | 0.236 | 0.024987 |
| 36 | shared risk | upper.scarf.high.intersects.hood | 1–81, 108–191, 231–298 | 1 | 1 | 1 | 0.5 |
