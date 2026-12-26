"""Read-only Hush 22 bilateral sleeve, cuff and glove regression probes.

All measurements use world units and the supplied evaluated dependency graph.
No scene setters, modifier overrides, or frame changes. See arms_notes.md.
"""
import math
import numpy as np

_BASE = {
    "armhole_elbow_span": (.12, .05),
    "shoulder_offset": (.15, .055),
    "elbow_angle_deg": (0, 15),
    "elbow_z": (0, .05),
    "wrist_z": (0, .05),
    "wrist_angle_deg": (0, 18),
    "cuff_width": (.08, .015),
    "cuff_depth": (.08, .015),
    "cuff_length": (.08, .015),
    "cuff_wrist_offset": (0, .025),
    "cuff_sleeve_offset": (0, .035),
    "cuff_glove_radial_offset": (0, .035),
    "cuff_glove_axial_overlap": (0, .04),
    "glove_width": (.10, .025),
    "glove_length": (.10, .025),
    "glove_depth": (.10, .025),
    "glove_volume": (.16, .004),
    "glove_surface_area": (.14, .025),
    "glove_center_to_wrist": (.16, .04),
    "thumb_tip_to_knuckles": (.18, .03),
    "thumb_tip_radius": (.15, .006),
    "knuckle_crown_radius": (.15, .012),
}
for _station in (50, 80):
    _BASE.update({
        f"sleeve_{_station}_width": (.14, .025),
        f"sleeve_{_station}_area": (.16, .012),
        f"sleeve_{_station}_aspect": (.18, .12),
        f"sleeve_{_station}_fallback": (0, .5),
    })
RULES = {f"arm.{side}.{key}": value for side in "LR" for key, value in _BASE.items()}
_A = np.arange(360)*math.pi/360
_DIRECTIONS = np.stack([np.cos(_A), np.sin(_A)])


def _array(collection, attr, size, dtype=np.float32):
    a = np.empty(len(collection)*size, dtype)
    collection.foreach_get(attr, a)
    return a.reshape(-1, size)


def _points(o):
    m = np.array(o.matrix_world)
    return _array(o.data.vertices, "co", 3) @ m[:3, :3].T + m[:3, 3]


def _triangles(o):
    return _array(o.data.loop_triangles, "vertices", 3, np.int32)


def _unit(v):
    return v/max(1e-12, np.linalg.norm(v))


def _angle(v, w):
    if min(np.linalg.norm(v), np.linalg.norm(w)) < 1e-9:
        return None
    return math.degrees(math.acos(np.clip(_unit(v) @ _unit(w), -1., 1.)))


def _basis(m):
    return m[:3, :3] / np.maximum(np.linalg.norm(m[:3, :3], axis=0), 1e-12)


def _armholes(tunic, rig):
    """Locate the 38-point rest armholes using the first material ring."""
    mesh = tunic.data
    panel = mesh.attributes.get("Seam | Panel")
    section = mesh.attributes.get("Seam | Section")
    if not panel or not section:
        return {}
    p = _array(panel.data, "value", 1).ravel()
    a = _array(section.data, "vector", 3)[:, 0]
    edges = _array(mesh.edges, "vertices", 2, np.int32)
    v = _points(tunic)
    torso = rig.pose.bones.get("Torso")
    if torso is None:
        return {}
    motion = np.array(rig.matrix_world @ torso.matrix @ torso.bone.matrix_local.inverted()
                      @ rig.matrix_world.inverted_safe())
    holes = {}
    for side, sign in (("L", 1), ("R", -1)):
        ring = (sign*p > .99) & (abs(a-.185) < 1e-4)
        neighbors = np.unique(edges[ring[edges].any(1)])
        seam = neighbors[abs(a[neighbors]) < 1e-4]
        if len(seam) == 38:
            holes[side] = motion[:3, :3] @ v[seam].mean(0) + motion[:3, 3]
    return holes


def _loops(tris, distances):
    """Trace directed plane intersections by shared mesh-edge identity."""
    side = distances > 0
    above = side[tris]
    active = tris[above.any(1) & ~above.all(1)]
    successors = {}
    for i, j, k in active.tolist():
        for a, b in ((i, j), (j, k), (k, i)):
            if side[a] and not side[b]:
                start = a, b
            if side[b] and not side[a]:
                end = b, a
        successors[start] = end
    while successors:
        first = next(iter(successors))
        edge = first
        loop = []
        while edge in successors:
            loop.append(edge)
            edge = successors.pop(edge)
        if edge == first and len(loop) >= 12:
            yield np.array(loop).T


