# Quiet to Attention, version 3: buckle raised

28 December 2026. Same motion as [version 2](../timing-02/README.md), which the user accepted. Only the buckle differs. The user approved the raised buckle ("Yes, keep it"). Not a production render. The master is unchanged.

- [Version 2 and version 3 with the buckle enlarged](Buckle-before-after.mp4)
- [Version 3 alone](Quiet-to-Attention-v3.mp4), 191 frames, 6.4 s
- [Before and after stills](Buckle-before-after.png)

## What was wrong

The strap did not cover the gold. The thin inner ink line on the buckle's upper-right side disappeared on frames 133 to 146 and again late in Attention, because that edge of the rim sat just below the leather as seen by the camera. The earlier note about the strap covering the rim was mistaken.

## Fix

`build.py` moves the buckle 0.012 units straight out from the strap in all 300 stored shapes. At 0.010 the edge first clears the leather. At 0.015 the buckle lifts off the strap.

## Checks

- `edge.py`, every frame: no buckle outline is hidden by the strap, and the buckle still touches the strap.
- Bones are identical to version 2. On the sampled frames only the buckle moved. Across all 191 pictures nothing changed outside the area around the buckle.
- Both joins match. The technical screen passes for all three parts.
- The body comparison with the original v6 scenes still lists its earlier findings. Blind viewing, informed review and the orbit have not been run.

The same raise will be needed in other animations that use this belt.

## Check from the screen's own camera

28 December 2026, at the user's request ("yes, just check the screen's own view"). The other angles are postponed until the v6 arms and belt are settled across the animations. They are still required before a final render. An agent looked at all 191 frames as stills with `front.py`, then at close-ups with `front_detail.py`. Motion was not watched.

**No visible fault found** in the body, sleeves, cuffs, glove, blinks, desk or buckle. Where measurements report the collar touching the tunic and the upper scarf tail touching the hood, the close-ups show no cloth cutting through. The scarf hides the first, and the knot and hood edge hide the second. The one-frame changes flagged around the scarf tails follow their fast wave.

**Three ink-line flaws found, now fixed in the [ink-fixed clip](Quiet-to-Attention-v3-ink.mp4)** ([found](Front-check-findings.png), [before and after](Ink-before-after.png)). Each is a few pixels in the finished clip. A visible flaw blocks final approval under the workflow.

1. The line between the two scarf tails breaks beside the knot on 129 to 131 and 144 to 146.
2. The line where the scarf meets the hood, near the sword, breaks into bits from about 236 to the end at 251. This is in the Attention loop, so it would repeat there.
3. A stray dark mark sits under the hood edge on the left from about 110 to 119. This is in Quiet.

Ranges 2 and 3 come from sampled close-ups.

The user asked for a light fix. `ink_fix.py` retouches only the ink pictures on 46 frames (104 to 121, 129 to 131, 144 to 146, 230 to 251) and saves them in `frames-inkfix/`. No scene, colour layer or motion changed, and changes stay within those three small areas. An agent looked at 18 of the 46 frames enlarged. A new Blender render brings the flaws back, so rerun the script or fix the line drawing itself. The positions are set by hand for this clip. The rest of the Quiet and Attention loops is not covered.
