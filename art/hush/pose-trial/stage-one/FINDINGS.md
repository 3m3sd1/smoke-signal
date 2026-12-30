# Stage one: technical findings

28 December 2026. Private. Do not show this, KEY.md or the scripts to a first-impression viewer. Withhold it from the informed reviewer until their own report is in.

Candidates: Landed rough 12, Quiet round 3, the lift and Attention round 2 (`../moves/work/shine/`). Checked from stills and measurements only. No motion was watched. This is a diagnosis by the maker, not a review, and it clears nothing.

## Open

1. **Accepted by the user from the front view ("i do not see an issue with the buckle"). Landed: the fist passes into the belt buckle and the scroll's rolled end.** Buckle on frames 151-159 and 164-167, up to .027 units. Scroll on 155-158, up to .024, and barely (.001) on 163-164. About 3 px in the render layer, 1.5 px in the finished clip. From the front the thumb covers part of the buckle and reads as resting on it. No cut line was seen there. Earlier notes said the hands touch nothing on 121-191. That was wrong for this version (`fist.py`).
2. **Raised shoulder against the scarf.** Measured at up to .063 units in Landed 134-150 and .035 all through Attention. In 36 angles each on 11 frames (Landed 134, 138, 142, 146, 150, lift 150, Attention 1, 90, 162, 210, 250), the scarf covers it and no cloth was seen cutting through. The rest of the frames and the 15 degree steps are left for the orbit.
3. **Rear strap.** Seen from the side, a corner of the strap stands off the back in Landed's crouch and jump (about 152-168). Not visible from the front.
4. **Ink.** Scarf fold lines are broken dashes in all clips. A small dark leaf-shaped mark sits under the scarf above the fist on Landed 151-156. A few crumbs of one or two pixels remain near the sword in Attention.

## No fault found

Side views were looked at in order: every second frame of Landed 118-204 and of the lift, and samples of both loops. Body, feet, head and arm stay coherent, and the boots meet the ground outside the jump.

## Smaller angle check

The user chose this over the full orbit (28 December: "Smaller check"). It is an exception to the full-orbit rule, for the fixed screen camera only. A new camera or facing needs its own check.

- 22 key moments from 72 angles each, 1,584 pictures: Landed 110, 126, 130, 134, 142, 151, 157, 166, 170, 178, 200; lift 125, 139, 144, 150; Attention 1, 90, 210, 245; Quiet 1, 40, 190. `angles.py`, pictures in `angles/`, one sheet per moment in `work/sheet-*.png`.
- The maker looked at all 22 sheets, with each picture about 150 x 170 px. No cut-through, detached part or broken pose was seen. Overlaps smaller than a pixel or two at that size would not show. The accepted buckle contact and the strap corner behind the back were not visible at that size.
- On 10 frames of Attention and 9 of the lift, the raised glove overlaps only its own cuff (Gauntlet.001), as built. It does not touch the sword, scarf or hood.
- This is not the project's gated orbit, so `check_review.py` will not accept it. It needs the user's exception at production approval.

## Not done

First impressions, independent informed review, continuous playback, the orbit.
