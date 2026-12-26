# Whole-body regression checks for Hush 22

Run the [absolute technical screen](SCREEN.md) before rendering. It checks both wrists and cuffs independently of the reference, including static poses at frame 1.

## Contact evidence

Apply the [workflow contact criteria](../WORKFLOW.md#classify-contact-before-approval) to the actual surfaces throughout each reported span. The review command checks the following fields under each numbered `body.resolutions` entry for intersection, overlap and sole-ground findings. Keep the existing `evidence` field as well. Supply specific observations and artifact references.

| Case | classification | decision | Additional evidence fields |
|---|---|---|---|
| Confirmed garment overlap that is deliberate and concealed | `concealed-garment` | `intended` | `intent` names the design and region. `concealment` identifies the complete camera, orbit and motion evidence. |
| Investigated contact with props or ground, or loss of contact shown safe | `structural-risk` | `verified-safe` | `investigation` identifies affected poses, failure modes, tests and results. |
| Positive axial overlap from projected bounds only | `structural-risk` | `verified-safe` | Include both `investigation` and `bounds_only` explaining how the actual surfaces were checked. This exception cannot waive mesh intersections. |

Leave visible or unresolved findings open. Separate surface sweeps and reviewer observations must also be addressed in the route record. Neither the presence of text nor a contact counter establishes visual safety.

Run on every new or changed route before review. Keep the report private during blind viewing. Use the same timing, floor, character scale, rig version and intended actions in both takes. Document why the baseline is suitable. A diagnostic comparison with a known bad take can locate changes but cannot certify quality.

From the repository root, with a new output directory each time, run

```powershell
python -B art/hush/body_checks/run.py reference.blend candidate.blend --loop --out art/hush/body_checks/work/take3 --proof take3.mp4 --version take3
```

Use --loop for repeating playback, including a return to the start. Omit it for a one-way sequence. Check transitions in the saved route including the joins. Omit both --proof and --version for diagnostic runs only. --blender accepts an executable path. Two background processes read saved files without saving or connecting to the open session. Default matched mode caps subdivision at level zero for both processes. Native mode (--mode native) uses each saved viewport configuration. Neither mode verifies a final render. Inspect suspect frames at render subdivision as well.

Use `--jobs 1` to capture the reference and candidate serially on machines where simultaneous Blender processes are unstable.

## Interpreting the output

Both arms have world-height probes for the elbow and wrist. The delayed elbow catch heuristic flags at least two consecutive steps where the wrist rises by a total of 0.08 scene units or more while the elbow drops by at least 0.02, followed by elbow recovery of at least 0.04 within approximately 0.1 s. The three frames are the start, low point and first recovery crossing. The candidate column reports recovery distance. Resolve intentional opposing motion with playback evidence. This vertical probe is sensitive to whole-body travel and can miss lateral movement. Use the mandatory temporal review for all directions and body regions.

The scanner measures the shortest quaternion turn of all 21 tracked bones in rig space, ignoring quaternion sign flips. It separately measures the absolute change in each elbow's bend from shoulder, elbow and wrist positions. Multiplying by the effective scene fps gives degrees per second. The 450°/s review threshold adapts the existing 15° turn tolerance to 30 fps and catches rapid extension even if the reference has the same defect. The separate 35° single-frame limit still applies. Neither limit establishes natural motion. In `report.json`, angular findings list each flagged pair and both speeds under `pairs`. The frame ranges and peak use the destination frame, including the first frame for a loop seam.

For a fast diagnostic on one saved file, use a fresh output path and replace `once` with `loop` for a loop. Read the JSON for all frame pairs, speeds, flags and elbow bends (zero at full extension). This command writes measurements even when flags exist. Only the full comparison above supplies review evidence.

```powershell
blender -b --factory-startup --disable-autoexec candidate.blend --python-exit-code 1 -P art/hush/body_checks/speed.py -- speed.json once
```

The offline scanner compares every integer frame. It returns 0 for no threshold crossings and 1 for findings or an execution failure. Check that report.json and report.md were produced and inspect the logs if either is missing.

- The [profile](metrics.json) gives relative tolerance and absolute minimum in that order. A change exceeds the larger of the two calculated limits. Values use Blender units, degrees, ratios or binary contact states. Thresholds are initial review heuristics for this character.
- A step compares adjacent signed deltas and flags unusually large movement relative to the reference. Reversal flags opposite movement exceeding the delta tolerance. Seam uses the last and first frames. Peaks show the largest excess in a group.
- Independent limits flag new and shared risks including scale errors above 5%, rotation above 35 degrees per frame, selected joint gaps, sole sinking and selected surface intersections. Shoulder displacement uses 0.344 scene units from its torso-relative rest position. Inspect the actual pose before judging a displaced socket or contact. Binary surface crossing cannot measure penetration depth, full containment or camera visibility.
- See [arm and glove sections](arms_notes.md), [torso, pelvis, legs and feet](lower_notes.md) and [head, scarf and equipment](upper_notes.md). The profile includes both cuffs against both straps, hood and satchel. These probes sample the mesh and 21 bones. They cannot detect every local collapse, unnatural pose, prop interaction or motion defect. Retain full-character visual and motion review.

## Recording a decision

Get the record template with `python -B art/hush/check_review.py --example`. In each route's body entry supply the report.json path relative to the record, its SHA256, version, proof_sha256, candidate_sha256 (the saved blend), baseline_reason, loop boolean and resolutions. Keep the raw captures beside the report and preserve their relative source paths. The scan binds the submitted proof bytes and version. A reviewer still verifies that the clip depicts the declared take and frame range.

For each finding ID use a string key in resolutions and supply decision (intended or verified-safe) and evidence describing the relevant frames, views, measurements and justification. Do not waive visible defects. Fix and rescan. Missing values always block. The validator checks source and report hashes, checker revision, full profile, capture coverage and recalculated findings before accepting the record. Run `python -B art/hush/check_review.py record.json --stage review` and later `--stage approval` per [workflow](../WORKFLOW.md). These checks govern the project approval command. They do not intercept manual Blender operations.

Run `python -B art/hush/test_check_review.py` for synthetic gate tests and `python -B art/hush/body_checks/verify_attention.py` for the [saved Landed comparison](results/attention/report.md).
