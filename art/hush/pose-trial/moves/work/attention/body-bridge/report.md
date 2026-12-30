# Whole-body comparison

Frames 120–162 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\..\..\timing-03\bridge-context.blend

Candidate ..\bridge.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | upper.collar.intersects.tunic | 120–141 | 120 | 1 | 0 | 0.5 |
| 2 | shared risk | upper.collar.intersects.tunic | 142–162 | 142 | 1 | 1 | 0.5 |
| 3 | step | upper.collar.intersects.tunic | 142 | 142 | 0 | 1 | 0.5 |
| 4 | change | upper.eye.L.span_x | 131–135, 146–162 | 133 | 0.38489 | 0.43948 | 0.046186 |
| 5 | change | upper.eye.L.span_y | 120–162 | 120 | 0.24378 | 0.50707 | 0.029254 |
| 6 | step | upper.eye.L.span_y | 123–125, 128–131, 139–141, 143–145 | 140 | -0.098987 | -0.19728 | 0.10899 |
| 7 | change | upper.eye.L.span_z | 131–134, 146–162 | 134 | 0.2199 | 0.25001 | 0.026388 |
| 8 | change | upper.eye.R.span_x | 131–135, 146–162 | 132 | 0.38485 | 0.43929 | 0.046182 |
| 9 | change | upper.eye.R.span_y | 120–162 | 122 | 0.2449 | 0.50938 | 0.029388 |
| 10 | step | upper.eye.R.span_y | 123–125, 128–131, 139–141, 143–145 | 140 | -0.099075 | -0.19728 | 0.10907 |
| 11 | change | upper.eye.R.span_z | 131–134, 146–162 | 133 | 0.20396 | 0.23194 | 0.024475 |
| 12 | shared risk | upper.scarf.high.intersects.hood | 145–162 | 145 | 1 | 1 | 0.5 |
