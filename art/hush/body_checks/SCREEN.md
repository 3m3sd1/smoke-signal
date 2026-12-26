# Absolute technical screen before rendering

Run this check on an existing saved body capture before scheduling media. It reads the candidate independently of any reference and does not open Blender. It inspects both arms on the first frame, holds and final frame as well as motion. All findings are collected in one local pass so an early wrist problem cannot hide the cuff issue. A blocked result stops the normal render path immediately.

From the repository root, use a new output filename each time.

```powershell
python -B art/hush/body_checks/screen.py path/to/candidate.json --candidate path/to/candidate.blend --out path/to/screen.json
if ($LASTEXITCODE -ne 0) { throw 'Technical screen did not pass. Inspect the output before continuing.' }
```

Use the raw JSON with source and SHA-256 emitted by [run.py](run.py). The input must match the full current profile and cover every integer frame of the declared route. A single saved capture suffices. The candidate path must resolve to its recorded source. If a sibling body report exists for candidate.json or reference.json, its capture hash and checker revision must also match. Without that companion the input relies on provenance from the capture producer. The screen cannot independently derive scene timing from Blender bytes. The caller must match start, end, loop and fps against the requested route.

## Contract

- Exit 0 produces status `pass` with no findings. Exit 1 produces `blocked` with all findings sorted by frame. Exit 2 indicates invalid evidence, arguments or output. When writable, a new report for bad evidence contains `status: invalid` and `error`. A failed command never authorizes a render. Existing evidence is never overwritten.
- Schema 1 includes candidate_sha256, capture_sha256, capture (relative to the report where possible), checker hashes, start, end, fps, loop and findings. Each finding includes kind, metric, frame, value and limit. Frame is the destination for speed, acceleration and catch findings. The metric encodes the side for bilateral probes.
- Before rendering call `body_checks.screen.validate_screen(path, candidate)`. It recomputes the screen against the saved inputs and raises ValueError on missing, stale, incomplete, invalid, modified or blocked evidence. The keyword `diagnostic=True` returns a verified blocked report for diagnostic inspection while preserving its status. It does not change the outcome or authorize production.
- Keep `screen.py` separate from the existing body checker revision so existing captures remain usable. A screen pass cannot confer animation approval or replace the full body, recognition, temporal and orbit reviews.

## Review heuristics

These are conservative triage thresholds for Hush. They identify poses to inspect. They do not establish anatomical limits, defects, or physical clearance.

| Signal | Trigger and interpretation |
|---|---|
| Wrist deflection | Above 45° between forearm and hand axis, halfway to a right-angle bend. This catches the abrupt hook at the raised wrist even with zero angular speed. It does not isolate axial roll. |
| Cuff eccentricity | Glove centroid in the cuff band more than one quarter of the smaller cuff radius off axis. This uses a size-normalized offset and is independent of wrist angle. It detects markedly uneven seating. Thumb shape, grip and intentional asymmetry can shift this centroid. Inspect both edges and the sleeve join. It does not prove a hole or penetration. |
| Angular speed | Existing 450°/s threshold across tracked bone turns and both elbow bends. |
| Angular acceleration | Above 9,000°/s², equivalent to a change of 10° per step between successive steps at 30 fps. This catches abruptly braking from below the speed limit. It uses signed elbow-angle differences and changes of unsigned shortest-arc speeds for bones. A constant-speed change of axis can escape this test. |
| Delayed elbow catch | Existing [body heuristic](README.md#interpreting-the-output) on both sides. Opposing vertical travel and a rapid catch may also represent intentional anticipation. |

Temporal checks use the captured effective fps and wrap only on loops. A one-way acceleration check requires three samples. The initial pose can block even on a single-frame route. Preserve rejected evidence, investigate the listed spans and record deliberate choices in the project's review process. Do not lower thresholds to clear a take.

## Diagnostic regression

The [Motion](work/motion-temporal/Motion-screen.json) and [Soft](work/motion-temporal/Soft-screen.json) saved screens each block frame 1 independently. Left wrist 49.302° exceeds 45°. Left glove offset 0.09021 exceeds 0.07050, reaching 31.99% of radius. The right wrist at 19.794° and offset 0.01060 trigger neither check. The [opening wrist inspection](work/motion-temporal/opening-wrist.md) shows the visible symptom. These examples informed the heuristics. They are not independent validation of general cutoffs.

Motion has 126 wrist and 160 cuff findings and no temporal alerts. Soft has 126 wrist, 161 cuff, 15 speed, 6 acceleration and one delayed catch finding. Counts are per metric and frame, not distinct defects. Run `python -B art/hush/body_checks/test_screen.py` for isolated bilateral, negative, loop, braking, stale-input and gate tests.
