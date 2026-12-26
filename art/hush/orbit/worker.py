"""Run only through capture.py. Never save the scene."""
import hashlib
import json
from math import cos, radians, sin
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def renderable(layer):
    if layer.exclude or layer.collection.hide_render:
        return
    for obj in layer.collection.objects:
        if obj.type in {"CURVE", "FONT", "MESH", "SURFACE", "META"} and not obj.hide_render:
            yield obj
    for child in layer.children:
        yield from renderable(child)


def framing(scene, frames):
    # One stationary orbit for the sequence. Include costume and props in the bounds.
    scene.frame_set(frames[0])
    rig, = [o for o in scene.objects if o.type == "ARMATURE"
            and {"Shoulder.R", "Shoulder.L"} <= set(o.pose.bones.keys())]
    bones = rig.pose.bones
    center = rig.matrix_world @ ((bones["Shoulder.R"].head + bones["Shoulder.L"].head) / 2)
    radius = 0
    for f in frames:
        scene.frame_set(f)
        graph = bpy.context.evaluated_depsgraph_get()
        for obj in renderable(bpy.context.view_layer.layer_collection):
            ev = obj.evaluated_get(graph)
            matrix = ev.matrix_world
            for corner in ev.bound_box:
                radius = max(radius, (matrix @ Vector(corner) - center).length)
    if not radius:
        raise ValueError("Empty render bounds")
    return center, radius * 2.1


def camera_for(scene, center, scale):
    cam = bpy.data.objects.new("Orbit diagnostic", bpy.data.cameras.new("Orbit diagnostic"))
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = scale
    cam.data.clip_end = scale * 5
    r = scene.render
    r.engine = "BLENDER_WORKBENCH"
    r.use_freestyle = r.use_compositing = r.use_sequencer = r.use_border = False
    r.use_stamp = r.use_multiview = False
    r.resolution_x = r.resolution_y = 1024
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.resolution_percentage = 100
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.compression = 15
    r.film_transparent = False
    scene.display.render_aa = "5"
    shade = scene.display.shading
    shade.light = "STUDIO"
    shade.color_type = "MATERIAL"
    shade.show_cavity = shade.show_object_outline = True
    shade.cavity_type = "WORLD"
    return cam


def capture(candidate, out):
    if not bpy.app.background or bpy.app.version[:2] != (4, 3):
        raise RuntimeError("Requires background Blender 4.3")
    job = json.loads((out / "job.json").read_text(encoding="utf8"))
    bpy.ops.wm.open_mainfile(filepath=candidate, load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    start, end = scene.frame_start, scene.frame_end
    frames = job.pop("frames") or list(range(start, end + 1))
    if frames[0] < start or frames[-1] > end:
        raise ValueError(f"Frames outside playback {start}..{end}")
    job.update(simplify=scene.render.use_simplify,
               render_subdivision_limit=scene.render.simplify_subdivision_render,
               viewport_subdivision_limit=scene.render.simplify_subdivision)
    center, scale = framing(scene, frames)
    cam = camera_for(scene, center, scale)
    job.update(start=start, end=end, fps=scene.render.fps / scene.render.fps_base,
               center=list(center), ortho_scale=scale, blender=bpy.app.version_string)
    meta = out / "camera.json"
    if meta.exists() and json.loads(meta.read_text(encoding="utf8")) != job:
        raise ValueError("Camera or Blender changed. Choose a fresh directory.")
    meta.write_text(json.dumps(job, indent=2), encoding="utf8")
    images = []
    for f in frames:
        scene.frame_set(f)
        scene.camera = cam
        folder = out / f"f{f:05d}"
        folder.mkdir(exist_ok=True)
        checks = folder / "hashes.json"
        saved = json.loads(checks.read_text(encoding="utf8")) if checks.exists() else {}
        for el in (-30, 0, 30):
            for az in range(0, 360, 15):
                path = folder / f"a{az:03d}_e{el:+03d}.png"
                sha = saved.get(path.name)
                if not sha or not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
                    a, e = radians(az), radians(el)
                    ray = Vector((sin(a)*cos(e), -cos(a)*cos(e), sin(e)))
                    cam.location = center + ray * scale * 2
                    cam.rotation_euler = ray.to_track_quat("Z", "Y").to_euler()
                    temp = folder / "render.png"
                    scene.render.filepath = str(temp)
                    if "FINISHED" not in bpy.ops.render.render(write_still=True):
                        raise RuntimeError(f"Render failed at {f}, {az}, {el}")
                    temp.replace(path)
                    sha = saved[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
                    tmp = checks.with_suffix(".tmp")
                    tmp.write_text(json.dumps(saved), encoding="utf8")
                    tmp.replace(checks)
                images.append(dict(frame=f, azimuth=az, elevation=el,
                                   path=path.relative_to(out).as_posix(), sha256=sha))
    (out / "pending.json").write_text(json.dumps(dict(job, images=images), indent=2), encoding="utf8")


if __name__ == "__main__":
    source, directory = sys.argv[sys.argv.index("--") + 1:]
    capture(source, Path(directory))
