# Landed torso and lower body

`lower.measure(scene, depsgraph)` reads the current evaluated pose. The 112 values use Blender world units. The two takes must share the Hush 22 rig, object naming, scale, floor, timing and planted-foot intent. In these files the unsuffixed boot and trouser are the right side of the character, and `.001` is the left.

## What the values mean

- Torso, pelvis, lining and trouser sections use rays from a posed bone outward to the first garment surface. Width and depth are opposing spans in the local plane. The minimum radius tests for local collapse. Off-center distance is the largest half-difference between opposite radii. A missed ray leaves the section unverified.
- The tunic continues into the sleeves. The ribs and chest therefore use front diagonals and front-to-back depth, excluding lateral sleeve rays. Moving the ray origin 0.01 units off the exact centerline avoids a front opening. At frame 180 the unshifted chest ray hit a surface 1.143 units away, while rays offset 0.001 and 0.01 units hit at 0.558 and 0.556. At frame 168 the unshifted ray missed entirely.
- The hem has a transverse section and eight drop measurements from the pelvis to the lowest tunic vertex in each sector. An unusually low sleeve could affect a drop. The hip checks also track the distance between thigh sockets, the pelvis-to-neck span and trouser reach above each thigh root.
- Upper, cuff and sole dimensions and centers use the posed ankle axes. Joint overlaps are signed projections along the ankle axis of height or the thigh axis at the hip. Positive overlap alone cannot prove physical contact. A negative boot overlap means the projected extents are separated.
- Sole bottom and top heights and horizontal bounding-box centers are deliberately in world space. The common comparison checks planted-foot displacement from the reference and abrupt changes over time. A deliberate step requires a compatible reference. A shared slow slide can pass.

The default change limits are diagnostic choices. Spans use 10% with a 0.015 floor and minimum radii use 14% with a 0.02 floor. Absolute thresholds are 0.05 for section asymmetry, 0.04 for joins, offsets and hem drop, and 0.015 for sole world coordinates. These probes can miss a fold between samples, a shared baseline fault or an intersection inside overlapping bounds. They do not judge silhouette, timing, weight or readability.

## Focused checks

Background Blender 4.3 compared `landed/production/Landed-from-Attention.blend` and `landed/updated/assisted/Landed-Recovered-174958.blend` at frames 1, 30, 60, 80, 110, 140, 168, 180, 200, 240, 280 and 298. No unavailable or over-limit values appeared in these samples, either with matched subdivision zero or with the saved viewport settings. Matched measurement averaged 7 ms per frame, excluding scene evaluation.

At recovered frame 168, nine independent in-memory perturbations triggered the intended checks. Each restoration returned to the original tolerance band.

| Perturbation | Measured change |
| --- | --- |
| Left sole slide | World X 0.795 to 0.884 |
| Right sole lowered | Floor height 0.000 to −0.100 |
| Right boot compressed | Upper height 0.585 to 0.351 |
| Left cuff raised | Trouser overlap 0.261 to 0.361 |
| Right trouser narrowed near knee | Knee width 0.693 to 0.416 |
| Left trouser lowered | Hip overlap 0.104 to 0.006 |
| Lining narrowed | Width 1.518 to 1.069 |
| Chest compressed | Depth 1.112 to 0.771 |
| Front hem lowered | Drop 0.520 to 0.630 |

Hiding the right sole from rendering made its metrics unavailable while the left remained measurable. No scene was saved. Use the common report for complete route coverage.
