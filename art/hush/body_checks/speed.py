"""Consecutive-frame angular speeds. Run in background Blender for a rig-only diagnostic."""
import json
import math
from pathlib import Path
import sys


LIMIT = 450.0  # degrees/second, equivalent to 15 degrees per 30 fps frame


def turn_degrees(a, b):
    # Normalize in double precision. Opposite quaternion signs represent the same pose.
    cosine = math.fsum(x*y for x, y in zip(a, b)) / (math.hypot(*a)*math.hypot(*b))
    if not math.isfinite(cosine):
        raise ValueError("Invalid joint rotation")
    return math.degrees(2*math.acos(min(1, abs(cosine))))


def angular_speed(name, previous, current, fps):
    if name.endswith(".turn_deg"):
        return current * fps
    if name.endswith(".elbow_angle_deg"):
        return abs(current - previous) * fps
    return None


def main():
    import bpy
    if not bpy.app.background:
        raise RuntimeError("Background Blender only")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from capture import skeleton

    target, mode = sys.argv[sys.argv.index("--")+1:]
    if mode not in ("once", "loop"):
        raise ValueError("Specify once or loop")
    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base
    previous = {}
    results = []
    frames = list(range(scene.frame_start, scene.frame_end+1))
    last = None
    for frame in ([scene.frame_end] if mode == "loop" else []) + frames:
        scene.frame_set(frame)
        dg = bpy.context.evaluated_depsgraph_get()
        _, values = skeleton(scene, dg, previous)
        rig = scene.objects["22 | Body rig"].evaluated_get(dg)
        flex = {}
        for side in "LR":
            h, e, w = (rig.matrix_world @ rig.pose.bones[f"{part}.{side}"].head
                       for part in ("Shoulder", "Elbow", "Hand"))
            values[f"arm.{side}.elbow_angle_deg"] = math.degrees((h-e).angle(w-e))
            flex[side] = 180 - values[f"arm.{side}.elbow_angle_deg"]
        if last is not None:
            speeds = {}
            for name, value in values.items():
                speed = angular_speed(name, last[name], value, fps)
                if speed is not None:
                    speeds[name] = speed
            results.append(dict(pair=[before, frame], flex_from=last_flex, flex_to=flex,
                                deg_s=speeds, flagged=[n for n,s in speeds.items() if s > LIMIT]))
        last, before, last_flex = values, frame, flex
    with Path(target).open("x", encoding="utf8") as output:
        json.dump(dict(source=bpy.data.filepath, fps=fps, mode=mode, limit=LIMIT, pairs=results),
                  output, indent=2, allow_nan=False)


if __name__ == "__main__":
    main()
