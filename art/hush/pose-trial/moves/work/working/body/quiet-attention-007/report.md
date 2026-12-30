# Whole-body comparison

Frames 8–50 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-007-quiet.blend

Candidate ..\..\route\quiet-attention-007.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 29–50 | 37 | 0.30211 | 0.47807 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 37–38 | 37 | 0.0073524 | 0.0429 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 35–50 | 50 | 159.25 | 139.31 | 15 |
| 4 | change | arm.L.elbow_z | 28–50 | 50 | 2.0695 | 2.3427 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 30–50 | 40 | 5.9721e-08 | 0.14448 | 0.055 |
| 6 | change | arm.L.sleeve_50_area | 35–50 | 44 | 0.21896 | 0.25438 | 0.035034 |
| 7 | change | arm.L.wrist_z | 17–24, 27–50 | 50 | 1.8483 | 2.6276 | 0.05 |
| 8 | step | arm.L.wrist_z | 27–34 | 31 | 0.0010892 | 0.095365 | 0.05 |
| 9 | change | boot.L.sole.world_x | 15–30 | 26 | 0.79502 | 0.72883 | 0.015 |
| 10 | change | boot.L.sole.world_y | 19–28 | 26 | -0.13703 | -0.11424 | 0.015 |
| 11 | change | boot.R.sole.world_x | 15–30 | 26 | -0.8748 | -0.94099 | 0.015 |
| 12 | change | boot.R.sole.world_y | 19–28 | 26 | -0.13957 | -0.11678 | 0.015 |
| 13 | change | rig.Shoulder.L.socket | 30–50 | 40 | 5.9721e-08 | 0.14448 | 0.05 |
| 14 | change | upper.collar.intersects.tunic | 30–50 | 30 | 0 | 1 | 0.5 |
| 15 | new risk | upper.collar.intersects.tunic | 30–50 | 30 | 0 | 1 | 0.5 |
| 16 | step | upper.collar.intersects.tunic | 30 | 30 | 0 | 1 | 0.5 |
| 17 | change | upper.eye.L.center_y | 29, 37–40 | 38 | 0.77061 | 0.82555 | 0.04 |
| 18 | change | upper.eye.L.span_y | 11–17, 27–32, 37–42 | 38 | 0.092327 | 0.54857 | 0.02 |
| 19 | step | upper.eye.L.span_y | 11–13, 16–19, 27–28, 31–34 | 28 | -0.00023438 | -0.19728 | 0.060371 |
| 20 | reversal | upper.eye.L.span_y | 40–43 | 41 | 0.14184 | -0.0083664 | 0.035643 |
| 21 | change | upper.eye.L.span_z | 28 | 28 | 0.23627 | 0.26555 | 0.028352 |
| 22 | change | upper.eye.R.center_x | 15–20, 31–43 | 33 | -0.56649 | -0.61332 | 0.04 |
| 23 | change | upper.eye.R.center_y | 29, 37–40 | 38 | 0.77049 | 0.82555 | 0.04 |
| 24 | change | upper.eye.R.span_y | 11–17, 27–32, 37–42 | 38 | 0.093852 | 0.54857 | 0.02 |
| 25 | step | upper.eye.R.span_y | 11–13, 16–19, 27–28, 31–34 | 28 | 5.4584e-05 | -0.19728 | 0.061361 |
| 26 | reversal | upper.eye.R.span_y | 40–43 | 41 | 0.14393 | -0.0083664 | 0.036193 |
| 27 | change | upper.scarf.high.center_z | 12–17, 20–23, 26–32, 35–38, 42–44 | 29 | 0.097524 | 0.24734 | 0.04 |
| 28 | step | upper.scarf.high.center_z | 12–13, 17–19, 25–27, 32–35 | 33 | -0.00022382 | -0.051557 | 0.04 |
| 29 | change | upper.scarf.high.intersects.hood | 32–50 | 32 | 0 | 1 | 0.5 |
| 30 | new risk | upper.scarf.high.intersects.hood | 32–50 | 32 | 0 | 1 | 0.5 |
| 31 | step | upper.scarf.high.intersects.hood | 32 | 32 | 0 | 1 | 0.5 |
| 32 | change | upper.scarf.high.span_x | 13–16, 28–32 | 30 | 0.18583 | 0.23898 | 0.022299 |
| 33 | step | upper.scarf.high.span_x | 13, 28, 33 | 13 | -0.0001815 | 0.026715 | 0.022241 |
| 34 | change | upper.scarf.high.span_z | 12–18, 20–25, 27, 30–33, 35–40, 43–45 | 22 | 0.57236 | 0.80366 | 0.068683 |
| 35 | step | upper.scarf.high.span_z | 12, 19–21, 25–27, 34–36, 40–41 | 35 | 0.0015188 | 0.14423 | 0.068784 |
| 36 | change | upper.scarf.low.center_z | 14–19, 23–26, 29–34, 38–40 | 32 | 0.082893 | 0.19116 | 0.04 |
| 37 | step | upper.scarf.low.span_x | 24 | 24 | -0.00024637 | 0.023905 | 0.02 |
| 38 | change | upper.scarf.low.span_x | 25–26 | 26 | 0.16073 | 0.18889 | 0.02 |
| 39 | change | upper.scarf.low.span_z | 15–18, 24–26, 30–33, 39–40 | 25 | 0.43917 | 0.54478 | 0.0527 |
| 40 | step | upper.scarf.low.span_z | 24 | 24 | 5.4921e-05 | 0.056457 | 0.052699 |
