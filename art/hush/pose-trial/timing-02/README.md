# Livelier Quiet to Attention, version 2

28 December 2026. The user accepted the motion ("version 2 works"). The detailed review and orbit have not been run, and this is not a production render. The master and earlier studies are unchanged. Follows [version 1](../timing-01/README.md), which the user rejected: still too stiff, slow and stuttering hand, less expressive eyes.

- [Version 1, version 2 and Kling A](Side-by-side.mp4)
- [Version 2 alone](Quiet-to-Attention-v2.mp4), 191 frames, 6.4 s
- [Side by side at one third speed, lift only](Side-by-side-slow.mp4)

| Note | Cause found in version 1 | Version 2 |
|---|---|---|
| Stiff | The body slid at one steady speed throughout | Body moves with the head (123–131), holds, then moves with the arm (139–149). It leans away and the head dips just before the lift |
| Hand stutters | Turning speed dropped mid-lift (12, 9, 9, 14 degrees per frame) at the exact middle poses | One even speed all the way up, about 14 degrees per frame |
| Hand slow | Peaked at 11 pixels per frame, over about 17 frames | Peaks at 17, over about 12 frames (136–148) |
| Eyes | One 3-frame blink, then an unchanged stare | Longer first blink, face level to the viewer, a glance toward the hand, a narrowed look and second blink during the lift, then wide open |

## Differences from the approved poses

Poses 1 and 4 are exact, and both joins match. The arm swings through poses 2 and 3, but the wrist roll is spread over a longer time, so neither middle pose is exact on any frame. Body and head also differ in the middle.

## Checks

- Technical screen passes for all three parts. The belt gap stays constant on all 191 frames.
- Kling's hand is faster still. Matching it would exceed the 450° per second screening limit, which needs a decision by the user.
- Known contacts remain: collar and tunic, upper scarf tail and hood. The strap still overlaps the buckle rim on a few frames.
- Agents checked ordered stills only. Blind viewing, full review and the orbit have not been run.

Rebuild with `build.py`, `check.py`, `screen_all.py`, `render_all.py` and `finish.py`. Quiet and Attention frames come from version 1.
