# Attention with round eyes

28 December 2026. The accepted lift from Quiet ([version 3](../timing-03/README.md)) and the whole 298-frame Attention loop, on the v6 arms. The user accepted the rough ("It works"). It is not a production render. No motion was watched. The master is unchanged.

- [Player](Attention-player.html)
- [Quiet, lift, Attention](Quiet-to-Attention-round-2.mp4): Quiet 61-119, lift 120-162, Attention 163-298, then 1-60 to show the loop's seam
- [Attention loop](Attention-round-2.mp4)

## What changed

- **Body:** nothing. Bones match the accepted lift and the accepted part of Attention (162-251) exactly. Frames 1-161 and 252-298 are new on the v6 arms: `attention_base.py` runs the approved conversion over the whole loop.
- **Eyes** (`attention_eyes.py`): round. The old "Surprise" stayed at full all through the loop, which would stretch round eyes, so it is now a pop on each opening in the lift that settles to a quarter. The small squint with the glance at the hand is removed because it flattens round eyes. Glances and blinks keep their timing.
- **Mask shine:** softer edge, chosen by the user after accepting the rough ("A, softer edge"; `mask_shine.py`). Scenes in `work/shine/`. Only the shine differs from the accepted versions, `Attention-round.mp4` and `Quiet-to-Attention-round.mp4`.
- **Collar:** the right shoulder is cleared as in Quiet.
- **Shadow and outline:** as in Quiet and Landed (`ground.py`), added by `attention_finish.py`.
- **Ink** (`attention_ink.py`): crumbs under the hood's edge cleared on 215 of 341 frames, and the broken line between the scarf tails closed on lift frames 129-131 and 144-146. A new render brings these back, so rerun it.

## Checks

- Technical screen passes for both scenes. The body comparison lists the new eyes, the collar change and the known v6 arm differences.
- Joins: the two renders of Quiet/lift 120 and of lift/Attention 162 are identical. The loop seam (298 to 1) changes no more than a usual step.
- **Open for the full review:** the raised left shoulder presses .035 units into the scarf all through the loop, about half of Landed's. It is not visible in close-ups from the screen's view. A few ink crumbs of one or two pixels remain near the sword, such as on frame 247.
- Not run: orbit, blind viewing, informed review.
