# Landed: fist pump and jump in Blender

28 December 2026. The user accepted the motion of rough 6, then chose "Sharpen it" for the fist raise. Rough 7 has the sharper raise and was not dynamic enough. Rough 8 still eased into the slam. The user accepted the motion of rough 9 ("It works"). Full review has not been run. No production approval.

## Rough 12

Rough 11 with the softer mask shine the user chose ("A, softer edge"). [Clip](Landed-rough-12.mp4), [beside take 2](Landed-rough-12-beside-take-2.mp4), [options](Mask-shine-options.png). `mask_shine.py`, scene `work/shine/landed.blend`. Same 114 allowed speed findings, 0 blocking. Ink identical to rough 11, art differs only at the shine. Quiet has the same change: [Quiet](Quiet-round-3.mp4), [joined](Quiet-Landed-Quiet-3.mp4).

**Correction:** notes below say the hands touch nothing on frames 121 to 191. In the current version the fist passes slightly into the buckle and the scroll ([findings](../stage-one/FINDINGS.md)).

## Rough 11

Rough 10 with the desk shadow back and the collar cleared on his right shoulder. Motion and eyes are unchanged. [Clip](Landed-rough-11.mp4), [beside take 2](Landed-rough-11-beside-take-2.mp4), [number sheet](landed-11.json) (`"collar": "clear"`).

- **Shadow:** `ground.py`, the earlier Quiet export's recipe. The boots' part fades with their height in the jump and the small hop.
- **Collar:** `collar_clearance.py` moves only cloth under the scarf on the right shoulder (screen left). The first version also cleared the raised left shoulder and drew a dark mark on the sleeve, so that side was left alone. On frames 134-150 it still presses .063 units into the scarf, not visible from five angles.
- **Checks:** 114 allowed speed findings, 0 blocking. Compared with rough 10 frame by frame: only about 15 x 8 px at that shoulder differ, before the shadow.
- **Outline:** the earlier Quiet's bold one, chosen by the user ("Thicker, like before"; [comparison](Quiet-outline-choice.png)). `ground.py` adds it when the clip is written, so the rendered layers do not contain it. The user then chose a softer colour for it and the ink lines, rgb(34, 62, 46) ([options](Outline-colours.png)).

**Quiet with the same eyes** (accepted by the user, 28 December: "They work"): [player](Quiet-player.html). `quiet_loop.py` builds the 298-frame loop, `work/quiet_chain.sh` screens and renders it, and `quiet_finish.py` erases the glove dots (74 frames) and writes the clips.

## Rough 10

Rough 9's motion with the new eyes, which the user wants in every animation (28 December). The user accepted it ("They work"). Full review has not been run. No production approval. [Looping player](Landed-player.html), [clip](Landed-rough-10.mp4), [beside take 2](Landed-rough-10-beside-take-2.mp4), [number sheet](landed-10.json), [eye stills beside Kling](Landed-eyes-compare.png).

- **How:** `"eye_set": "kling"` in the sheet makes `build_landed.py` call `kling_eyes.py`. `Surprise` is now only the pop (11% taller, then settles). `Squint` before the slam is gone, because Kling's eyes stay round there. `eye_width` and `eye_height` stay at 1 apart from a 10% pop as the smile lands.
- **Kling's open eyes:** the near eye stays about 31 px wide. Its height pops to 34.8 px on first opening and settles to 31.8 in about 0.17 s.
- **Kling's smile:** an even band about 9 px thick with round ends. Rough 9's was 8 px, tapering to about 4.
- **Turned heads** (`eyes_turn.py`): the first version made the far eye a tall slit past 45 degrees and spread the near smile too wide. Both are corrected by angle. [Turned](Eyes-turned.png), [expressions](Eyes-expressions.png). Eye size changes by at most 2.3 px per 2 degrees of turn, and left and right mirror exactly.
- **Checks:** same 114 allowed speed findings as rough 9 and 0 blocking. Contacts match rough 9 on all 71 frames checked. Ink lines are identical to rough 9 on every frame, and the same 25 stray marks are erased. Stills only; no orbit or blind viewing.

