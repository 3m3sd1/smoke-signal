# Livelier Quiet to Attention, with the belt fixed

28 December 2026. Test clip for the user to watch. Not approved and not a production render. The master, the original scenes and the four approved poses are unchanged.

- [Normal speed](Quiet-to-Attention-lively.mp4), 191 frames, 6.4 s
- [Beside the earlier Blender clip and Kling A](Side-by-side.mp4)
- [Same, one third speed, lift only](Side-by-side-slow.mp4)

**User verdict, 28 December: still too stiff. Not accepted.**

Likely cause, measured afterwards: the body still slides at one steady speed. From 129 to 162 the head drifts right about 20 pixels at an even 0.6 pixels per frame, and the buckle drifts the same way. Kling's body moves in bursts. In A the head shifts about 13 pixels with the head turn (126–132), holds, and the chest shifts again with the arm lift (143–150). A also dips the head about 3 pixels and blinks just before the lift, with the hips leaning the other way. This build kept the body on its original clock, so none of that is present.

## What changed

| Blender frame | What happens |
|---|---|
| 120 | Approved pose 1. Same start as before |
| 121–130 | Head comes up, with the blink on the way. It used to finish near 136 |
| 122–133 | Hand sinks about 8 pixels and waits |
| 137 | Arm in approved pose 2 (was 134) |
| 146 | Arm in approved pose 3 (was 148) |
| 151–152 | Hand goes about 8 pixels too high |
| 162 | Settled in approved pose 4. Same end as before |

- **Hand speed** peaks at about 11 pixels per frame, against about 8 before.
- **Scarf tails** wave about once every 15 frames, dying away before the Attention part. The earlier lift also snapped the scarf back for one frame at 134 and 148. That is gone.
- **Belt** follows the body on every frame, 61–251.
- **Poses 2 and 3** are exact for the arm relative to the body. The body, breathing and scarf keep their own clock, and the head differs by up to 1.4°.

## Checks

- Joins at 120 and 162 match in all visible geometry.
- The technical screen passes for all three parts. A first version was blocked because the forearm turned too fast (about 640° per second, limit 450), so the lift was spread over more frames.
- The whole-body comparison lists the intended timing changes. The upper scarf tail also touches the hood from 128 instead of 133, because the head rises sooner. The known collar and tunic contact is unchanged.

## Open

- The small overlap of strap and buckle rim near 137–146 is not fixed. It needs the buckle raised slightly, which is a costume change to show first.
- The scarf wave stops at the join because the Attention part is unchanged. A production version could carry it on.
- No motion was watched by an agent. Blind viewing, full review and the orbit have not been run.

## Rebuild

`run_checks.py --build`, then `screen_all.py NAME`, `render_all.py NAME frames` and `finish.py`. All timing values are at the top of `build.py`. The final screens are `work/screen-a-quiet.json`, `work/screen-b-bridge.json` and `work/screen-a-attention.json`.
