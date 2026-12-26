# Raised glove · technical diagnostic

[Wave screen](screen.json) passes with no absolute wrist, cuff eccentricity, angular speed, acceleration or delayed-catch alerts. The [matched comparison](report.md) still has 12 findings. This is a private diagnostic with no visual or production approval.

I checked the prior Motion capture against its source, measurement revision and capture hash, reused it as [reference](reference.json), measured the saved [Wave candidate](candidate.json) in one background job and recalculated the comparison and screen. Both cover 1–298 once at 30 fps, 542 metrics each.

| Frame | Motion → Wave wrist bend | Motion → Wave glove offset |
|---|---|---|
| 1 | 49.30° → 12.96° | 0.0902 → 0.0135 |
| 29 | 50.63° → 12.96° | 0.0939 → 0.0135 |
| 132 | 47.87° → 12.96° | 0.0853 → 0.0135 |
| 264 | 41.52° → 23.87° | 0.0684 → 0.0141 |
| 298 | 49.24° → 12.96° | 0.0900 → 0.0135 |

The other arm's 45 arm and rig channels match exactly for all frames. All 542 measurements match exactly at 151–249. The only differences at 150 are the incoming turns from 149, left elbow 3.568° → 4.455° and hand change below 0.000001°. All measured pump poses at 150–189 therefore match. This does not independently compare the final images.

## Finding 4 · glove length

The [glove probe](../../arms.py) measures extreme coordinates along the posed hand axis. The wrist and cuff are attached to differently oriented bones. The [supplemental depth measurements](../../../arm-rebuild/fit6/pump172/settle/lower/wavedepth.log) and [measurement code](../../../arm-rebuild/fit6/pump172/settle/lower/wavedepth.py) isolate which end of this bounding interval moved. At the maximum difference, frame 36, the rear extremum is weighted entirely to Elbow.L and shifts forward by 0.09601. The tip stays at +0.657608 from the wrist. This explains the entire decrease in measured length. The same endpoint pattern appears at 1, 14, 26, 48 and 269.

| Frame 36 measurement | Motion left | Wave left | Wave right |
|---|---:|---:|---:|
| Wrist deflection | 44.859° | 5.406° | 19.164° |
| Glove length | 0.852817 | 0.756805 | 0.779805 |
| Glove width | 0.542050 | 0.542050 | 0.542049 |
| Glove depth | 0.538761 | 0.538761 | 0.538757 |
| Volume | 0.117315 | 0.117452 | 0.117425 |
| Surface area | 1.374202 | 1.365096 | 1.364981 |
| Knuckle patch radius | 0.146759 | 0.146759 | 0.146759 |
| Thumb patch radius | 0.066010 | 0.066010 | 0.066010 |
| Thumb to knuckles | 0.274481 | 0.274481 | 0.274479 |
| Cuff radial offset | 0.076708 | 0.022321 | 0.010602 |
| Cuff–glove axial overlap | 0.169864 | 0.169864 | 0.169864 |

At 36 the rear glove extremum moves from −0.195209 to −0.099198. The cuff projected onto that same hand axis spans [−0.316824, +0.239730] in Motion and [−0.217447, +0.091283] in Wave. The rear extremum remains inside both projected intervals. Cuff dimensions in its own axes remain 0.564 × 0.580 × 0.27650. Hand length ratio stays approximately 1, with scale error at most 0.0000001 at the displayed precision. The 11.26% length change accompanies +0.12% volume and −0.66% surface area changes.

The evidence supports changed projection of the forearm-weighted glove base under the cuff as the cause. There is no measured shortening of the wrist-to-tip reach, knuckle patch or thumb-to-knuckle span. Projected overlap cannot establish that the surfaces fully meet or that cloth never pokes through. Visual review remains necessary at 12–16, 21–27, 33–48 and 269 with adjacent frames.

## Remaining findings

Items 1–3 and 5–6 concern the intended cuff centering, elbow placement and wrist direction changes. Inspect palm presentation, elbow definition and apparent sword contact from the actual cameras. Items 7–12 are shared crossings at collar/tunic, grip/hood, guard/hood, left glove/tunic, upper scarf/hood and tip/hood. No new contact flags were added. Previous evidence for a different take cannot approve these surfaces. No full orbit was run.
