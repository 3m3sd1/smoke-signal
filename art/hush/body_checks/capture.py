"""Read-only Blender worker. Invocation is managed by run.py."""
import sys
from pathlib import Path
import json
import importlib
import time

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from speed import turn_degrees


def skeleton(scene, dg, previous):
    rig = scene.objects["22 | Body rig"].evaluated_get(dg)
    bones = rig.pose.bones
    rules, values = {}, {}

    def add(name, value, tolerance):
        rules[name] = (0, tolerance)
        values[name] = value

    for name in ("Pelvis", "Torso", "Neck", "Head", "Scarf.high", "Scarf.low", "Satchel",
                 *(part + "." + side for side in "LR"
                   for part in ("Shoulder", "Elbow", "Hand", "Thigh", "Shin", "Ankle", "Hem"))):
        b = bones[name]
        key = "rig." + name + "."
        scale = b.matrix.to_scale()
        add(key+"length_ratio", (b.tail-b.head).length / b.bone.length, .025)
        add(key+"scale_spread", max(scale)-min(scale), .025)
        add(key+"rest_scale_error", max(abs(s-1) for s in scale), .025)
        parent = bones["Torso"] if name.startswith("Shoulder.") else b.parent
        if parent:
            socket = parent.matrix @ parent.bone.matrix_local.inverted() @ b.bone.head_local
            add(key+"socket", (b.head-socket).length, .05)
        q = b.matrix.to_quaternion()
        add(key+"turn_deg", 0 if name not in previous else turn_degrees(previous[name], q), 15)
        previous[name] = q.copy()
    return rules, values


def main():
    if not bpy.app.background:
        raise RuntimeError("Background Blender only")
    target, groups, mode, loop = sys.argv[sys.argv.index("--")+1:]
    modules = {g: importlib.import_module(g) for g in groups.split(",") if g != "rig"}
    scene = bpy.context.scene
    native = [scene.render.use_simplify,scene.render.simplify_subdivision]
    if mode == "matched":
        scene.render.use_simplify = True
        scene.render.simplify_subdivision = 0
    frames, rules, previous = [], {}, {}
    if loop == "loop":
        scene.frame_set(scene.frame_end)
        skeleton(scene, bpy.context.evaluated_depsgraph_get(), previous)
    start = time.monotonic()
    for f in range(scene.frame_start, scene.frame_end+1):
        scene.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        values = {}
        if "rig" in groups.split(","):
            rules, values = skeleton(scene, dg, previous)
        for group, mod in modules.items():
            sample = mod.measure(scene, dg)
            if not sample or sample.keys() != mod.RULES.keys() or sample.keys() & values.keys():
                raise ValueError((group, f, sample.keys() ^ mod.RULES.keys()))
            rules.update(mod.RULES)
            values.update(sample)
        if not frames:
            names = sorted(values)
        if values.keys() != set(names):
            raise ValueError("Metric coverage changed during capture")
        frames.append([None if values[k] is None else float(values[k]) for k in names])
        if len(frames)%30 == 0 or len(frames)==1:
            print("FRAME", f, len(names), round(time.monotonic()-start,2), flush=True)
    payload = dict(start=scene.frame_start, end=scene.frame_end, fps=scene.render.fps/scene.render.fps_base,
                   loop=loop=="loop", mode=mode, native=native, blender=bpy.app.version_string,
                   names=names, rules=rules, frames=frames)
    Path(target).write_text(json.dumps(payload, allow_nan=False),encoding="utf8")


if __name__ == "__main__":
    main()
