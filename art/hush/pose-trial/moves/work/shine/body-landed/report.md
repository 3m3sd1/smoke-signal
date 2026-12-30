# Whole-body comparison

Frames 105–235 at 30 fps. 542 measurements per frame. Loop comparison False.

Reference ..\..\landed-11.blend

Candidate ..\landed.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | angular speed (deg/s) | arm.L.elbow_angle_deg | 151 | 151 | 1347.8 | 1347.8 | 450 |
| 2 | shared risk | rig.Elbow.L.turn_deg | 134–135, 151 | 151 | 77.748 | 77.748 | 35 |
| 3 | angular speed (deg/s) | rig.Elbow.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 2332.5 | 2332.5 | 450 |
| 4 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 151 | 151 | 502.54 | 502.54 | 450 |
| 5 | shared risk | rig.Hand.L.turn_deg | 134–135, 151, 175–176 | 151 | 77.748 | 77.748 | 35 |
| 6 | angular speed (deg/s) | rig.Hand.L.turn_deg | 134–136, 150–151, 175–176 | 151 | 2332.5 | 2332.5 | 450 |
| 7 | angular speed (deg/s) | rig.Hand.R.turn_deg | 151 | 151 | 501.41 | 501.41 | 450 |
| 8 | angular speed (deg/s) | rig.Head.turn_deg | 134–135, 151, 176 | 151 | 880.45 | 880.45 | 450 |
| 9 | angular speed (deg/s) | rig.Neck.turn_deg | 151 | 151 | 504.01 | 504.01 | 450 |
| 10 | angular speed (deg/s) | rig.Scarf.high.turn_deg | 151 | 151 | 504.55 | 504.55 | 450 |
| 11 | angular speed (deg/s) | rig.Scarf.low.turn_deg | 151 | 151 | 504.55 | 504.55 | 450 |
| 12 | angular speed (deg/s) | rig.Shin.L.turn_deg | 126, 134, 151 | 126 | 919.42 | 919.42 | 450 |
| 13 | angular speed (deg/s) | rig.Shin.R.turn_deg | 126, 134, 150–151 | 151 | 800.16 | 800.16 | 450 |
| 14 | angular speed (deg/s) | rig.Shoulder.L.turn_deg | 134–135, 150–151, 175 | 151 | 2249.6 | 2249.6 | 450 |
| 15 | shared risk | rig.Shoulder.L.turn_deg | 135, 151 | 151 | 74.986 | 74.986 | 35 |
| 16 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 151 | 151 | 502.54 | 502.54 | 450 |
| 17 | angular speed (deg/s) | rig.Thigh.L.turn_deg | 126, 151 | 126 | 714 | 714 | 450 |
| 18 | angular speed (deg/s) | rig.Thigh.R.turn_deg | 126, 151 | 151 | 635.78 | 635.78 | 450 |
| 19 | angular speed (deg/s) | rig.Torso.turn_deg | 151 | 151 | 504.55 | 504.55 | 450 |
| 20 | shared risk | upper.collar.intersects.tunic | 134–150 | 134 | 1 | 1 | 0.5 |
| 21 | shared risk | upper.cuff.L.intersects.strap.front | 151–167 | 151 | 1 | 1 | 0.5 |
| 22 | shared risk | upper.scarf.high.intersects.hood | 169–175 | 169 | 1 | 1 | 0.5 |