## Rough 9

For the user to judge. Of rough 8 the user said: "remove the speed constraints", then "going down it looks like easing is applied".

[Looping player](Landed-player.html), [clip](Landed-rough-9.mp4), [beside take 2](Landed-rough-9-beside-take-2.mp4), [motion sheet](Landed-motion-sheet-9.png), [number sheet](landed-9.json).

| | Rough 8 | Rough 9 | Take 2 |
|---|---|---|---|
| Slam, share of the drop on each frame | 4, 12, 21, 24, 19, 17, 7% | 18, 82% | 25, 3, 72% |
| Top fist speed in the slam | 881 px/s | 2948 px/s | 2748 px/s |
| Fist above its starting height | 96 px | 101 px, settling at 96 | 118 px |

- `steps` on an arm move gives the exact share of the turn on each frame, with no easing. Body and head use keys on consecutive frames for the same effect.
- Body, head and arm all hit on scene frame 151. The crouch and the landing from the jump, with its arm drop, are sharper too. The jump keeps its thrown-ball arc.
- **Speed limits are off for this move**, at the user's request: `none` in the sheet's limits. The screen reports 114 speed and acceleration findings and nothing else. Peak: 77.7 degrees a frame. The 35 degrees a frame limit in the whole-body review will flag it too.
- Hands touch nothing on frames 121 to 191. Fist roll -17 to +16 degrees. The exported ends match rough 6 exactly.
- All 131 frames are new pictures. Ink: 25 stray marks or runs erased on 47 frames ([ink_clean_9.py](ink_clean_9.py)).

## Rough 8

For the user to judge. Of rough 7 the user said: "Kling's is still far more dynamic, the first hand raise goes much further".

[Looping player](Landed-player.html), [clip](Landed-rough-8.mp4), [beside take 2](Landed-rough-8-beside-take-2.mp4), [motion sheet](Landed-motion-sheet-8.png), [number sheet](landed-8.json).

| | Rough 7 | Rough 8 | Take 2 |
|---|---|---|---|
| Fist above its starting height | 79 px | 96 px | 118 px |
| Slam | 100 px in 0.30 s | 117 px in 0.20 s | 136 px in 0.12 s |
| Top fist speed in the slam | 504 px/s | 881 px/s | 2748 px/s |

- The upper arm now lifts, so the fist ends beside his cheek. The arm keeps its length. Lean -10 and head tilt -9 keep the fist clear of the hood.
- **Speed allowance.** The user said "Allow it here" to a faster arm in the raise and slam, up to about 30 degrees a frame. [allowed.py](allowed.py) accepts only left-arm speed and acceleration findings on frames 135 to 141 and 149 to 156, below 30 degrees a frame. The screen reports 32 such findings and no others. Peak: 26.1 degrees a frame. [render_allowed.py](render_allowed.py) renders with that check.
- Hands touch nothing on frames 121 to 191. Fist roll -17 to +16 degrees. The exported ends match rough 6 exactly.
- All 131 frames are new pictures. Ink: 29 stray marks or runs erased on 52 frames ([ink_clean_8.py](ink_clean_8.py)).
- `player.py` builds the looping player.

## Rough 7

[Clip](Landed-rough-7.mp4), [beside take 2](Landed-rough-7-beside-take-2.mp4), [motion sheet](Landed-motion-sheet-7.png), [number sheet](landed-7.json).

- The arm bends out to the side in the crouch (scene frames 119 to 126), so the raise turns 73 degrees instead of 135. It snaps up in frames 134 to 141, about 0.2 s (rough 6: about 0.45 s).
- The fist then stays within 1 px until frame 147. The small lean back at 144 to 146 is gone.
- The exported fist path is identical to rough 6 from frame 151 on.
- Technical screen passed, fastest turn 14.1 degrees a frame. Hands touch nothing on frames 121 to 191. Fist roll -17 to +15 degrees.
- Only frames 119 to 150 are new pictures. Eight control frames were rendered again and matched rough 6, so the other frames reuse its cleaned pictures.
- Ink: six stray marks or runs erased on 17 of the new frames ([ink_clean_7.py](ink_clean_7.py)).

