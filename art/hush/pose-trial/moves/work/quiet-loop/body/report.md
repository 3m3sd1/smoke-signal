# Whole-body comparison

Frames 1–298 at 30 fps. 542 measurements per frame. Loop comparison True.

Reference ..\quiet-legacy-reference.blend

Candidate ..\Quiet-round.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | unverified | arm.L.armhole_elbow_span | 1–298 | 1 | unknown | 0.30228 | unknown |
| 2 | unverified | arm.L.cuff_sleeve_offset | 1–298 | 1 | unknown | 0.10178 | unknown |
| 3 | unverified | arm.L.sleeve_50_area | 1–298 | 1 | unknown | 0.21859 | unknown |
| 4 | unverified | arm.L.sleeve_50_aspect | 1–298 | 1 | unknown | 1.0149 | unknown |
| 5 | unverified | arm.L.sleeve_50_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 6 | unverified | arm.L.sleeve_50_width | 1–298 | 1 | unknown | 0.52429 | unknown |
| 7 | unverified | arm.L.sleeve_80_area | 1–298 | 1 | unknown | 0.19346 | unknown |
| 8 | unverified | arm.L.sleeve_80_aspect | 1–298 | 1 | unknown | 1.018 | unknown |
| 9 | unverified | arm.L.sleeve_80_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 10 | unverified | arm.L.sleeve_80_width | 1–298 | 1 | unknown | 0.49226 | unknown |
| 11 | unverified | arm.R.armhole_elbow_span | 1–298 | 1 | unknown | 0.2983 | unknown |
| 12 | unverified | arm.R.cuff_sleeve_offset | 1–298 | 1 | unknown | 0.10175 | unknown |
| 13 | unverified | arm.R.sleeve_50_area | 1–298 | 1 | unknown | 0.21767 | unknown |
| 14 | unverified | arm.R.sleeve_50_aspect | 1–298 | 1 | unknown | 1.0115 | unknown |
| 15 | unverified | arm.R.sleeve_50_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 16 | unverified | arm.R.sleeve_50_width | 1–298 | 1 | unknown | 0.52399 | unknown |
| 17 | unverified | arm.R.sleeve_80_area | 1–298 | 1 | unknown | 0.19232 | unknown |
| 18 | unverified | arm.R.sleeve_80_aspect | 1–298 | 1 | unknown | 1.0132 | unknown |
| 19 | unverified | arm.R.sleeve_80_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 20 | unverified | arm.R.sleeve_80_width | 1–298 | 1 | unknown | 0.49196 | unknown |
| 21 | change | upper.collar.intersects.tunic | 1–298 | 1 | 0 | 1 | 0.5 |
| 22 | new risk | upper.collar.intersects.tunic | 1–298 | 1 | 0 | 1 | 0.5 |
| 23 | change | upper.eye.L.span_y | 1–298 | 198 | 0.24378 | 0.50707 | 0.029254 |
| 24 | step | upper.eye.L.span_y | 37–38, 40–43, 127–129, 131–134, 243–245, 247–250 | 38 | -0.088363 | -0.20406 | 0.098363 |
| 25 | change | upper.eye.R.span_y | 1–298 | 262 | 0.24735 | 0.51393 | 0.029682 |
| 26 | step | upper.eye.R.span_y | 37–38, 40–43, 127–129, 131–134, 243–245, 247–250 | 38 | -0.090382 | -0.20791 | 0.10038 |