def _section(points, tris, x, normal, panel):
    """Prefer the closest outward sleeve loop. Reject lining and rim fragments."""
    u = _unit(np.cross(normal, np.eye(3)[np.argmin(abs(normal))]))
    axes = np.column_stack((u, np.cross(normal, u)))
    d = (points-x) @ normal
    choices = []
    for i, j in _loops(tris, d):
        t = (d[i]/(d[i]-d[j]))[:, None]
        pts = points[i] + t*(points[j]-points[i])
        xy = (pts-x) @ axes
        nxt = np.roll(xy, -1, axis=0)
        cross = xy[:, 0]*nxt[:, 1] - xy[:, 1]*nxt[:, 0]
        area = cross.sum()/2
        # Crossing from positive to negative, then back, traverses the
        # outside anticlockwise. The lining has the opposite winding.
        if area <= .025 or panel[i].mean() < .65:
            continue
        center = (cross @ (xy+nxt))/(6*area)
        offset = np.linalg.norm(center)
        if offset > .31:
            continue
        widths = np.ptp(xy @ _DIRECTIONS, axis=0)
        width = float(widths.min())
        wide = float(widths.max())
        if width < .12 or wide > .92 or area < .44*width*wide:
            continue
        choices.append((offset, width, area, wide/width))
    return min(choices)[1:] if choices else None


def _ring(points, near, material, station):
    """Fit the corresponding garment loop if a spatial plane is obstructed."""
    target = .3895 if station == 50 else .6095
    # The cuff drops from .82 to zero. Ignore that return crossing.
    section = near[(material[near] > .1).all(1)]
    d = material-target
    candidates = []
    for i, j in _loops(section, d):
        t = (d[i]/(d[i]-d[j]))[:, None]
        ring = points[i]+t*(points[j]-points[i])
        centered = ring-ring.mean(0)
        axes = np.linalg.svd(centered, full_matrices=False)[2][:2]
        xy = centered @ axes.T
        x, y = xy.T
        area = abs(x @ np.roll(y, -1) - y @ np.roll(x, -1))/2
        widths = np.ptp(xy @ _DIRECTIONS, axis=0)
        lo, hi = widths.min(), widths.max()
        if lo > 1e-6 and area > 0:
            candidates.append((area, lo, hi/lo))
    if candidates:
        area, width, aspect = max(candidates)
        return width, area, aspect


def _sleeve(garment, sign, hole, elbow, cuff, out):
    points, tris, panel, material = garment
    tags = sign*panel
    near = tris[(tags[tris] > .01).any(1)]
    if cuff is not None:
        neighbors = np.unique(near[(material[near] > .80).any(1)])
        tip = neighbors[abs(material[neighbors]) < 1e-5]
        if len(tip):
            out["cuff_sleeve_offset"] = np.linalg.norm(points[tip].mean(0)-cuff)
    if hole is None:
        return
    axis = elbow-hole
    span = np.linalg.norm(axis)
    out["armhole_elbow_span"] = span
    if span < 1e-6:
        return
    for station in (50, 80):
        prefix = f"sleeve_{station}_"
        result = _section(points, near, hole+axis*(station/100), axis/span, tags)
        if result is None:
            result = _ring(points, near, material, station)
            out[prefix+"fallback"] = 1. if result else 2.
        else:
            out[prefix+"fallback"] = 0.
        if result:
            out[prefix+"width"], out[prefix+"area"], out[prefix+"aspect"] = result


def _landmarks(glove, pts, out):
    # Each thumb is a separate lobe of the original mitten. Require the
    # original vertex order so changing the pose does not move the landmarks.
    base = glove.original.data
    if len(base.vertices) != 9898 or len(pts) != len(base.vertices):
        return
    x, _, z = _array(base.vertices, "co", 3).T
    side = -1 if glove.name == "Glove.001" else 1
    thumb = pts[(x*side > .18) & (z < -.197)]
    crown = pts[z < -.30]
    if len(thumb) < 30 or len(crown) < 30:
        return
    out["thumb_tip_to_knuckles"] = np.linalg.norm(thumb.mean(0)-crown.mean(0))
    for key, cloud in (("thumb_tip_radius", thumb), ("knuckle_crown_radius", crown)):
        out[key] = np.sqrt(cloud.var(0).sum())