Everything below describes rough 6.

He squashes down with his eyes shut, pops up wide-eyed, raises a fist, slams it down, pumps it once more (smaller, scene frames 158 to 164; the user chose to keep both), jumps with a smile, does a second small hop and returns to Quiet. v6 arms at native length. Order and accents follow [Kling take 2](../kling/landed/take-2/C-day.mp4).

- [Clip](Landed-rough-6.mp4) and [beside take 2](Landed-rough-6-beside-take-2.mp4). 131 frames at 30 a second. Take 2 is shorter, so it holds its last picture.
- [Number sheet](landed-6.json) and [builder](build_landed.py). Add `speed` after the output name to test turning speed only.
- Tools: [Quiet base](quiet_base.py), [pose finder](pose_finder.py), [fist roll](palm.py), [contacts](touch.py), [measure against take 2](measure.py), [render](render_all.py), [clip maker](finish.py).

## What the user asked for

Rough 2 was rejected: bland timing, less expressive eyes, a very small hop, and slower than Kling. "Always prefer sudden moves and avoid the average." The user then circled the fist in the crouch and asked for care with its rotation.

| | Take 2 | Rough 2 | Rough 6 |
|---|---|---|---|
| Head rise, crouch to jump | 52 px | 33 px | about 54 px |
| Wide eye | 32 x 33 px | 28 x 25 px | about 32 x 32 px |
| Smile | 37 x 20 px | 31 x 12 px | 37 x 21 px |
| Fist drop | 133 px | 95 px | about 100 px |
| Pull | about 0.1 s | 0.26 s | 0.25 s |

The eye figures come from rough 5, which has the same eyes.

## Sheet notes

- Body, head and eye tracks are holds joined by short bursts. The body turns first and the arm follows, because both together break the speed limit.
- The pull is held by the arm speed limit of 15 degrees a frame. The body drop adds to it.
- `body.drop` must stay at or above 0, or the legs lock. Use `hops` (start, end, height) to leave the ground.
- `eye_width` and `eye_height` scale the eyes, because the expression controls stop at 1.
- Fist roll: 0 is thumb up. It stays between -17 and +15 degrees. Rough 5 reached -112, which an arm cannot do. Check new poses with `palm.py`.
- The strap is carried on the tunic. `skip_glance` removes Quiet's glance during the smile.

## Motion sheet

[Landed-motion-sheet.png](Landed-motion-sheet.png), beside Kling take 2:

- Both have four downward fist strokes at similar moments. The second pump is in Kling too: 18 px there, 14 px here.
- Main pull: 103 px in 0.30 s here, 136 px in 0.12 s in Kling. Top fist speed 504 against 2748 px/s.
- Raising the fist takes about 0.45 s here and about 0.2 s in Kling, which then holds it still.
- Kling changes its picture on every second frame, so it moves in larger steps.

## Checks

- Technical screen passed. Fastest turn 14.0 degrees a frame.
- The hands touch nothing on scene frames 121 to 191.
- The first and last frames match Quiet to within 0.0001 units.
- 12 rendered stills and 24 quick stills were viewed. The motion has not been watched.
- Ink: small separate marks were searched for on all 131 frames, and 66 short-lived ones were viewed as close-ups. [ink_clean.py](ink_clean.py) erased 29 stray marks or runs on 45 frames, on copies in `frames-6-ink/`. Result: [cleaned clip](Landed-rough-6-ink.mp4). Ten of the erasures were viewed before and after. The search does not find strays joined to a longer line, or gaps in lines. Some scarf fold lines are still broken dashes. A new render brings the marks back.
- Not run: orbit, blind viewing, informed review.
