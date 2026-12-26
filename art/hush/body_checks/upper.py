"""Evaluated upper-body geometry for Hush 22, in Blender scene units."""

import numpy as np
from mathutils import Matrix
from mathutils.bvhtree import BVHTree


# Mesh name, attachment bone. R/L refer to the wearer's own sides.
PARTS = {
    "hood": ("Pine hood", "Head"),
    "rim": ("Hood • rolled edge", "Head"),
    "lining": ("Recessed lining", "Head"),
    "face": ("Face opening", "Head"),
    "mask": ("Face wrap", "Head"),
    "eye.R": ("Calm eye", "Head"),
    "eye.L": ("Calm eye.001", "Head"),
    "collar": ("Scarf • bias folds", "Torso"),
    "neck": ("Scarf • pine lining", "Neck"),
    "knot": ("Knot", "Torso"),
    "scarf.high": ("Scarf • windward", "Scarf.high"),
    "scarf.low": ("Scarf • fold", "Scarf.low"),
    "strap.front": ("Crossbody • front", "Torso"),
    "strap.rear": ("Crossbody • rear", "Torso"),
    "buckle": ("Buckle", "Torso"),
    "satchel": ("Satchel", "Satchel"),
    "flap": ("Foldover flap", "Satchel"),
    "stud": ("Brass stud", "Satchel"),
    "stud_rim": ("Stud rim", "Satchel"),
    "sheath": ("Sheath", "Torso"),
    "end": ("Brass end", "Torso"),
    "grip": ("Wrap", "Torso"),
    "motif": ("Diamond motif", "Torso"),
    "tip": ("Tip", "Torso"),
    "guard": ("Gold accent", "Torso"),
    "cap": ("Cap trim", "Torso"),
    "piping": ("Gold piping", "Torso"),
}
CONTACT_ONLY = {"hand.R": "Glove", "hand.L": "Glove.001", "tunic": "Tunic",
                "cuff.R": "Gauntlet", "cuff.L": "Gauntlet.001"}
PAIRS = {
    "eye.R": ("face", "rim", "lining", "mask"),
    "eye.L": ("face", "rim", "lining", "mask"),
    "scarf.high": ("knot", "hood"),
    "scarf.low": ("knot", "hood"),
    "neck": ("hood", "collar"),
    "collar": ("hood", "knot", "tunic"),
    "strap.front": ("satchel", "strap.rear", "tunic", "buckle"),
    "strap.rear": ("satchel", "tunic"),
    "satchel": ("tunic", "flap"),
    "stud": ("flap",),
    "sheath": ("tunic", "guard", "end"),
    "grip": ("hood", "guard", "tip"),
    "guard": ("hood",),
    "tip": ("hood",),
}
for side in "RL":
    PAIRS["cuff."+side] = ("strap.front", "strap.rear", "hood", "satchel")
for hand in ("hand.R", "hand.L"):
    PAIRS[hand] = ("tunic", "hood", "mask", "face", "rim", "collar", "knot", "scarf.high",
                   "scarf.low", "strap.front", "strap.rear", "satchel", "flap", "sheath",
                   "grip", "guard", "tip")

RULES = {}
for part in PARTS:
    for axis in "xyz":
        RULES[f"upper.{part}.center_{axis}"] = (0, .04)
        RULES[f"upper.{part}.span_{axis}"] = (.12, .02)
    RULES[f"upper.{part}.max_edge"] = (.25, .015)
for part, others in PAIRS.items():
    for other in others:
        RULES[f"upper.{part}.intersects.{other}"] = (0, .5)


