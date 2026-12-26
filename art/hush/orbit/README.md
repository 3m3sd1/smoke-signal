# Hush 360° × 3 review

Apply the [contact criteria](../WORKFLOW.md#classify-contact-before-approval) at every angle. Record the frame, azimuth, elevation, affected surfaces and whether a defect appears in the delivered camera. A deliberate shoulder overlap may be safe when hidden throughout motion. A cut-through seen only from behind is still evidence of exposure. Log it and investigate the shared rig. Keep all 72 views, both decisions per image and the continuous playback checks. Diagnostic subsets cannot satisfy these requirements.

This is a required part of [informed review](../WORKFLOW.md) for every Hush test and delivery route. The [approval command](../check_review.py) enforces it at both stages. The project scripts do not intercept manual Blender operations.

## Before a rig rebuild

From the repository root, use Blender 4.3 and Python with Pillow and Tk. This diagnostic exercises the previously missed Landed pose. It uses a dedicated directory and never writes review verdicts. Keep that directory separate from viewer sessions. If the worker or source changes, choose a new empty directory for both commands.

```powershell
python -B art/hush/orbit/capture.py art/hush/landed/updated/rigfix/Landed-RigFix.blend --route Landed --version rigfix --proof art/hush/landed/updated/rigfix/proof/comparison.mp4 --out art/hush/orbit/work/native --frames 165 --loop
python -B art/hush/orbit/preflight.py art/hush/orbit/work/native art/hush/landed/updated/rigfix/Landed-RigFix.blend art/hush/landed/updated/rigfix/proof/comparison.mp4
```

Stop on preflight failure. The preflight loads a real frame at all 72 angles, verifies hashes and framing evidence, and runs the synthetic gate, viewer and approval tests. A renderer pass or preflight pass grants no animation approval.

## Reuse diagnostic views

Check [the staged review order](../WORKFLOW.md#staged-review) first. Inspect existing images before rendering more. For example, select already captured views from a paused orbit and optionally add a matched revision. Run from the repository root with your own paths and available frames.

```powershell
python -B art/hush/orbit/cached_views.py review/paused --candidate source.blend --frames 1 29 132 --azimuths 0 45 90 --elevations -30 0 30 --out before.html
python -B art/hush/orbit/cached_views.py review/paused --candidate source.blend --frames 1 29 132 --azimuths 0 45 90 --elevations -30 0 30 --after review/revised --revised revised.blend --out comparison.html
```

Include nearby frames and adjacent 15° angles when tracing a finding. Use fresh HTML paths. The pages link to the original images. Paired comparisons require different candidates and matching framing, playback rate, subdivision settings, Blender and worker versions. Keep the paused folder intact. These pages are for diagnosis only. Never transfer images or verdicts into another capture.

For missing views, use a separate diagnostic folder. One frame via `--frames 165` is available for preflight or diagnosis. Two to five distinct frames such as `--frames 1 29 132 298` require a current `--screen` and must be a strict subset of the screened route. A blocked screen may support diagnosis. Each selected frame captures all 72 angles. Any `--frames` selection stays diagnostic.

## Capture each route

Use the exact saved candidate, route name, version, delivered proof and loop setting used for [body checks](../body_checks/README.md). Use an empty capture directory per version and route, with the screen and checkpoint outside it. Omit `--loop` everywhere for a one-way route. This example assumes a repeating route and a completed body comparison in `review/v3/body`.

```powershell
python -B art/hush/body_checks/screen.py review/v3/body/candidate.json --candidate candidate.blend --out review/v3/screen.json
```

Stop if the screen fails. After blind recognition, prepare a fresh informed review checklist. Supply the delivered front proof, a distinct synchronized side clip and detail evidence. Keep ffprobe on PATH for timing checks. Preparation creates no orbit images.

```powershell
python -B art/hush/orbit/capture.py candidate.blend --route Landed --version v3 --proof take.mp4 --loop --out review/v3/landed --screen review/v3/screen.json --checkpoint review/v3/checkpoint.json --prepare --side side.mp4 --detail closeup.png
```

Full capture requires `candidate.json`, `reference.json` and a `report.json` bound to the same version and delivered proof in the body folder. Keep both source scenes available. In the generated `body` section, supply `baseline_reason` and specific `evidence` for each numbered resolution. For rows marked `contact: false`, set `decision` to `intended` or `verified-safe` only after investigation. For rows marked `contact: true`, use `orbit-only` only when the targeted checks are clear and the remaining question requires the full orbit. Name the surfaces, frames, inspected views and outstanding angles. Any visible defect, ambiguous targeted result or other open issue stops capture. Revisit all [contact decisions](../body_checks/README.md#recording-a-decision) with complete evidence in the final review. The approval checker rejects `orbit-only`.

Record the reviewer and individual verdicts with specific frame evidence in the generated checklist. Cover `front_normal`, `front_slow`, `side_normal`, `side_slow`, `detail`, `speed` and `findings`. Resolve every blocker before continuing. Require all passes and an empty `open_findings` list. Only after explicit user clearance to inspect this exact take, quote their response in `authorization` and set `decision` to `proceed`. Keep production approval separate. Run each command below only after completing the preceding stage.

```powershell
python -B art/hush/orbit/capture.py candidate.blend --route Landed --version v3 --proof take.mp4 --loop --out review/v3/landed --screen review/v3/screen.json --checkpoint review/v3/checkpoint.json
python -B art/hush/orbit/viewer.py review/v3/landed/manifest.json --reviewer "Reviewer name"
python -B art/hush/orbit/evidence.py review/v3/landed review/v3/review.json
```

Repeat the identical full capture command to resume interrupted rendering and verify saved images. Once review starts, resume in the viewer. Keep the capture directory, hashes, reviews, screen, checkpoint, saved scene and timed proofs together. Capture uses background Workbench with saved render subdivision settings and a stationary shoulder-centered orthographic orbit. Frame bounds include visible costume and props. Inspect framing and legibility before committing to a long render. The 298-frame example requires 21,456 images. Allow roughly 17 GB for PNGs at the measured frame 165 size, with extra space for variation.

## Inspect and record

1. Confirm both independent, unprompted first impressions were recorded before informed playback. Use a different informed reviewer with the same name in the viewer and the route record.
2. At each elevation (−30°, 0°, +30°), inspect every frame at 24 azimuths spaced 15° apart. The front is 0°. Follow each view in time order. Inspect the silhouette, size, anatomy, fabric, both sides of the body, equipment and contacts. Click or drag over joints and other details and use the wheel for zoom. Compare adjacent frames for changing proportions. Zoom enlarges the source pixels. Obtain extra close-ups where needed and leave unresolved issues unverified.
3. Enter separate whole-character and detail decisions. Submit each frame individually. Record notes for failures and gaps. Use **Next open** to resume. Closing keeps only submitted decisions. A recorded failure blocks this revision. Correct the candidate and make a new capture and record.
4. **Play view** preloads one sequence at a time. Watch at route speed, including the last-to-first join on loops. Interrupted or late playback requires replay. Submit a motion verdict for every angle. Repeat the delivered-camera review at the target size. No inferred approvals from stills or measurements.
5. Close the viewer before running evidence.py. Put the printed orbit block into the corresponding route of review.json. The helper computes file references and hashes only. Run both [workflow approval stages](../WORKFLOW.md) at their required milestones. Missing evidence, failed or unverified decisions, duplicated views, changed images, wrong route or shortened coverage must block approval.

The validator checks the stored evidence. It cannot establish reviewer attention, detect every visual defect or prove that a manually edited record is truthful. The coordinator remains responsible for reviewing the evidence and reporting unresolved findings.
