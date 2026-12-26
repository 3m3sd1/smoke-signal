"""Check orbit coverage and evidence integrity. A reviewer still judges the pixels."""

from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path

from PIL import Image


ANGLES = {(az, el) for az in range(0, 360, 15) for el in (-30, 0, 30)}


def require(condition, message):
    if not condition:
        raise ValueError(f"orbit: {message}")


def relative_file(directory, name):
    require(isinstance(name, str) and name.strip() and not Path(name).anchor,
            "expected a relative evidence path")
    return (directory / name).resolve(strict=True)


def unique_fields(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"duplicate JSON field {key}")
        obj[key] = value
    return obj


def document(record, directory, key):
    path = relative_file(directory, record.get(key))
    data = path.read_bytes()
    require(sha256(data).hexdigest() == record.get(key + "_sha256"), f"{key} changed")
    obj = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_fields)
    require(isinstance(obj, dict) and type(obj.get("schema")) is int and obj["schema"] == 1,
            f"invalid {key} schema")
    return path, obj


def coverage(rows, label, start, end, *, motion=False):
    # Exact cardinality plus distinct, in-range coordinates proves full coverage.
    count = len(ANGLES) * (1 if motion else end - start + 1)
    require(isinstance(rows, list) and len(rows) == count, f"expected {count} {label} entries")
    index = {}
    for row in rows:
        require(isinstance(row, dict), f"invalid {label} entry")
        angle = (row.get("azimuth"), row.get("elevation"))
        require(all(type(n) is int for n in angle) and angle in ANGLES,
                f"invalid {label} angle {angle}")
        key = angle
        if not motion:
            frame = row.get("frame")
            require(type(frame) is int and start <= frame <= end, f"invalid {label} frame {frame}")
            key = (frame, *angle)
        require(key not in index, f"duplicate {label} {key}")
        index[key] = row
    return index


def check_png(path, digest):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, f"image changed: {path}")
    try:
        with Image.open(BytesIO(data), formats=["PNG"]) as image:
            size = image.size
            image.verify()
        with Image.open(BytesIO(data), formats=["PNG"]) as image:
            animated = image.is_animated
            image.load()
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
        raise ValueError(f"orbit: invalid PNG {path}") from exc
    require(not animated and size[0] == size[1] and min(size) >= 1024,
            f"expected a square still PNG >=1024x1024: {path}")


def validate_orbit(record, directory, *, route, version, proof, candidate, start, end, fps, loop, reviewer):
    require(isinstance(record, dict), "missing orbit evidence")
    try:
        manifest_path, manifest = document(record, directory, "manifest")
        _, reviews = document(record, directory, "reviews")
        require(manifest.get("diagnostic") is False, "diagnostic or unclassified capture")
        require(type(loop) is bool and manifest.get("loop") is loop, "loop mismatch")
        require(type(start) is int and type(end) is int and start <= end and
                type(manifest.get("start")) is int and type(manifest.get("end")) is int and
                type(manifest.get("fps")) in (int, float) and type(fps) in (int, float) and
                math.isfinite(fps) and fps > 0,
                "invalid playback timing")
        binding = dict(route=route, version=version, candidate_sha256=candidate,
                       proof_sha256=proof, start=start, end=end, fps=fps)
        for field, value in binding.items():
            require(manifest.get(field) == value, f"manifest {field} mismatch")
        require(reviews.get("manifest_sha256") == record["manifest_sha256"], "stale reviews")
        require(isinstance(reviewer, str) and reviewer.strip() and reviews.get("reviewer") == reviewer,
                "wrong informed reviewer")

        images = coverage(manifest.get("images"), "image", start, end)
        checks = coverage(reviews.get("images"), "image review", start, end)
        motion = coverage(reviews.get("motion"), "motion", start, end, motion=True)
        for row in (*motion.values(), *checks.values()):
            require(isinstance(row.get("note"), str), "missing review note field")
        for angle, row in motion.items():
            require(row.get("continuous") is True and row.get("verdict") == "pass",
                    f"continuous motion review did not pass at {angle}")
        seen = set()
        for key, row in checks.items():
            frame, az, el = key
            require(images[key].get("path") == f"f{frame:05d}/a{az:03d}_e{el:+03d}.png",
                    f"image path does not match {key}")
            digest = row.get("sha256")
            require(isinstance(digest, str) and digest == images[key].get("sha256"),
                    f"stale image review at {key}")
            require((frame, digest) not in seen, f"identical image at different angles at {key}")
            seen.add((frame, digest))
            for field in ("whole", "detail"):
                require(row.get(field) == "pass", f"{field} review did not pass at {key}")

        # Avoid decoding potentially thousands of PNGs for an incomplete review.
        paths = set()
        for key, row in images.items():
            path = relative_file(manifest_path.parent, row.get("path"))
            require(path not in paths, f"reused image path at {key}")
            paths.add(path)
            check_png(path, row.get("sha256"))
    except (OSError, OverflowError, TypeError, RuntimeError) as exc:
        raise ValueError(f"orbit: invalid or missing evidence ({exc})") from exc
