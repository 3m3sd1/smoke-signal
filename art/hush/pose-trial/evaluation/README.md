# Kling, belt clipping and the move to v6 arms

28 December 2026. Evaluation only. No animation, master file or existing file was changed, and nothing was sent to Kling. Judged from ordered still frames and measurements, not by watching motion.

## Recommendation

**Animate Hush in Blender only.** Keep the two Kling clips as free inspiration for timing. Do not use their frames in the display, and do not pay for more clips for this job.

Kling draws Hush very well. It falls short on the approved poses, clean joins and smooth steps. Transparency is no longer a blocker (see the correction below). The belt fault is a Blender build mistake with a simple fix, so it is no reason to leave Blender.

### Correction: transparency works

The first version of this evaluation called transparency a problem without testing it. Codex has since cut Hush out of both clips locally, with no new generation: [checkerboard](../kling/alpha/Checker.mp4), [night](../kling/alpha/Night.mp4). In the frames viewed, the ink edges, scarf tails, brush and fingers are clean on both backgrounds, with no visible halo. The outline overlaps the Blender original by more than 99.5% at the two end poses in Codex's report.

- One flaw: a see-through patch of about 70 pixels in the ink pot, on nearly every frame.
- One cutout works for both day and night.
- The joins also improve, because the scenery no longer changes. The picture change is about 1.8 at each join on the night scene, against 0.5 entering and 0.9 leaving in Blender. Hush himself is still slightly softer.
- Missed poses, repeated drawings and one generation per move remain.

### User feedback after watching, 28 December

Both Kling clips feel livelier because their motion is uneven. In Blender the head and arm seem to share one speed. **Updated recommendation:** still render in Blender, but use the Kling clips as the timing reference.

| | Blender v6 | Kling A | Kling B |
|---|---|---|---|
| Head and arm | Start together near 124 and overlap | Head turn mostly 128–132, main arm lift from 143 | Head turn mostly 122–131, main arm lift from 138 |
| Main hand lift | About 3 px per frame, 134–151 | About 11 px per frame, 143–150 | About 10 px per frame, 138–146 |
| Finish | Slows gently | Slows quickly | Goes about 5 px past the end height, then settles |
| Scarf tails | Almost still | Wave about once every 15 frames | Not measured |

The user approved a Blender trial of this timing with the belt fixed. See [timing-01](../timing-01/README.md).

## 1. The generated clips

Sheet: [kling-comparison.png](kling-comparison.png). Clips: [side by side](../kling/compare/run-01/Blender-v6-vs-Kling-A-B.mp4), [A](../kling/A.mp4), [B](../kling/B.mp4), [Blender control](../v6/context/Quiet-to-Attention-v6.mp4). Frame numbers are Blender frames. The lift is 120–162.

| | Blender v6 | Kling A (end poses) | Kling B (four poses) |
|---|---|---|---|
| Likeness | Reference | Very close. Face, stitching, gloves, cuffs, strap, buckle, bag, sword and desk props all hold up in the frames viewed | Same |
| Pose 2 (134) | Exact | Missed. Hand is about 33 px from the approved place, hanging down | Missed. About 36 px away, hanging down |
| Pose 3 (148) | Exact | About 15 px away, still rising | About 13 px away. It reached the pose near 145, then moved on |
| Path of the hand | Rises steadily | Drops, waits from about 132 to 142, then lifts quickly | Drops, waits from about 131 to 137, then lifts quickly |
| Head | Tilts toward the viewer | Turns more square-on, then tilts back | Same |
| Extra action | None | Blinks again near 145. Scarf tails swing more | Blinks earlier, near 124 |
| Repeated drawings, of 42 steps | 0 | 6 | 17 |
| Fine detail in the body area | Reference | About 17% softer | About 17% softer |
| Colour | Reference | Sky 2 to 3.5 levels darker (of 255), varying | Sky 1.6 to 3.5 levels darker, varying |
| Picture change entering the lift (normal is about 0.5) | 0.5 | 4.3 | 4.3 |
| Picture change leaving the lift (normal is about 0.9) | 0.9 | 3.2 | 2.9 |

**What this means**

- **Joins.** The end poses match, but the whole picture changes in softness and colour at each join. Expect a small flash or a change in sharpness.
- **Stepping.** Kling's original 24 fps files hold each drawing for two frames (A) or three (B). Shortening 3 seconds to 1.4 makes the holds uneven.
- **Flicker.** No object flickered or changed shape in the frames viewed. The measured drift is the slow sky change and the jumps at the joins.
- **Four poses did not give control.** B treated the middle poses as loose suggestions. More input poses are not a proven cure.

**For a person to judge at normal speed:** whether Kling's small hand drop and pause feels livelier than the steady Blender lift, whether the joins flash, whether the stepping shows, and whether the sideways hand near Blender frame 141 looks natural.

## 2. Ways of working

| | Kling clips used directly | Kling as a timing reference | Blender only |
|---|---|---|---|
| Quality | Lovely single frames. Softer, stepped, with visible joins | Final frames are all Blender | Matches the approved look |
| Transparent layers | Yes, after a local cutout. Tested on both clips, with one small patch to fix | Yes | Yes |
| Exact loops and joins | Not achieved in either test | Yes | Yes, measured exact in the control |
| 8 starting points per move | 48 separate clips, each able to drift differently | One set of keys, reused | One set of keys, reused |
| Day and night | One cutout works on both | One Hush layer works on both | Same |
| Later changes | Generate again, with a different result each time | Edit and re-render | Edit and re-render |
| Cost | About 3 units per clip by the earlier estimate, so about 144 units for 48 clips before retries | None for the clips we have | None |
| Main risk | Cannot reliably be corrected | Copying a movement that changes an approved one | Movement can look stiff without good timing keys |