class _Surface:
    """Extract an evaluated surface once, building world-space BVHs only on demand."""

    def __init__(self, obj, mesh, depsgraph):
        self.obj = obj
        self.frame = obj.matrix_world.copy().freeze()
        self.depsgraph = depsgraph
        self.mesh = mesh
        points = np.empty(len(mesh.vertices) * 3, np.float32)
        mesh.vertices.foreach_get("co", points)
        transform = np.asarray(obj.matrix_world)
        self.xyz = points.reshape(-1, 3) @ transform[:3, :3].T + transform[:3, 3]
        self.lo = self.xyz.min(axis=0)
        self.hi = self.xyz.max(axis=0)
        self.trees = {}

    def max_edge(self):
        indices = np.empty(len(self.mesh.edges) * 2, np.int32)
        self.mesh.edges.foreach_get("vertices", indices)
        delta = self.xyz[indices[::2]] - self.xyz[indices[1::2]]
        return np.sqrt(np.einsum("ij,ij->i", delta, delta).max())

    def bvh(self, frame):
        # In a shared frame Blender can supply the entire BVH directly. Otherwise
        # remap only the smaller surface into the larger surface's coordinates.
        if frame not in self.trees:
            if frame == self.frame and self.obj.type == "MESH":
                tree = BVHTree.FromObject(self.obj, self.depsgraph)
            else:
                inverse = np.asarray(frame.inverted())
                points = self.xyz @ inverse[:3, :3].T + inverse[:3, 3]
                triangles = self.mesh.loop_triangles
                indices = np.empty(len(triangles) * 3, np.int32)
                triangles.foreach_get("vertices", indices)
                tree = BVHTree.FromPolygons(points.tolist(), indices.reshape(-1, 3).tolist(),
                                            all_triangles=True)
            self.trees[frame] = tree
        return self.trees[frame]

    def intersects(self, other):
        if (self.lo > other.hi).any() or (self.hi < other.lo).any():
            return False
        larger = self if len(self.xyz) >= len(other.xyz) else other
        frame = larger.frame if abs(larger.frame.determinant()) > 1e-9 else Matrix.Identity(4).freeze()
        return bool(self.bvh(frame).overlap(other.bvh(frame)))


def measure(scene, depsgraph):
    result = dict.fromkeys(RULES)
    rig = scene.objects.get("22 | Body rig")
    if not rig or rig.type != "ARMATURE":
        return result
    rig = rig.evaluated_get(depsgraph)
    surfaces = {}
    temporary = []
    try:
        names = {key: value[0] for key, value in PARTS.items()}
        for key, name in (names | CONTACT_ONLY).items():
            obj = scene.objects.get(name)
            if not obj or obj.type not in {"MESH", "CURVE"}:
                continue
            obj = obj.evaluated_get(depsgraph)
            if obj.hide_render:
                continue
            if obj.type == "CURVE":
                mesh = obj.to_mesh()
                temporary.append(obj)
            else:
                mesh = obj.data
            if not mesh or not mesh.polygons or not mesh.edges:
                continue
            surface = _Surface(obj, mesh, depsgraph)
            if not np.isfinite(surface.xyz).all():
                continue
            surfaces[key] = surface
            if key not in PARTS:
                continue
            bone = rig.pose.bones.get(PARTS[key][1])
            if not bone:
                continue
            # Strip rotation and translation only. An inherited scale error must survive.
            frame = rig.matrix_world @ bone.matrix
            xyz = (surface.xyz - np.asarray(frame.translation)) @ np.asarray(frame.to_quaternion().to_matrix())
            for axis, middle, span in zip("xyz", xyz.mean(axis=0), np.ptp(xyz, axis=0)):
                result[f"upper.{key}.center_{axis}"] = float(middle)
                result[f"upper.{key}.span_{axis}"] = float(span)
            result[f"upper.{key}.max_edge"] = float(surface.max_edge())

        for key, others in PAIRS.items():
            for other in others:
                if key in surfaces and other in surfaces:
                    result[f"upper.{key}.intersects.{other}"] = float(
                        surfaces[key].intersects(surfaces[other]))
    finally:
        for obj in temporary:
            obj.to_mesh_clear()
    return result

