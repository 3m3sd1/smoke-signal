# Whole-body comparison

Frames 1–298 at 30 fps. 542 measurements per frame. Loop comparison True.

Reference ..\working.blend

Candidate ..\grip-B2.blend

A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.

| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |
|---|---|---|---|---:|---:|---:|---:|
| 1 | change | arm.R.armhole_elbow_span | 252–253 | 253 | 0.48431 | 0.42168 | 0.058117 |
| 2 | step | arm.R.armhole_elbow_span | 254 | 254 | -0.0011111 | 0.078741 | 0.058117 |
| 3 | change | arm.R.cuff_glove_radial_offset | 12–18, 35, 60–68, 87–90, 183–184, 238–244, 249–252, 254–256 | 255 | 0.042192 | 0.11229 | 0.035 |
| 4 | step | arm.R.cuff_glove_radial_offset | 254, 256 | 256 | -0.002188 | -0.10972 | 0.035 |
| 5 | change | arm.R.elbow_angle_deg | 5–34, 82–85, 113–116, 121–133, 135–137, 158–170, 172–183, 188–204, 232–259, 272–287 | 247 | 172 | 102.35 | 15 |
| 6 | angular speed (deg/s) | arm.R.elbow_angle_deg | 254 | 254 | 94.151 | 739.21 | 450 |
| 7 | reversal | arm.R.elbow_angle_deg | 254 | 254 | -3.1384 | 24.64 | 15 |
| 8 | change | arm.R.elbow_z | 10–17, 23–34, 161–167, 173–182, 236–245, 248–253, 255 | 253 | 2.3657 | 2.1848 | 0.05 |
| 9 | reversal | arm.R.elbow_z | 248–249 | 248 | 0.0074301 | -0.094059 | 0.05 |
| 10 | step | arm.R.elbow_z | 254–256 | 254 | 0.0024352 | 0.21747 | 0.05 |
| 11 | change | arm.R.glove_width | 1–298 | 143 | 0.54205 | 0.60092 | 0.054205 |
| 12 | step | arm.R.sleeve_80_area | 10, 19 | 10 | -0.0023236 | -0.041039 | 0.030706 |
| 13 | change | arm.R.sleeve_80_aspect | 163–165 | 164 | 1.115 | 1.3361 | 0.2007 |
| 14 | step | arm.R.sleeve_80_aspect | 243 | 243 | -0.013854 | -0.24094 | 0.20195 |
| 15 | change | arm.R.sleeve_80_fallback | 10–18, 243–245 | 10 | 0 | 1 | 0.5 |
| 16 | step | arm.R.sleeve_80_fallback | 10, 19, 243, 246 | 10 | 0 | 1 | 0.5 |
| 17 | change | arm.R.wrist_angle_deg | 254–255 | 254 | 32.355 | 62.591 | 18 |
| 18 | step | arm.R.wrist_angle_deg | 254, 256 | 256 | -0.53988 | -36.525 | 18 |
| 19 | change | arm.R.wrist_z | 8–30, 58–78, 87–93, 100–116, 121–138, 145–149, 159–179, 188–205, 209–244, 262–264, 271–288, 295 | 240 | 2.4191 | 2.242 | 0.05 |
| 20 | reversal | arm.R.wrist_z | 289 | 289 | 0.0094187 | -0.041043 | 0.05 |
| 21 | change | rig.Elbow.R.turn_deg | 244, 248–249, 254, 256 | 254 | 1.8323 | 53.722 | 15 |
| 22 | angular speed (deg/s) | rig.Elbow.R.turn_deg | 244, 248–249, 254–256 | 254 | 54.97 | 1611.7 | 450 |
| 23 | step | rig.Elbow.R.turn_deg | 244, 248, 254–257 | 254 | 1.2123 | 43.633 | 15 |
| 24 | new risk | rig.Elbow.R.turn_deg | 254, 256 | 254 | 1.8323 | 53.722 | 35 |
| 25 | change | rig.Shoulder.R.turn_deg | 244, 248–249, 254–256 | 254 | 1.5304 | 45.544 | 15 |
| 26 | angular speed (deg/s) | rig.Shoulder.R.turn_deg | 244, 248–249, 254–256 | 254 | 45.913 | 1366.3 | 450 |
| 27 | step | rig.Shoulder.R.turn_deg | 248, 254–257 | 254 | 1.1386 | 38.587 | 15 |
| 28 | new risk | rig.Shoulder.R.turn_deg | 254, 256 | 254 | 1.5304 | 45.544 | 35 |
| 29 | shared risk | upper.collar.intersects.tunic | 1–298 | 1 | 1 | 1 | 0.5 |