Kling could still help with a one-off scene that fills the screen and needs no joins. That is a separate question.

## 3. Belt clipping

Sheet: [belt-before-after.png](belt-before-after.png)

**Two faults. The first is the serious one.**

### Fault 1: strap and buckle frozen

| | Quiet part | Attention part |
|---|---|---|
| Affected frames | 61–119 | 163–251 |
| First | 61 | 163 |
| Worst | 61 | 217 at the buckle, 239 at the bag |
| Last | 119 (only slight after 116) | 251 |

For a few frames in the middle (76–79 and 181) the body passes through the frozen position and the buckle gap looks normal.

- **Surfaces:** front chest strap against the buckle and tunic, and rear strap against the bag. Near 61 the strap sinks into the tunic above the buckle. Near 90 it covers the buckle's edge. By 216 it has slid out from behind the buckle, and the rear strap has pulled down behind the bag.
- **Cause, confirmed.** The front strap, rear strap and buckle each have a stored shape for every frame, played by keyframes in the original desk scenes. The v6 posing copies lost those keyframes. The [build script](../v6/context/build.py) then skips them at line 37, assuming a driver still plays them. Only the scarf has a driver. The belt therefore stays at its frame 120 shape through Quiet and its frame 162 shape through Attention, while the body keeps breathing and turning.
- **Test.** With the timing restored in memory, the strap, buckle and bag measurements matched the original desk scenes on every affected frame. Four test stills (61, 90, 216, 251) show the belt sitting correctly.
- **Why it was missed.** The joins at 120 and 162 are correct, and the joins were what got checked.

The lift itself (120–162) and all four approved poses are free of this fault. Kling was given clean poses. All three panels of the side-by-side video show the fault before and after the lift, because they share those Blender frames.

### Fault 2: strap edge over the buckle frame

Small. On frames 137–146, worst around 141–143, the strap edge covers part of the buckle's upper right side. It also shows at 251 in the corrected still. The other corrected frames have not been viewed. The buckle sits almost flush with the strap. Its measurements are the same in the older desk scenes, so this comes from the existing model, not the v6 arms.

### Proposed fix, not applied

1. In new copies of the Quiet and Attention v6 scenes, put back the frame-by-frame belt keys from the original desk scenes. Correct the same step in the build script used from now on.
2. Raise the buckle very slightly off the strap in those copies. This is a small costume change, so show a before and after first.
3. Add an automatic check that the belt timing follows the body on **every** frame, not just at joins.
4. Re-render frames 61–119 and 163–251, plus the lift if the buckle is raised. Poses and arms do not change.

The trial files `landed/arm-match/v6-quiet.blend`, `v6-attention.blend` and `v6-working.blend` have the same frozen belt. **Do not build from them without this fix.** `Quiet-Landed.blend`, the Landed `Wave.blend` and `Nod-v2.blend` still have their belt keys. The sleep files use a different belt setup, so handle that one separately.

## 4. Moving everything to v6

Stop at each "you" step for the user's answer.

| # | Step | Review again | Render again |
|---|---|---|---|
| 1 | **Belt fix** in new copies, as above | Belt on every frame. You: watch the corrected Quiet → Attention clip | 148 to 191 diagnostic frames |
| 2 | **Reach test** for nodding off, sleep and the fly gag. Measurements only, to find surprises early | You: decide only if a locked pose is out of reach | None |
| 3 | **Quiet.** Arms already transfer exactly on all 298 frames | Sleeves, cuffs, hand contacts, belt, loop join | 298 |
| 4 | **Attention.** Extend the approved v6 pose to the full loop | Hand near the hood, sleeve, scarf, loop join. You: watch the smaller gesture | 298 |
| 5 | **Quiet ↔ Attention**, 8 starts each way | Every join, hand path, belt | 688 (16 × 43) |
| 6 | **Working.** Pose a new grip first: bring the brush, scroll or desk closer, or hold the brush elsewhere. No arm stretching | You: approve the grip pose before anything moves. Then brush contact, writing, both hands | 298, plus 298 for pickup |
| 7 | **Quiet ↔ Working and Working ↔ Attention**, 8 starts each way | Every join, prop pickup and release, belt | 880 (16 × 55) and 1,168 (16 × 73) |
| 8 | **Nodding off.** Transfer to v6, starting from the new Quiet | Match to Quiet, chin and scarf. You: timing is still unapproved | 156 |
| 9 | **Sleep loop and fly gag.** Keep the locked pose, motion, timing, sword and slash | Hands on the sword, sleeves, seated pose, slash frames, loop join. You: confirm it still looks the same | 108 and 226 |
| 10 | **Landed.** Already v6. Remove the switch to old arms and back | Joins to the new Quiet. You: choose the 26 December pump or the revised one, and whether Landed may start from more than Quiet | 150 |
| 11 | **Whole set** in the test player, then on the Raspberry Pi 4 | Line style, colour, day and night, response time, playback speed | None |

**Totals.** 3,928 desk frames plus 640 for nodding off, sleep, the gag and Landed. At the earlier best rate of 1.65 seconds per frame with five renders at once, that is about 2 hours of rendering, excluding fixes and retries. One render at a time takes about 5 seconds per frame, or over 6 hours. Finished Quiet and sleep frames must be redone because their arms change.

**Before the large render**, all pieces need whole-body checks, normal-speed viewing by the user, independent review and the 360° inspection in the [workflow](../../WORKFLOW.md). Changing arms is a rig change, so the current rule asks for the **full** orbit, not the lighter key-pose one. The render stays on hold until then.

## Not checked

- Nothing was watched in motion.
- The full body checks and orbit were not run.
- Reach for nodding off, sleep and the gag is unknown.