def _hand(glove, cuff, wrist, hand_matrix, out):
    center = None
    if cuff is not None and len(cuff.data.vertices):
        pts = _points(cuff)
        center = pts.mean(0)
        axes = _basis(np.array(cuff.matrix_world))
        local = (pts-center) @ axes
        out["cuff_width"], out["cuff_depth"], out["cuff_length"] = np.ptp(local, axis=0)
        out["cuff_wrist_offset"] = np.linalg.norm(center-wrist)
    if glove is not None and len(glove.data.vertices):
        pts = _points(glove)
        _landmarks(glove, pts, out)
        local_hand = (pts-wrist) @ _basis(hand_matrix)
        out["glove_width"], out["glove_length"], out["glove_depth"] = np.ptp(local_hand, axis=0)
        out["glove_center_to_wrist"] = np.linalg.norm(pts.mean(0)-wrist)
        tri = _triangles(glove)
        if len(tri):
            a, b, c = (pts-wrist)[tri].transpose(1, 0, 2)
            normals = np.cross(b-a, c-a)
            out["glove_surface_area"] = .5*np.linalg.norm(normals, axis=1).sum()
            out["glove_volume"] = abs(np.einsum('ij,ij->', normals, a))/6
        if center is not None:
            q = (pts-center) @ axes
            lo, hi = local[:, 2].min(), local[:, 2].max()
            out["cuff_glove_axial_overlap"] = min(hi, q[:, 2].max())-max(lo, q[:, 2].min())
            band = q[(lo <= q[:, 2]) & (q[:, 2] <= hi)]
            if len(band):
                out["cuff_glove_radial_offset"] = np.linalg.norm(band[:, :2].mean(0))
    return center


def measure(scene, depsgraph):
    """Sample the caller's current frame. Missing landmarks stay explicitly None."""
    def evaluated(name):
        obj = scene.objects.get(name)
        return obj.evaluated_get(depsgraph) if obj is not None else None

    output = dict.fromkeys(RULES)
    rig = evaluated("22 | Body rig")
    if rig is None or not rig.pose:
        return output
    tunic = evaluated("Tunic")
    garment, holes = None, {}
    if tunic and tunic.type == 'MESH':
        panel = tunic.data.attributes.get("Seam | Panel")
        station = tunic.data.attributes.get("Seam | Section")
        if panel and station:
            garment = (_points(tunic), _triangles(tunic), _array(panel.data, "value", 1).ravel(),
                       _array(station.data, "vector", 3)[:, 0])
            holes = _armholes(scene.objects['Tunic'], rig)
    for side, suffix, sign in (("L", ".001", 1), ("R", "", -1)):
        shoulder, elbow, hand, torso = [rig.pose.bones.get(name) for name in
            (f"Shoulder.{side}", f"Elbow.{side}", f"Hand.{side}", "Torso")]
        if not all((shoulder, elbow, hand)):
            continue
        values = {}
        h, e, w = [np.array(rig.matrix_world @ bone.head) for bone in (shoulder, elbow, hand)]
        hand_matrix = np.array(rig.matrix_world @ hand.matrix)
        values["elbow_angle_deg"] = _angle(h-e, w-e)
        values["elbow_z"], values["wrist_z"] = e[2], w[2]
        values["wrist_angle_deg"] = _angle(w-e, hand_matrix[:3, 1])
        if torso:
            socket = rig.matrix_world @ torso.matrix @ torso.bone.matrix_local.inverted() @ shoulder.bone.head_local
            values["shoulder_offset"] = np.linalg.norm(h-np.array(socket))
        center = _hand(evaluated("Glove"+suffix), evaluated("Gauntlet"+suffix), w, hand_matrix, values)
        if garment:
            _sleeve(garment, sign, holes.get(side), e, center, values)
        for key, value in values.items():
            if value is not None and math.isfinite(value):
                output[f"arm.{side}.{key}"] = float(value)
    return output
