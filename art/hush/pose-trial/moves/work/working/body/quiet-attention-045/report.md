# Whole-body comparison

Frames 46–88 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-045-quiet.blend

Candidate ..\..\route\quiet-attention-045.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 67–88 | 75 | 0.30221 | 0.47841 | 0.05 |
| 2 | change | arm.L.elbow_angle_deg | 73–88 | 75 | 156.2 | 137.84 | 15 |
| 3 | change | arm.L.elbow_z | 66–88 | 88 | 2.1924 | 2.4852 | 0.05 |
| 4 | change | arm.L.shoulder_offset | 68–88 | 81 | 1.1176e-08 | 0.14448 | 0.055 |
| 5 | change | arm.L.sleeve_50_area | 72–88 | 83 | 0.21823 | 0.2543 | 0.034917 |
| 6 | change | arm.L.wrist_z | 54–62, 65–88 | 88 | 2.0116 | 2.796 | 0.05 |
| 7 | step | arm.L.wrist_z | 64–73 | 68 | 0.0051392 | 0.10472 | 0.05 |
| 8 | change | boot.L.sole.world_x | 53–68 | 64 | 0.79502 | 0.72883 | 0.015 |
| 9 | change | boot.L.sole.world_y | 57–66 | 64 | -0.13703 | -0.11424 | 0.015 |
| 10 | change | boot.R.sole.world_x | 53–68 | 64 | -0.8748 | -0.94099 | 0.015 |
| 11 | change | boot.R.sole.world_y | 57–66 | 64 | -0.13957 | -0.11678 | 0.015 |
| 12 | change | rig.Shoulder.L.socket | 68–88 | 81 | 1.1176e-08 | 0.14448 | 0.05 |
| 13 | change | upper.collar.intersects.tunic | 68–88 | 68 | 0 | 1 | 0.5 |
| 14 | new risk | upper.collar.intersects.tunic | 68–88 | 68 | 0 | 1 | 0.5 |
| 15 | step | upper.collar.intersects.tunic | 68 | 68 | 0 | 1 | 0.5 |
| 16 | change | upper.eye.L.center_x | 69–88 | 81 | 0.66962 | 0.61332 | 0.04 |
| 17 | change | upper.eye.L.center_y | 67 | 67 | 0.79841 | 0.75625 | 0.04 |
| 18 | change | upper.eye.L.span_y | 49–55, 65–70 | 68 | 0.50675 | 0.093377 | 0.06081 |
| 19 | step | upper.eye.L.span_y | 49–51, 54–57, 65–66, 69–72 | 66 | 5.0497e-06 | -0.19728 | 0.060798 |
| 20 | change | upper.eye.R.center_x | 68–88 | 83 | -0.51245 | -0.61332 | 0.04 |
| 21 | change | upper.eye.R.center_y | 67 | 67 | 0.79802 | 0.75626 | 0.04 |
| 22 | change | upper.eye.R.span_y | 49–55, 65–70 | 67 | 0.51001 | 0.09338 | 0.061202 |
| 23 | step | upper.eye.R.span_y | 49–51, 54–57, 65–66, 69–72 | 66 | -3.7712e-06 | -0.19728 | 0.061206 |
| 24 | change | upper.scarf.high.center_z | 50–55, 58–61, 64–70, 73–76, 80–82 | 67 | 0.093952 | 0.24377 | 0.04 |
| 25 | step | upper.scarf.high.center_z | 50–51, 55–58, 63–65, 70–72 | 56 | 2.5717e-05 | -0.051192 | 0.04 |
| 26 | change | upper.scarf.high.intersects.hood | 69–84 | 69 | 0 | 1 | 0.5 |
| 27 | new risk | upper.scarf.high.intersects.hood | 69–84 | 69 | 0 | 1 | 0.5 |
| 28 | step | upper.scarf.high.intersects.hood | 69, 85 | 69 | 0 | 1 | 0.5 |
| 29 | change | upper.scarf.high.span_x | 51–54, 66–69 | 68 | 0.18536 | 0.23658 | 0.022243 |
| 30 | step | upper.scarf.high.span_x | 51–52, 66 | 51 | 6.4064e-05 | 0.027977 | 0.022216 |
| 31 | change | upper.scarf.high.span_z | 50–56, 58–63, 65–71, 73–78, 81–83 | 60 | 0.57825 | 0.81028 | 0.06939 |
| 32 | step | upper.scarf.high.span_z | 50, 57–59, 63–65, 72–74, 78–79 | 73 | -0.00034048 | 0.1419 | 0.068061 |
| 33 | change | upper.scarf.low.center_z | 52–57, 61–64, 67–72, 76–78 | 70 | 0.082966 | 0.19123 | 0.04 |
| 34 | step | upper.scarf.low.span_x | 62 | 62 | 0.00011938 | 0.023883 | 0.02 |
| 35 | change | upper.scarf.low.span_x | 63–64 | 63 | 0.16046 | 0.18931 | 0.02 |
| 36 | change | upper.scarf.low.span_z | 53–56, 62–65, 68–71, 77–78 | 63 | 0.43795 | 0.55017 | 0.052554 |
| 37 | step | upper.scarf.low.span_z | 62 | 62 | -0.00010436 | 0.057315 | 0.05258 |
