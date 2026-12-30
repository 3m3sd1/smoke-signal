# All transitions, every start point

29 December 2026. Built at the user's request: "keep going until all transitions in the table are done, i will review all of them at the end". **The user accepted the motion of all of them on 29 December ("They work").** Motion only, not production. Plain previews without the inner ink lines. No motion was watched, only stills. Nothing here is approved for production and the master is unchanged.

[Review player](Transitions-review-player.html): choose a move, then a start point. The clips are `Review-ROUTE.mp4`.

| Route | Start points (loop frame before the move) | Frames | Already accepted | Built by |
|---|---|---|---|---|
| Quiet to Working | 023 060 097 134 172 209 246 283 | 55 | 060, finished look | `quiet_moves.py` |
| Working to Quiet | 000 020 040 060 079 099 119 139 159 179 199 219 238 258 278 | 55 | 060, finished look | `quiet_moves.py` |
| Quiet to Attention | 007 045 082 119 156 194 231 268 | 43 | 119 | `overlay.py` |
| Attention to Quiet | 010 047 084 121 159 196 233 270 | 35 | none, new move | `attention_quiet.py` |
| Working to Attention | the 15 above | 55 | 060, motion | `attention_moves.py` |
| Attention to Working | the 8 above | 55 | 060, motion | `attention_moves.py` |
| Quiet, Landed, Quiet | 007 045 082 119 156 194 231 268 | 100 | 119 | `overlay.py` |
| Working or Attention to Landed | through Quiet, then the next Landed start | | | no scenes of its own |

A move starting at NNN begins on loop frame NNN + 1. Scenes are in `work/working/`: `reach-NAME.blend` for moves to or from Working, `NAME.blend` for the rest. Accepted scenes were not rebuilt.

## How the other start points are made

- **Quiet to Attention, Landed:** `overlay.py` measures how the accepted scene differs from Quiet and lays that over another part of the loop. At the accepted start it reproduces the lift exactly. For Landed, body, arms, cloth and glove are exact; the head differs by up to 1.5 degrees in the last frames, because this version hands back to Quiet 16 frames earlier. His sway eases to the accepted one before the slam, so the middle is the accepted move itself.
- **Moves with brush and scroll:** the accepted moves with three corrections. He eases into the accepted lean, with satchel, straps and buckle. The brush rises over the scroll, by an amount found in six trial runs. It tilts off the hood, measured against the real hood.
- **Attention to Quiet:** new. A small lift, then the arm drops down the accepted lift's own path in about five frames, the head follows, one blink, a small give at the knees. The scarf tails wave as in the lift.

## Checked

- Every join within .0153 units of both loops. No arm snaps. Two elbow swings (Working to Quiet, 099 and 159) were fixed by holding the elbow a little further forward.
- Attention to Quiet, Quiet to Attention and Landed have no contacts beyond the accepted ones.
- The brush moves have brief light touches that 060 does not have, all a few frames: brush against the top roll, left cuff against the hood (about frame 20) or scarf. Going to Working from 246 the hand rests on the roll edge for 7 frames. Close-ups of 139 and 199 to Attention and 246 to Working showed nothing poking through. The others were not looked at close up.
- Landed after Working: back in Quiet in 55 frames, then 0 to 34 more. After Attention: 35 frames, no wait.
- **Body check, run on every move** (`work/working/body_all.py`, `bodies.py`, results in `body/`; the laid-over moves were checked in copies cut to the move, `route_cut.py`). Quiet to Attention: no findings. Landed and Attention to Quiet: speed only, recorded in `approved_motions.json`. The four routes with Working: speed, plus the kinds of finding the accepted 060 has: cuff off centre (worst .109 right, .146 left, the latter in 060 itself), wrist bend (worst 56 degrees against 48 in 060) and robe-hem readings the check cannot take on 2 to 25 frames. The user accepted those on 29 December with "yes, start the finished renders", and they are recorded.
- **Finished renders**, 29 December, all 4,380 frames, look approved by the user on 30 December ("ok approved"), not production: [player](Transitions-finished-player.html). Made by `work/working/finals.py run`, then `finals_film.py clean`, `film` and `chains`. 974 short-lived ink specks were taken out on 583 pictures, on copies in `frames-finals-ink/`; 20 were looked at before and after. Nothing touches the picture edge any more (least room 22 pixels). Joins look as smooth as the previews in numbers; only stills were seen. The usual 784-wide picture cut the scarf tip flat for 7 to 12 frames in every move to or from Working, also in the accepted 060 clips. Those moves are now 864 wide, same scale, pasted at x 156 instead of 196. Anything that uses the pictures must allow for that.
- [Smaller angle check](ANGLES.md) done 30 December. The scarf does not react to the spring up in Working to Attention.

## Rebuild and check

```
python work/working/starts.py out back towork toquiet     # moves with Working; finished ones are kept
python work/working/lay_all.py                            # the others
python work/working/starts_report.py                      # run inside work/working; compares each with the accepted 060
python work/working/review.py render|film|chains
```

All of these can be stopped and started again.
