"""Frame-local checks against a matched Landed pose. All lengths are world units."""

import math

import numpy as np
from mathutils import Vector


_SIZE = (.10, .015)
_JOIN = (0, .04)
_SIDES = {"L": ".001", "R": ""}
_RIM = ("left", "left_front", "front", "right_front",
        "right", "right_back", "back", "left_back")
_BOOTS = {"upper": "Boot upper", "cuff": "Folded boot cuff", "sole": "Sole"}

# Section origin lies on the posed bone, offset along bone Y in world units.
# Cast out from inside to avoid picking the silhouette of the hands or props.
_SECTIONS = {
    "torso.chest": ("Tunic", "Torso", .70),
    "torso.ribs": ("Tunic", "Torso", .45),
    "torso.waist": ("Tunic", "Torso", .10),
    "hips.tunic": ("Tunic", "Pelvis", 0),
    "hips.lining": ("Tunic lining", "Pelvis", -.10),
    "hips.hem": ("Tunic", "Pelvis", -.20),
}
RULES = {"hips.span": _SIZE, "torso.pelvis_to_neck": _SIZE}
for sector in _RIM:
    RULES[f"hips.hem.drop.{sector}"] = _JOIN
for side, suffix in _SIDES.items():
    for part, bone, shift in (("thigh", "Thigh", .23), ("knee", "Shin", 0),
                              ("calf", "Shin", .20)):
        _SECTIONS[f"leg.{side}.{part}"] = ("Trouser" + suffix, bone + "." + side, shift)
    for key in ("hip_overlap", "cuff_overlap", "upper_cuff_overlap", "upper_sole_overlap"):
        RULES[f"leg.{side}.{key}"] = _JOIN
    for part in _BOOTS:
        for size in ("width", "length", "height"):
            RULES[f"boot.{side}.{part}.{size}"] = _SIZE
        for coord in "xyz":
            RULES[f"boot.{side}.{part}.ankle_{coord}"] = _JOIN
    for key in ("ground_z", "top_z", "world_x", "world_y"):
        RULES[f"boot.{side}.sole.{key}"] = (0, .015)

# Lateral rays at chest level enter the continuous sleeves. Sample both front
# diagonals instead. The leg local X axis runs roughly front to back.
_OPEN = {"torso.chest", "torso.ribs"}
for section in _SECTIONS:
    RULES[section + ".depth"] = _SIZE
    if section in _OPEN:
        RULES[section + ".front_left"] = RULES[section + ".front_right"] = _SIZE
    else:
        RULES[section + ".width"] = _SIZE
    RULES[section + ".min_radius"] = (.14, .02)
    RULES[section + ".off_center"] = (0, .05)


def _points(mesh):
    verts = mesh.data.vertices
    points = np.empty((len(verts), 3), dtype=np.float32)
    verts.foreach_get("co", points.ravel())
    transform = np.asarray(mesh.matrix_world)
    return points @ transform[:3, :3].T + transform[:3, 3]


def _section(result, name, mesh, frame, shift):
    # Pose matrices are orthonormalized before measuring. Nonuniform object
    # scales are retained when converting each ray hit back into world space.
    world = mesh.matrix_world
    try:
        local = world.inverted()
    except ValueError:
        return
    center = frame.translation + shift * frame.col[1].xyz
    # The tunic has a gap on the exact front centerline. A ray through it
    # can miss entirely or first strike the crossed sleeve in front of it.
    if name in _OPEN:
        center += .01 * frame.col[0].xyz
    origin = local @ center
    radii = {}
    for i in range(16):
        if name in _OPEN and i % 8 in (0, 1, 7):
            continue
        angle = i * math.pi / 8
        direction = frame.to_3x3() @ Vector((math.cos(angle), 0, math.sin(angle)))
        hit, point, _, _ = mesh.ray_cast(origin, local.to_3x3() @ direction)
        if not hit:
            return
        radii[i] = (world @ point - center).length
    result[name + ".min_radius"] = min(radii.values())
    result[name + ".off_center"] = max(
        abs(radii[i] - radii[i + 8]) / 2 for i in radii if i < 8
    )
    if name.startswith("leg."):
        result[name + ".depth"] = radii[0] + radii[8]
        result[name + ".width"] = radii[4] + radii[12]
    else:
        result[name + ".depth"] = radii[4] + radii[12]
        if name in _OPEN:
            result[name + ".front_left"] = radii[2]
            result[name + ".front_right"] = radii[6]
        else:
            result[name + ".width"] = radii[0] + radii[8]


