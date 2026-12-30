# Hush moves as number sheets

28 December 2026. A sheet holds the numbers for one move. `build.py` turns it into a new Blender scene. No Kling, outside service or extra install is needed.

[desk-lift.json](desk-lift.json) is the Quiet to Attention lift the user accepted, with the approved buckle raise. Use it as the example of lively timing.

```powershell
& "C:/Program Files/Blender Foundation/Blender 4.3/blender.exe" -b --factory-startup --disable-autoexec --python-exit-code 1 -P build.py -- desk-lift.json work/new-name.blend
```

## What the numbers mean

Frames are Blender frames at 30 a second. Pairs are `[frame, value]`.

| Part | Meaning |
|---|---|
| `hand` | When the dip and lift start, how far it dips and overshoots, top speed in degrees a frame, how gently it starts and stops, how the wrist roll is spread |
| `arm.poses` | Joint values for the four arm poses. `pose_places` says how far along the lift each falls |
| `head.clock`, `body.clock` | `[new frame, source frame]`. Steep parts are bursts and flat parts are holds |
| `head.level`, `head.nod`, `body.lean` | Added head tilt in degrees and sideways lean in scene units |
| `eyes` | Blink, wide, squint and gaze |
| `scarf` | Wave length in frames, size, lag between tails, fade at both ends |
| `limits` | The builder refuses a move that turns faster than this. The technical screen blocks above 15 degrees a frame |

## Checks

- **Same motion:** compared with [version 3](../timing-03/README.md) on all 43 frames, the hand differs by at most 0.02 pixels. Surfaces on six sampled frames differ by at most 0.0003 units. The poses are rounded in the sheet.
- **Simple edit:** changing `lift_start` from 135 to 137 delays the lift by two frames and stays within the speed limit. It was measured, not rendered or watched. Eyes, head and body have their own frames, so move those too when a hold should affect the whole character.

## Limits

- The builder makes one kind of move: his left arm (screen right) going from Quiet to a raised pose. The start and end must match the source scene, and head and body motion are retimed from that scene.
- Landed goes up, pulls down, rebounds and returns to Quiet, so it has [its own sheet and builder](LANDED.md).
- A passing build says nothing about whether a move feels lively. The user judges that at normal speed. No move has yet been written without studying a Kling clip first.
- Every new move still needs the technical screen, rendering, the ink check and the [Hush workflow](../../WORKFLOW.md).

## Motion sheet

Make one for every new rough and read it before showing the user. An agent sees stills, so this is how it notices extra pumps, even speeds, missing holds and stutters. It does not show whether a move feels good; the user judges that at normal speed.

1. `blender -b --factory-startup --disable-autoexec SCENE.blend --python-exit-code 1 -P motion_export.py -- work/motion-N.json FIRST LAST` (about 50 s, exact positions, changes nothing).
2. `python motion_sheet.py work/motion-N.json CLIP.mp4 OUT.png [KLING.mp4]` (about 10 s). It also prints every change of direction and every downward fist stroke, with the share of the drop on each frame. A stroke marked EASED spreads over many frames; a hit puts most of the drop into one.

Compare that list with the move sheet and tell the user about any stroke they did not ask for. Kling is tracked by colour and set up for Landed's raised hand only. Tested on our own clip, the tracker was typically 2 px off.
