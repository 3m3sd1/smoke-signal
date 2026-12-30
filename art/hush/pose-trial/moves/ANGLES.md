# Smaller angle check of the desk moves

30 December 2026. The user chose this instead of the key-pose orbit ("yes, do the smaller check"), for these moves only. The [orbit rule](../../orbit/README.md) is unchanged, and `check_review.py` will not accept this as an orbit.

**What was looked at:** nine moves at one start point each, 47 poses, 8 directions, 376 pictures, all viewed as stills. Poses were picked from the body measurements before any picture was seen (`angles_pick.py`), plus the raised fist, slam, jump and landing of Landed. Pictures and sheets: `work/working/angles/`. A second pass measured which parts cut into each other and whether the app's camera sees that spot (`angles_cut2.py`, `angles_who.py`).

**Result: nothing new is visible from the front.** Arms, elbows, wrists, cuffs, hands, boots, face, strap and buckle look sound from every side. Four faults show only from other angles ([picture](Angle-findings.png)).

| ID | Fault | Where | From the front |
|---|---|---|---|
| OFF-1 | The robe's front lower corner crumples into a ragged point | Deepest lean over the desk, moves to and from Working (097 frame 132, 099 frame 113, 079 frame 93, 060 frame 95). Also why the body check cannot read the hem there | Hidden behind the scroll and desk |
| OFF-2 | The scarf gapes behind the neck and shows its hollow inside | Head hanging forward: nodding off from about frame 256 and asleep, first part of waking up | Hidden behind the head |
| OFF-3 | The sword handle sinks up to .19 units into the back of the hood | Working to Attention, all 15 start points, 4 or 5 frames as he springs up (move frames 33 to 37). On no other move: measured on every frame of all 73 scenes | Hidden behind the head |
| OFF-4 | The satchel's back sinks into the robe | Reaching for the pot (097 frame 119, 099 frames 124 and 135, 079 frames 105 and 114, 060 frame 82) | Looks like a satchel resting on the robe |

The user saw these four and approved the moves for the app on 30 December ("Yes, approve"). These do not hold up the front-view clips. They are open faults of the shared rig: fix them before any animation that shows him from the side or back, and before a rig or master change.

**Not covered:** the other start points (except OFF-3, measured on all), poses between the chosen ones, motion from other angles.
