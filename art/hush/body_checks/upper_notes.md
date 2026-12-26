# Upper-body checks for Hush 22

`upper.py` reads the evaluated frame of the Landed rig. The runner supplies matched frames and subdivision settings. Compare scenes with the same intended framing, expression, costume, timing and mesh resolution. A change in those inputs can legitimately trigger review.

## What is measured

- For 27 pieces, `upper.<part>.center_{x,y,z}` is the mean vertex position in the attachment bone's rotating frame. The frame origin follows the bone head. `span_{x,y,z}` measures the extents on those axes. Inherited scale remains measurable. `max_edge` measures the longest evaluated mesh edge in scene units. The masks, hood, eyes, neck lining, scarf tails, satchel, straps, buckle and sheathed sword have separate keys. See `PARTS` for exact names.
- `upper.<part>.intersects.<other>` records 68 selected triangle-surface intersections, including both gloves against the head and costume. A change in either direction matters. For example, an eye should intersect the face opening and remain clear of the wrap. The front and rear straps already touch the tunic at frame 168 in both scenes.
- Starting review thresholds are 0.04 scene units for center movement, the larger of 12% or 0.02 units for span changes, the larger of 25% or 0.015 units for the longest edge, and any change in intersection state. Missing, individually render-hidden or unusable surfaces leave affected metrics unavailable.

## Sensitivity checks

In Blender 4.3 background mode with subdivision capped at zero, both Landed scenes yielded 257 finite values at sampled frames including 1, 168 and 298. On the recovered scene at frame 168, temporary in-memory changes separately triggered the following findings.

| Change | Finding |
| --- | --- |
| Move Calm eye 0.22 units along negative local Y | Lost eye-to-face contact |
| Scale Face wrap by 1.35 | Longer edges, changed extents and contact with both eyes |
| Move windward scarf one unit along negative X | Lost contact with knot |
| Scale front strap by 1.5 | Longer edges and lost contact with satchel |
| Move flap or sword tip one unit along X | Lost contact with bag or grip, respectively |
| Hide Calm eye.001 from render | All 11 affected values unavailable |
| Move a hood surface point to each glove's bounding-box center in turn | Both corresponding glove-to-hood checks switched from 0 to 1 |

The first six cases restored the entire original measurement dictionary exactly after reversal. These background probes saved no scene changes. Use the paired runner's report for route-wide results.

## Limits

These are comparisons against a reference. Shared defects can pass. Boolean surface contacts do not quantify depth, detect full containment or distinguish a small existing intersection from a larger one. Longest edges and spans can miss localized stretching, twisting, changes in shading and problems visible only in projection. The check excludes individual hood stitches, the render-disabled unsheathed prop and writing props. Collection visibility and the final render are outside its scope. Use camera review and the route's prop checks alongside these measurements.
