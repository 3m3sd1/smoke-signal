# Working on the v6 arms

[Player](Working-player.html) · [Clip](Working-round.mp4) · [Beside the old one](Working-round-beside-old.mp4)

A rough for the user to judge, 28 December 2026. Not yet accepted. No motion was watched, only stills and measurements.

## What changed

- The v6 arms are shorter than the reach the old rig allowed. The scroll is held .043 closer, .059 higher and 7 degrees flatter. The writing hand sits .196 in, .088 out and .108 lower. The brush is still aimed from its tip to the hand, so it leans a little differently.
- Strokes, ink, timing, head and body are unchanged. The brush tip sits .004 higher on the paper.
- The hand's push outward before the underline stroke is smaller (.085 to .02). At the old size the shorter arm snapped straight on frames 159 to 161.
- Round eyes, softer mask shine, clear right collar, desk shadow and the softer outline, as in the other desk clips. Squint and Concerned are off, because both narrow the eyes. Gaze is already at the lowest the control allows, so he looks less down at the page than the narrow eyes suggested.

## Checks

- Whole-body check, 298 frames as a loop: pass, no findings (`work/working/screen-working.json`).
- Original contact check on all 298 frames: both grips hold. The right cuff touches the scarf on frames 12 to 14.
- The writing hand is up to .008 units short of its target on 14 frames. The grip still touches.
- Loop seam: .78 change per step against a usual .81.
- The angle check has not been run on Working.

## Brush grip, 28 December

The user saw that the hand was wrongly turned and the brush went through it ("do you know how humans pick a brush"). This was not new: the first clip (`working-table/Desk-Writing.blend`) has the same fault, and every Working clip since copied it. The clips linked at the top still show the old grip.

- **The grip:** thumb on one side, fingertips on the other, handle resting along the hand (`brush_grip.py`). A shape key on the glove opens the thumb and closes the fingers. Points inside the handle move to its surface, so there is no gap ("a bit loose").
- **While writing:** brush angle and grip height follow the tip's place on the page (`working_path.py`, `pB.json`, built by `working_grip.py` into `work/working/grip-B4.blend`). Strokes are unchanged.
- **Lesson:** check a held tool from the hand's own view. "The hand touches the tool" passed every time while the handle ran through the palm.

## Moves in and out

The user chose "Lean and twist": he turns and leans from the hips to reach the pot, then the scroll. The strap rides on the cloth and the scarf gives where arm or cuff presses it, both after the user's comments. In the air, hand and handle steer clear of his head.

[Preview player](Quiet-Working-Quiet-preview-player.html) · [Clip](Quiet-Working-Quiet-preview.mp4). A plain preview without the inner ink lines. **The user accepted the motion, the brush grip and the slower grabs on 28 December ("It works").** This accepts the movement only, not production. Ask before changing any of it.

**Slower grabs.** The user asked to "slow down the grab part". On the way in, the reach for the brush now takes 16 frames instead of 8, and the hand to the scroll 14 instead of 11. The rest moved later, so the move is still 55 frames. The way back is unchanged. [Before and after](Grab-before-after.mp4). Older timing: `work/working/working_moves-fast-grab.py`. The way in now peaks at 684 degrees a second (was 860). The left cuff is up to .15 off centre (was .12) and the left wrist bends 48 degrees on one frame. The brush tip and the metal below it cross the top roller on frames 35 to 37 only (was 18 to 25). Other findings below still hold.

**Black scroll ends.** The user saw a dark shade on the side of the scroll from 1.62 to 6.68 seconds. The paint inks any surface facing away from the camera, and a flat end crosses that limit all at once. `roll_ends.py` takes the ink off the flat ends of both rolls. `working_grip.py` and `working_moves.py` now apply it, and `quiet-ends.blend` is a patched copy for the preview. Older finished clips, such as `Working-round.mp4`, still have the fault. Apply it to every desk scene before its finished render.

**Preview outline.** The preview now draws the outer outline at the finished thickness from the picture's edge. Inner ink lines still need the finished render.

Checks on 28 December, stills and measurements only:

- The handle stays out of the glove on every held frame. While the hand closes or opens it overlaps by up to .06 for 3 to 5 frames.
- Hands and tools match both loops at the joins (brush tip within .002).
- Small touches remain: brush tip against the scroll's top roller, that roller against the left cuff, the bag and, on the way back, the right glove, and the hidden back of the bag against the robe. Nothing touches the head, face or scarf.
- **Whole-body check: no pass.** It stops as "invalid" because the robe hem cannot be measured on 12 and 15 frames of the twist. With those gaps filled for diagnosis only (`work/working/fill.py`), the rest shows the grabs above the speed limit (fastest 927 degrees a second, left forearm), a wrist at 47 degrees on one frame and the left cuff up to .12 off centre.
- New writing loop: no arm or wrist over the speed or angle limits. Blocked only by elbow acceleration on 7 frames of the quick strokes (worst 18,311 against 9,000). Before the last fix the elbow flipped sides for one frame near 254 and at frame 33 of the way in. The elbow now leans out, back and down, so it cannot cross the shoulder-hand line (POKE). The brush grazes the top roller around frames 11, 246 and 251.
- No angle check yet.

**Finished look, 29 December.** [Player](Quiet-Working-Quiet-player.html) · [clip](Quiet-Working-Quiet.mp4) · [pickup](Quiet-to-Working-lean.mp4) · [put-back](Working-to-Quiet-lean.mp4). 408 new frames in `frames-shine/` (`working-2`, `quiet-working-2`, `working-quiet-2`), rendered by `work/working/render_final.py`. The standing parts reuse the accepted Quiet frames. Joins change .34 to .73 against a usual .78.

**Speed rule.** The user asked for the speed rule to allow approved motions. All three are recorded in `../../body_checks/approved_motions.json`. For the two moves the record also covers the cuff, wrist and robe-hem points, which the user was shown. The older loop with the one-frame elbow flip (`grip-B2.blend`) is still blocked by it.

**The user accepted the finished clip on 29 December ("It works").** They were told that the brush tip passes through the top roll for 2 or 3 frames at about 2.6 to 2.8 s, and that the two moves' record also allows the cuff, wrist and hem points. They raised no objection to either.

Next: Working to Attention and back, one start point each. Angle check and production approval are open.

## Rebuild

`working_base.py` (NAME `working`), `working_contacts.py`, `work/working/chain.sh`. Placement came from `working_search.py`.

Moves: `working_moves.py` (NAME, optional `draft`), checks in `working_moves_check.py`, all of it with `work/working/try3.sh`. Preview: `work/working/preview.py`, then `preview_player.py`.