def _relative(points, frame):
    return (points - np.asarray(frame.translation)) @ np.asarray(frame.to_3x3())


def _foot(result, side, suffix, meshes, frames):
    ankle = frames.get("Ankle." + side)
    if ankle is None:
        return
    bounds = {}
    for part, obj in _BOOTS.items():
        if obj + suffix not in meshes:
            continue
        world = _points(meshes[obj + suffix])
        local = _relative(world, ankle)
        low, high = local.min(axis=0), local.max(axis=0)
        bounds[part] = low[2], high[2]
        key = f"boot.{side}.{part}."
        for axis, size in enumerate(("width", "length", "height")):
            result[key + size] = high[axis] - low[axis]
            result[key + "ankle_" + "xyz"[axis]] = (high[axis] + low[axis]) / 2
        if part == "sole":
            result[key + "ground_z"] = world[:, 2].min()
            result[key + "top_z"] = world[:, 2].max()
            result[key + "world_x"], result[key + "world_y"] = (
                world[:, :2].min(axis=0) + world[:, :2].max(axis=0)
            ) / 2

    key = f"leg.{side}."
    if "upper" in bounds and "sole" in bounds:
        result[key + "upper_sole_overlap"] = bounds["sole"][1] - bounds["upper"][0]
    if "upper" in bounds and "cuff" in bounds:
        result[key + "upper_cuff_overlap"] = bounds["upper"][1] - bounds["cuff"][0]
    if "Trouser" + suffix in meshes:
        leg = _points(meshes["Trouser" + suffix])
        if "cuff" in bounds:
            result[key + "cuff_overlap"] = bounds["cuff"][1] - _relative(leg, ankle)[:, 2].min()
        if "Thigh." + side in frames:
            result[key + "hip_overlap"] = -_relative(leg, frames["Thigh." + side])[:, 1].min()


def measure(scene, depsgraph):
    result = dict.fromkeys(RULES)
    obj = scene.objects.get("22 | Body rig")
    if not obj or obj.type != "ARMATURE":
        return result
    rig = obj.evaluated_get(depsgraph)
    bones = {bone for _, bone, _ in _SECTIONS.values()} | {"Ankle.L", "Ankle.R", "Neck"}
    frames = {}
    for name in bones:
        bone = rig.pose.bones.get(name)
        if bone:
            pose = rig.matrix_world @ bone.matrix
            frame = pose.to_quaternion().to_matrix().to_4x4()
            frame.translation = pose.translation
            frames[name] = frame
    objects = {mesh for mesh, _, _ in _SECTIONS.values()}
    objects.update(obj + suffix for obj in _BOOTS.values() for suffix in _SIDES.values())
    meshes = {}
    for name in objects:
        obj = scene.objects.get(name)
        if obj and obj.type == "MESH" and not obj.hide_render:
            evaluated = obj.evaluated_get(depsgraph)
            if evaluated.data.polygons:
                meshes[name] = evaluated

    for name, (mesh, bone, shift) in _SECTIONS.items():
        if mesh in meshes and bone in frames:
            _section(result, name, meshes[mesh], frames[bone], shift)
    for key, a, b in (("hips.span", "Thigh.L", "Thigh.R"),
                      ("torso.pelvis_to_neck", "Pelvis", "Neck")):
        if a in frames and b in frames:
            result[key] = (frames[a].translation - frames[b].translation).length
    if "Tunic" in meshes and "Pelvis" in frames:
        local = _relative(_points(meshes["Tunic"]), frames["Pelvis"])
        sectors = np.rint(np.arctan2(local[:, 2], local[:, 0]) * 4 / math.pi) % 8
        for i, sector in enumerate(_RIM):
            heights = local[sectors == i, 1]
            if heights.size:
                result["hips.hem.drop." + sector] = -heights.min()
    for side, suffix in _SIDES.items():
        _foot(result, side, suffix, meshes, frames)
    return {k: float(v) if v is not None and math.isfinite(v) else None for k, v in result.items()}
