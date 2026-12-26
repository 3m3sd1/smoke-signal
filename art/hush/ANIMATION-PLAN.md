# Hush 22 contextual animation roadmap

Revised proposal for review. The original shortlist informs the choices below. The proposed motions and their triggers await approval and integration.

## Start with the desk

Quiet is the idle desk loop. Working picks up the tools and writes. Attention waves for input. Landed is the quick Victory Fist in front of the chest with a relaxed hold. The current Landed production pass uses the Joint Sleeves v2 master and targets 4,792 unique local frames across a four-state set with 90 directional bridges planned. The 3D set still needs player integration and Pi validation. [Master and rig](HANDOFF.md) · [Desk transitions](transitions/README.md) · [Landed proof](landed/sleeve/README.md).

Keep the fixed desk framing, strong silhouettes and compact motion. Let Hush lead with a glance, blink or change of focus, then use one precise gesture with a physical prop when it helps the signal read. Keep effects brief and reserve them for special moments. Use standing or seated poses throughout. Leave kneeling, levitation, rituals and magical seals out of the library.

## Shared setup for parallel work

Publish one versioned take template pinned to an exact copy of the Joint Sleeves v2 master. Include the canonical desk, fixed camera, lighting, shaders, 392 × 448 framing and 30 fps frame clock. Pin the source loop images and their zero-based phases, a common neutral pose, Working tool-contact poses, the Attention settle and the matching prop transforms. Give each phase anchor a name and identify which hand or fixture owns each prop at every pickup and release. Establish the naming and frame-number convention once. Supply pinned proxies for new props so authors can work independently.

Each approved clip gets its own branch or folder, scene copy, scratch space and output prefix, with one author per scene file. The author works from the template and returns a mascot-scale proof, source scene and clip metadata with entry and exit anchors, frame count, trigger fixture, prop handoffs and interrupt points. Compose short replacement clips with matched endpoint frames, or use a separate prop or effect layer. Reuse the same anchors across reactions so an optional clip needs only its own entry and exit. One integration owner controls the shared manifest, player and cue policy.

The active production set, integration and individual animation lanes can proceed concurrently once their inputs are ready. Four live session slots include coordination, so schedule extra lanes in batches as slots open. Animate, check and review across lanes in parallel. Queue GPU proofs and approved final renders on the single local GPU. Split long exports into verified frame ranges only when scheduling or recovery benefits. A lane with missing live events can prove its motion against a fixture while instrumentation proceeds.

### Shared defect feedback

1. **Report and scope.** Notify the coordinator and relevant lane owners with the exact template version, clip, failing pose and phase, a crop or minimal `.blend` reproduction, and likely impact. Keep isolated choreography fixes in the take. Hold only affected outputs while other lanes continue. Landed keeps its approved production pin unless the defect materially affects its output.
2. **Fix and verify the base.** One rig or template owner reproduces the issue and fixes a candidate copy. Check the failing pose, held anchors, relevant motion ranges and sampled contacts from affected lanes. Get an independent review before promoting the verified base to a new version.
3. **Publish and adopt.** Release the version with affected lanes, required checks and an apply script or named asset relink that preserves take animation, props and anchors. Notify affected owners directly when it is ready. Each moves to the new pin at a checkpoint before final export, reruns the focused checks and reports any recurrence. The integration owner records the adopted version per lane. Reuse checks where file hashes or surface comparisons confirm the relevant inputs are unchanged, and rerender only invalidated frame ranges where practical.

## Delivery gates

1. **Core playback first.** Check every production bridge and loop seam, including tool contacts, sleeves, reversals and the Victory Fist playing once per Landed entry. Integrate the four-state player with the existing state and signal paths and test on the Pi 4 kiosk at 1080p. Check cold start, frame delivery, decoded memory over a sustained session and reduced motion. Target at most one second from request to first visible motion across all phases. Measure publisher-to-screen separately. The live display currently waits 1.2 seconds between polls, so an end-to-end one-second target needs a delivery change as well as fast playback. [Desk timing method](transitions/README.md) · [Live display](../../display.html).
2. **First reactions after the core gate.** Prototype the first three in parallel as soon as the template is available. Gate full exports on motion proof approval and the core playback result. Verify on Pi that Attention preempts optional motion, repeated signals coalesce, and an early reply visibly returns to Working when another turn remains active.
3. **Expand against reliable events.** Test event identity and order for fresh, duplicate, delayed and recovered events before enabling new triggers. Add precise prompt origin, cancellation, approval identity and age, operation duration or verified outcome only as needed for selected reactions. Rare Quiet clips follow the common signals in rollout order. Their design lanes can still run in parallel.

## First three motion choices

1. **Evidence Slip** reworks **Intel Delivered**. Hush turns toward Signals, lays a folded slip at the desk edge and returns to the current task. Try the eye and head beat first, then add the slip only if it improves readability. Trigger once per fresh Reply while work remains active. If the same update enters Landed, let the Victory Fist carry the moment. A Reply means an answer is ready. Landed marks the end of active work and the start of the completion hold.
2. **The Look** stays. After an Attention wave, Hush makes a small glance toward the viewer if Attention has persisted through a grace period. Use one follow-up per continuous Attention episode. Promise request-specific timing only when approval IDs and their lifecycle are available. New Attention interrupts optional motion and immediately starts the core Attention response.
3. **Mark the Page** is a new desk gesture in place of **Mission Accepted**. Hush marks the spot on the scroll with a fingertip, gives a short nod and resumes writing. Try it on a new prompt arriving during Working. On Quiet-to-Working, let the normal pickup carry the first response and consider the nod at the next compatible phase. Use a fresh, prompt-qualified event. Plain Input can also come from browsing or manual controls.

