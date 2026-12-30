# Whole-body comparison

Frames 83–125 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\route\quiet-attention-082-quiet.blend

Candidate ..\..\route\quiet-attention-082.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.L.armhole_elbow_span | 104–125 | 112 | 0.30206 | 0.47834 | 0.05 |
| 2 | change | arm.L.cuff_glove_radial_offset | 111–115 | 113 | 0.0077809 | 0.045764 | 0.035 |
| 3 | change | arm.L.elbow_angle_deg | 110–125 | 112 | 157.29 | 138.51 | 15 |
| 4 | change | arm.L.elbow_z | 103–125 | 125 | 2.158 | 2.4427 | 0.05 |
| 5 | change | arm.L.shoulder_offset | 105–125 | 125 | 5.9721e-08 | 0.14448 | 0.055 |
| 6 | change | arm.L.sleeve_50_area | 110–125 | 125 | 0.21847 | 0.25432 | 0.034955 |
| 7 | change | arm.L.wrist_z | 91–99, 102–125 | 125 | 1.9594 | 2.7444 | 0.05 |
| 8 | step | arm.L.wrist_z | 101–109 | 105 | -0.0019735 | 0.097698 | 0.05 |
| 9 | change | boot.L.sole.world_x | 90–105 | 101 | 0.79502 | 0.72883 | 0.015 |
| 10 | change | boot.L.sole.world_y | 94–103 | 101 | -0.13703 | -0.11424 | 0.015 |
| 11 | change | boot.R.sole.world_x | 90–105 | 101 | -0.8748 | -0.94099 | 0.015 |
| 12 | change | boot.R.sole.world_y | 94–103 | 101 | -0.13957 | -0.11678 | 0.015 |
| 13 | change | rig.Shoulder.L.socket | 105–125 | 125 | 5.9721e-08 | 0.14448 | 0.05 |
| 14 | change | upper.collar.intersects.tunic | 105–125 | 105 | 0 | 1 | 0.5 |
| 15 | new risk | upper.collar.intersects.tunic | 105–125 | 105 | 0 | 1 | 0.5 |
| 16 | step | upper.collar.intersects.tunic | 105 | 105 | 0 | 1 | 0.5 |
| 17 | change | upper.eye.L.center_x | 89–96 | 91 | 0.66803 | 0.61333 | 0.04 |
| 18 | change | upper.eye.L.center_y | 103–104 | 103 | 0.80448 | 0.75806 | 0.04 |
| 19 | change | upper.eye.L.span_y | 86–92, 102–107 | 105 | 0.50631 | 0.093377 | 0.060757 |
| 20 | step | upper.eye.L.span_y | 86–88, 91–94, 102–103, 106–109 | 103 | 0.00033904 | -0.19728 | 0.060681 |
| 21 | change | upper.eye.R.center_x | 88–98 | 91 | -0.51628 | -0.61332 | 0.04 |
| 22 | change | upper.eye.R.center_y | 103–104 | 103 | 0.80402 | 0.75807 | 0.04 |
| 23 | change | upper.eye.R.span_y | 86–92, 102–107 | 90 | 0.51259 | 0.093421 | 0.061511 |
| 24 | step | upper.eye.R.span_y | 86–88, 91–94, 102–103, 106–109 | 103 | -0.00012325 | -0.19728 | 0.061279 |
| 25 | change | upper.eye.R.span_z | 90 | 90 | 0.22078 | 0.24781 | 0.026493 |
| 26 | change | upper.scarf.high.center_z | 87–92, 95–98, 101–107, 110–113, 117–119 | 104 | 0.097504 | 0.24732 | 0.04 |
| 27 | step | upper.scarf.high.center_z | 87–88, 92–94, 100–102, 107–110 | 108 | -0.00056007 | -0.051893 | 0.04 |
| 28 | change | upper.scarf.high.intersects.hood | 109–125 | 109 | 0 | 1 | 0.5 |
| 29 | new risk | upper.scarf.high.intersects.hood | 109–125 | 109 | 0 | 1 | 0.5 |
| 30 | step | upper.scarf.high.intersects.hood | 109 | 109 | 0 | 1 | 0.5 |
| 31 | change | upper.scarf.high.span_x | 88–91, 103–106 | 90 | 0.18526 | 0.23647 | 0.022231 |
| 32 | step | upper.scarf.high.span_x | 88–89, 103 | 88 | 5.8142e-05 | 0.028092 | 0.022218 |
| 33 | change | upper.scarf.high.span_z | 87–93, 95–100, 102, 105–108, 110–115, 118–120 | 97 | 0.58727 | 0.82054 | 0.070473 |
| 34 | step | upper.scarf.high.span_z | 87, 94–96, 100–102, 109–111, 115–116 | 110 | 0.0016677 | 0.14442 | 0.068865 |
| 35 | change | upper.scarf.low.center_z | 89–94, 98–101, 104–109, 113–115 | 107 | 0.082646 | 0.19091 | 0.04 |
| 36 | step | upper.scarf.low.span_x | 99 | 99 | 0.00027678 | 0.022805 | 0.02 |
| 37 | change | upper.scarf.low.span_x | 100–101 | 100 | 0.16144 | 0.18716 | 0.02 |
| 38 | change | upper.scarf.low.span_z | 90–93, 99–101, 105–108, 114–115 | 100 | 0.43792 | 0.55051 | 0.052551 |
| 39 | step | upper.scarf.low.span_z | 99 | 99 | 0.00029302 | 0.055334 | 0.052511 |
