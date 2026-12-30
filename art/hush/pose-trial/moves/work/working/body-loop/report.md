# Whole-body comparison

Frames 1–298 at 30 fps. 542 measurements per frame. Loop comparison True.

Reference ..\working.blend

Candidate ..\grip-B4.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.R.armhole_elbow_span | 12–17 | 15 | 0.48926 | 0.42716 | 0.058712 |
| 2 | change | arm.R.cuff_glove_radial_offset | 23–26, 88, 173–175 | 25 | 0.045212 | 0.0024851 | 0.035 |
| 3 | change | arm.R.elbow_angle_deg | 8–17, 24–32, 40–44, 79–85, 112–116, 121–125, 128–138, 145–149, 161–165, 188–205, 235–259, 272–273, 276–288 | 247 | 172 | 131.98 | 15 |
| 4 | change | arm.R.elbow_z | 1–35, 48–80, 84–93, 140–144, 152–183, 207–261, 265–269, 289–294, 296–298 | 16 | 2.4815 | 2.3141 | 0.05 |
| 5 | change | arm.R.glove_width | 1–298 | 200 | 0.54205 | 0.60092 | 0.054205 |
| 6 | change | arm.R.wrist_z | 7–31, 58–79, 86–93, 100–116, 121–138, 145–149, 157–180, 189–205, 209–248, 262–264, 271–287, 291, 295 | 240 | 2.4191 | 2.2028 | 0.05 |
| 7 | reversal | arm.R.wrist_z | 288–289 | 289 | 0.0094187 | -0.042269 | 0.05 |
| 8 | shared risk | upper.collar.intersects.tunic | 1–298 | 1 | 1 | 1 | 0.5 |