For all three, key reactions to fresh IDs or state edges, ignore history on load, and suppress repeats within a short cooldown. Drop optional reactions that go stale while blocked by Attention or another state transition. Use a stable pose and existing signal indicators when motion is reduced.

## Parallel assignments

| Lane | Source pose and props | Independent output and dependency |
| --- | --- | --- |
| Evidence Slip | Working desk anchor, Signals-facing gaze, pinned folded slip | Look-and-place proof with a reply-while-working fixture. Reuse the current Reply path. |
| The Look | Attention settle and the Head expressions | Expression proof with a sustained-Attention fixture. Use the aggregate state for the first version. |
| Mark the Page | Working desk contact anchor, scroll and brush | Finger mark and nod proof. Use a prompt fixture until the production event reliably distinguishes prompts. |
| Move the Marker | Working desk anchor, paper and pinned marker | Short marker adjustment proof. Activate only with a reliable sustained-work trigger. |
| Close the Folio | Working tool-release anchor and pinned folio | Close and settle proof. Activate only with an explicit cancellation event. |
| Scarf Trouble | Quiet desk anchor and existing scarf controls | Tug-and-blink proof. Verify scarf contacts and test the rare idle timer and interruption. |
| Sleeping Slash | Shared Joint Sleeves v2 rig, Quiet desk anchor, modeled katana, pinned scabbard and separate fly layer | Short 30 fps rare-idle proof with its own doze entry and settle. A fly buzzes near Hush. One quick slash splits it into two simple specks and Hush settles back into the doze. Hush stays seated with eyes shut throughout the gag. |
| Integration and QA | Shared template, fixture traces, isolated clip outputs and the Pi 4 | Shared manifest and cue rules, integration checks and Pi acceptance. An interrupted reaction resolves to the latest requested base state through a compatible entry. |

**Sleeping Slash** starts and ends at the shared Quiet anchor. Stage the brief swipe in clear space beside the desk. Time the fly and its two specks as a separate layer so the motion lane can work from a simple placeholder. Check both handoffs between the scabbard and hand, blade visibility through the gag, and clearance around the desk, sleeves, scarf and satchel. Give the clip a long idle cooldown shared with other Quiet gags. On a new state request, leave from the Quiet anchor before the draw or finish the brief return to the sheathed exit and hand off to the latest state. Surface Attention immediately. [Modeled prop preview](prop-study/preview.png) · [Prop scene](prop-study/Hush-22-prop.blend).

The shortlist below also records ideas that can be reassessed later. Activate more lanes only after choosing the scope for the next pass.

## Original shortlist and proposed disposition

| Original concept | Proposed disposition |
| --- | --- |
| Mission Accepted | Rework the caught-scroll entrance as **Mark the Page**. It uses the writing desk and a prompt-specific trigger. |
| Shadow Clone | Defer. The desktop tracks concurrent turns and operations, while the public snapshot exposes their combined state. If concurrency earns its own cue, prototype **Two In-Trays**, with Hush aligning a second slip at the desk. |
| The Strategist | Rework the tactical-map beat as **Move the Marker**, a small adjustment to a paper marker on the work in progress. Gate on confirmed sustained work and give it a long cooldown. |
| Intel Delivered | Rework the origami bird as **Evidence Slip**. Keep the direction toward Signals. |
| Standing By | Keep the standing scroll presentation as a possible approval-specific follow-up. Share the Attention pose and present once per unresolved request after approval lifecycle data is available. Prototype it after The Look. |
| The Look | Keep the expression-led follow-up for persistent Attention. |
| Substitution | Rework smoke and log as **Close the Folio**. Hush folds a cover over the unfinished work and returns to the current loop. Require a confirmed cancellation. |
| Silent Landing | Defer the entrance. Try a small look-up on confirmed recovery after a sustained outage, with suppression during connection flaps. Evaluate alongside a clear connection indicator. |
| Flawless Victory | Defer. Try a single satisfied check mark for explicitly verified success. Reuse the celebratory pose if it shares a compatible anchor. A Reply or generic finish gives insufficient outcome detail. |
| Cherry Blossom Victory | Drop the petal shower from the automatic set. Keep long successful work on the core Landed beat until it warrants its own cue. |
| Shadow Clone Party | Drop from the automatic set. The existing explicit Celebrate event can carry opt-in celebrations. |
| Scarf Trouble | Keep as a rare Quiet beat. One tug and a blink should read. Give it a long idle cooldown and yield to any new state or interaction. |

**Later ideas.** Systems Check stays a candidate as a physical checklist once a build or verification can explicitly identify itself. Reconnaissance or telescope, scroll deciphering, dash or patrol, connection-loss smoke, retry and denial reactions, tea, firefly, butterfly, origami and victory variants stay in the backlog.

## What the app can drive today

The display receives four aggregate states and fresh Input, Activity, Reply and explicit Celebrate events. Codex starts and completions feed the aggregate state and signals. Browser navigation can also emit Input, and generic Activity has multiple sources. Adapter `started`, `attention`, `finished` and `cancelled` update operations on the desktop. The public snapshot provides no dedicated cancellation, approval identity or verified-result event. It also does not expose per-operation duration or active counts. Persistent Attention can be timed on the display. Poll failure and recovery can indicate display-to-receiver reachability, while publisher disconnection needs its own evidence. Use these distinctions when choosing where trigger instrumentation belongs. [Signal and adapter contract](../../README.md) · [Desktop tracking](../../desktop_client.py) · [Adapter aggregation](../../adapter_state.py) · [Receiver](../../pi_server.py).
