# Whole-body comparison

Frames 1–298 at 30 fps. 542 measurements per frame. Loop comparison True.

Reference ..\working-legacy.blend

Candidate ..\working.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | unverified | arm.L.armhole_elbow_span | 1–298 | 1 | unknown | 0.44641 | unknown |
| 2 | unverified | arm.L.cuff_sleeve_offset | 1–298 | 1 | unknown | 0.10176 | unknown |
| 3 | unverified | arm.L.sleeve_50_area | 1–298 | 1 | unknown | 0.2625 | unknown |
| 4 | unverified | arm.L.sleeve_50_aspect | 1–298 | 1 | unknown | 1.0468 | unknown |
| 5 | unverified | arm.L.sleeve_50_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 6 | unverified | arm.L.sleeve_50_width | 1–298 | 1 | unknown | 0.56505 | unknown |
| 7 | unverified | arm.L.sleeve_80_area | 1–298 | 1 | unknown | 0.21114 | unknown |
| 8 | unverified | arm.L.sleeve_80_aspect | 1–298 | 1 | unknown | 1.0707 | unknown |
| 9 | unverified | arm.L.sleeve_80_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 10 | unverified | arm.L.sleeve_80_width | 1–298 | 1 | unknown | 0.50175 | unknown |
| 11 | unverified | arm.R.armhole_elbow_span | 1–298 | 1 | unknown | 0.48212 | unknown |
| 12 | change | arm.R.cuff_glove_radial_offset | 23–36, 85–93, 95–110, 162–165, 172–185, 234–242, 244–259 | 182 | 0.00063327 | 0.046891 | 0.035 |
| 13 | unverified | arm.R.cuff_sleeve_offset | 1–298 | 1 | unknown | 0.1019 | unknown |
| 14 | change | arm.R.elbow_angle_deg | 1–298 | 252 | 125.21 | 172 | 15 |
| 15 | change | arm.R.elbow_z | 25–33, 95–98, 174–182, 239–249 | 177 | 2.5061 | 2.4378 | 0.05 |
| 16 | change | arm.R.shoulder_offset | 1–298 | 30 | 0.2414 | 0.14604 | 0.055 |
| 17 | unverified | arm.R.sleeve_50_area | 1–298 | 1 | unknown | 0.2329 | unknown |
| 18 | unverified | arm.R.sleeve_50_aspect | 1–298 | 1 | unknown | 1.1835 | unknown |
| 19 | unverified | arm.R.sleeve_50_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 20 | unverified | arm.R.sleeve_50_width | 1–298 | 1 | unknown | 0.4978 | unknown |
| 21 | unverified | arm.R.sleeve_80_area | 1–298 | 1 | unknown | 0.1873 | unknown |
| 22 | unverified | arm.R.sleeve_80_aspect | 1–298 | 1 | unknown | 1.1322 | unknown |
| 23 | unverified | arm.R.sleeve_80_fallback | 1–298 | 1 | unknown | 0 | unknown |
| 24 | unverified | arm.R.sleeve_80_width | 1–298 | 1 | unknown | 0.48032 | unknown |
| 25 | change | rig.Shoulder.R.socket | 1–298 | 30 | 0.2414 | 0.14604 | 0.05 |
| 26 | shared risk | upper.collar.intersects.tunic | 1–298 | 1 | 1 | 1 | 0.5 |
| 27 | change | upper.eye.L.span_y | 1–298 | 212 | 0.17424 | 0.50479 | 0.020909 |
| 28 | step | upper.eye.L.span_y | 37–38, 40–43, 127–129, 131–134, 243–245, 247–250 | 38 | -0.057739 | -0.20561 | 0.067739 |
| 29 | change | upper.eye.R.span_y | 1–298 | 63 | 0.17632 | 0.51264 | 0.021158 |
| 30 | step | upper.eye.R.span_y | 37–38, 40–43, 127–129, 131–134, 243–245, 247–250 | 38 | -0.058062 | -0.20657 | 0.068062 |
