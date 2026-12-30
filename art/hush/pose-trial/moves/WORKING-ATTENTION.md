# Working to Attention and back

29 December 2026. The user accepted the motion of start 060 ("this one works,  build the other start points"). Motion only, not production. The other start points are built and wait for review: see [all transitions](TRANSITIONS.md). I saw stills only, not motion. The master is unchanged.

- [Player](Working-Attention-Working-preview-player.html) · [clip](Working-Attention-Working-preview.mp4): Working 16-60, out 61-115, Attention 116-298 and 1-60, back 61-115, Working 116-160
- Built by `attention_moves.py` on top of `working_moves.py`, which is unchanged. Scenes: `work/working/reach-working-attention-060.blend` and `reach-attention-working-060.blend`

## What happens

- **Out, 55 frames:** he looks up with big eyes (0-4), sets the scroll down (8-18), puts the brush in the pot (to 30), then springs up while the left arm shoots up. The arm uses the accepted lift's own path.
- **Back, 55 frames:** the hand rises a little, drops fast (1-10), the head follows, then the accepted pickup with the user's slower grabs, unchanged from about frame 12.

At any frame Attention is Quiet plus a raised left arm, a turned head and wider eyes. The body sway and the resting places of brush and scroll are the same, so the accepted put-back and pickup could be reused.

## Checks

- Joins: hands and tools within .0023 of both loops, head and eyes exact. Picture change at the joins .41 to .67 against a usual .57.
- Nothing touches the head, face or scarf. Same small touches as in the accepted Working moves: the brush tip against the top roll (out 18-21, back 35-37), the roll against the left cuff and bag, the bag's hidden back against the robe.
- Not run yet: body check, angle check, finished render. Fast parts are over the general speed limit, so the finished render needs the user's acceptance and an entry in `approved_motions.json`.
- The scarf does not react to the spring up, as it does in the lift.
