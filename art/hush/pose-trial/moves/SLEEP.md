# Falling asleep and waking up

29 December 2026. First joined version. **Motion accepted by the user ("They work"), not production.** Only stills were seen, not motion. The master and all sleep-katana files are unchanged.

[Player](Sleep-story-player.html) - [clip](Sleep-story-1.mp4), 31 s: Quiet, nodding off, gust, sleep loop, fly gag, sleep loop, gust, waking up, Quiet. Built by `work/working/sleep_film.py`.

- **Nodding off:** the accepted move ([notes](NOD.md)). `nod.py` now holds him asleep 30 frames longer (225-254) so the gust can pass. The accepted frames are identical (checked with `samepose.py`).
- **Gust down:** `gust-b-thin`, cut at its frame 56, starting at move frame 200.
- **Sleep loop and fly gag:** the locked m9 frames, with the two m9-lining frames. Nothing changed.
- **Gust back:** the same frames mirrored, so the wind blows the other way. No new petals were drawn.
- **Waking up (new, `nod.py -- wake 060`), 171 frames:** still asleep while the petals clear (0-34), the head comes up a little with half-open lids, sags again, a soft stretch with closed eyes (92-120), a slow blink, then Quiet at 168. Gentle on purpose: see the user's rule in [NOD.md](NOD.md).

## Checked

- At both cuts the petals hide every pixel that differs between the two scenes.
- Waking up: nothing touches. It ends within .004 units of Quiet.
- Body check: no findings on waking up, or on nodding off up to loop frame 298 (move frame 237, already asleep).
- Not done: other start points, angle check. **Finished version, look approved 30 December ("ok approved"), not production:** [player](Sleep-story-finished-player.html), `work/working/finals_sleep.py`; both gust cuts still hide every changed pixel. The sleep parts keep their slightly darker outline.
- The night background is used throughout. The app fades day and night by itself.
