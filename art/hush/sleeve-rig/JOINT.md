# Hush 22 · elbow definition

[Approved master](../Hush-22.blend) · [Verified v2 copy](Hush-22-Joint-Sleeves.blend) · [Editable Landed demo](Landed-Joint-Sleeves.blend) · [4-second motion proof](Sleeves-v1-v2.mp4) · [Matched detail sheet](Joint-detail.png)

The screenshot matches Landed frame 183. The original sleeve followed the elbow but folded through the shoulder opening. [Version 1](README.md) cleared those intersections by spreading a smooth arc across the garment. Its strongest change of direction moved toward the shoulder. The fabric lost the distinction between the upper arm and forearm.

## Shared rule

The **Sleeves | Joint bend** modifier reads the current shoulder, elbow and hand bone heads for each arm through Blender transform drivers. It converts those positions to tunic space, constructs an upper-arm guide, a padded corner at the elbow and a forearm guide pointing into the cuff. The solver limits how far the earlier clearance curve may shift those guides. As the arm folds and there is room to turn, the allowed displacement at the elbow and forearm shrinks to zero. The support curve can still shape the attachment and help with looser reaches. Local width can reduce by up to 8.5% at the turn in addition to the short-span taper. Both cuff loops stay on their original bones.

This is a garment rule. It leaves the animator's bone keys intact. The modifier uses no camera, frame number, baked elbow samples or action lookup. For new clips, start with a copy of the approved master. For legacy takes without the joint modifier, apply [elbows.py](elbows.py) to the original source. Its sibling [sleeves.py](sleeves.py) supplies the attachment frame, garment coordinates and surface finishing. A legacy Sleeve.L helper still drives its existing cuff, so maintain its alignment with Elbow.L when editing such a take.

## Measurements

At the 96.3° bend on frame 183, the turn at the garment's elbow increased from 17.9° to 68.9°. The adjoining spans turn 13.5° and less than 0.1°. Forearm direction error fell from 39.1° to 2.0°. The measured bend segment passes within 0.001 Blender units of the bone pivot. The shoulder-side span retains a 32° difference from the actual upper arm to bridge the sewn socket. The [side angle](work/pump/joint-side/183.png) shows the separation from the coat.

[The shape check](checks/joint_shape.py) evaluates 147 stored poses and 105 bilateral sweep steps, giving 504 arm samples. [The guard](checks/guard_joint.py) evaluates the resulting ring centers independently of the node controls. It reports crossings and checks the elbow gap, bone directions, local turn and surrounding turns. For clear bends of at least 80° with at least one sleeve diameter between armhole and cuff, the local turn must be stronger than either neighboring turn and between 35° and 120°. The elbow gap must be at most 0.10 Blender units. Upper arm error must be at most 55°, and forearm and wrist errors at most 15°. These are garment review tolerances for this character.

[Version 2](checks/Joint-shape.json) passed all 34 deep bends with room. [Version 1](checks/Live-shape.json) failed both shape checks in each of those samples. The [review list](work/guard.log) keeps 18 cases visible. Ten entry or release samples have upper-arm directions over 65° from the translated skeleton while the socket stays sewn to the chest. Two compact right-angle holds have less than one sleeve diameter of available space. Six extreme short reaches or raised 115° holds retain contact with the body. The guard does not certify these poses. It can compare future results to the stored report and fail on new crossings or upper-axis warnings.

[The finished takes](work/joint-finished.log) were checked at proof subdivision on the original desk setups. [Level 2 checks](work/joint-level2.log) repeated 169, 183, 194, 198 and 200. The free sleeve keeps cuff contact and clears the tested body, costume, glove and desk surfaces on those five frames. The sewn shoulder region still intersects the strap. Existing settled strap contacts and Writing folds and scarf contacts remain. [Reopening the demo](work/reload-joint.log) reproduced the in-memory bones and finished sleeve coordinates at six frames.

## Reproduce

Run in this folder using Blender 4.3.2 and the same Python, OpenCV and FFmpeg environment as the first proof. The proof uses the original skinning and v1 captures kept in work. The v1 rendering commands in [README.md](README.md) recreate those if needed.

```powershell
$b = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
& $b -b --factory-startup --python-exit-code 1 -P elbows.py -- ../Hush-22-before-joint-sleeves.blend work/Rebuilt-Joint-Sleeves.blend
& $b -b --factory-startup --python-exit-code 1 -P elbows.py -- ../landed/rounded/Landed-from-Quiet.blend Landed-Joint-Sleeves.blend
& $b -b --factory-startup --python-exit-code 1 -P checks/joint_shape.py -- Hush-22-Joint-Sleeves.blend work/recheck.json
python -B checks/guard_joint.py work/recheck.json checks/Joint-shape.json
& $b -b --factory-startup --python-exit-code 1 -P contacts.py -- --joint 1 0 pump,trial,wave,writing,quiet
& $b -b --factory-startup --python-exit-code 1 -P contacts.py -- --joint 2 0 pump 169 183 194 198 200
& $b -b --factory-startup --python-exit-code 1 -P proof.py -- --joint pump joint
& $b -b --factory-startup --python-exit-code 1 -P proof.py -- --joint trial joint
& $b -b --factory-startup --python-exit-code 1 -P proof.py -- --joint pump joint-side 169 183 198
python -B joint_proof.py
```
