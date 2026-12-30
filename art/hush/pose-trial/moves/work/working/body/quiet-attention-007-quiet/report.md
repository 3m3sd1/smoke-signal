# Whole-body comparison

Frames 8–50 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-007.blend

Candidate ..\..\route\quiet-attention-007-quiet.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 29–50 | 37 | 0.47807 | 0.30211 | 0.057368 |
| 2 | change | arm.L.cuff_glove_radial_offset | 37–38 | 37 | 0.0429 | 0.0073524 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 35–50 | 50 | 139.31 | 159.25 | 15 |
| 4 | change | arm.L.elbow_z | 28–50 | 50 | 2.3427 | 2.0695 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 30–50 | 40 | 0.14448 | 5.9721e-08 | 0.055 |
| 6 | change | arm.L.wrist_z | 17–24, 27–50 | 50 | 2.6276 | 1.8483 | 0.05 |
| 7 | change | boot.L.sole.world_x | 15–30 | 26 | 0.72883 | 0.79502 | 0.015 |
| 8 | change | boot.L.sole.world_y | 19–28 | 26 | -0.11424 | -0.13703 | 0.015 |
| 9 | change | boot.R.sole.world_x | 15–30 | 26 | -0.94099 | -0.8748 | 0.015 |
| 10 | change | boot.R.sole.world_y | 19–28 | 26 | -0.11678 | -0.13957 | 0.015 |
| 11 | change | rig.Shoulder.L.socket | 30–50 | 40 | 0.14448 | 5.9721e-08 | 0.05 |
| 12 | change | upper.collar.intersects.tunic | 30–50 | 30 | 1 | 0 | 0.5 |
| 13 | change | upper.eye.L.center_y | 29, 37–40 | 38 | 0.82555 | 0.77061 | 0.04 |
| 14 | change | upper.eye.L.span_y | 11–17, 27–32, 37–42 | 38 | 0.54857 | 0.092327 | 0.065829 |
| 15 | step | upper.eye.L.span_y | 37–38 | 37 | 6.4947e-08 | -0.20576 | 0.065829 |
| 16 | reversal | upper.eye.L.span_y | 40–43 | 42 | -0.0083861 | 0.14225 | 0.063215 |
| 17 | change | upper.eye.R.center_x | 15–20, 31–43 | 33 | -0.61332 | -0.56649 | 0.04 |
| 18 | change | upper.eye.R.center_y | 29, 37–40 | 38 | 0.82555 | 0.77049 | 0.04 |
| 19 | change | upper.eye.R.span_y | 11–17, 27–32, 37–42 | 30 | 0.093377 | 0.51145 | 0.02 |
| 20 | step | upper.eye.R.span_y | 37–38 | 37 | 6.6508e-08 | -0.20974 | 0.065829 |
| 21 | reversal | upper.eye.R.span_y | 40–43 | 42 | -0.0083861 | 0.14401 | 0.063215 |
| 22 | change | upper.scarf.high.center_z | 12–17, 20–23, 26–32, 35–38, 42–44 | 29 | 0.24734 | 0.097524 | 0.04 |
| 23 | change | upper.scarf.high.intersects.hood | 32–50 | 32 | 1 | 0 | 0.5 |
| 24 | change | upper.scarf.high.span_x | 14–16, 28–31 | 30 | 0.23898 | 0.18583 | 0.028678 |
| 25 | change | upper.scarf.high.span_z | 12–19, 21–25, 27–28, 30–34, 36–39, 42–45 | 22 | 0.80366 | 0.57236 | 0.096439 |
| 26 | change | upper.scarf.low.center_z | 14–19, 23–26, 29–34, 38–40 | 32 | 0.19116 | 0.082893 | 0.04 |
| 27 | change | upper.scarf.low.span_x | 25–26 | 26 | 0.18889 | 0.16073 | 0.022667 |
| 28 | change | upper.scarf.low.span_z | 15–18, 24–26, 30–33, 39–40 | 25 | 0.54478 | 0.43917 | 0.065373 |
