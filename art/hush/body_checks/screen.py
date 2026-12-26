"""Absolute pre-render triage of a saved Hush body capture. No Blender or baseline."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from body_checks.gate import PROFILE, digest, revision
from body_checks.report import delayed_catches, require
from body_checks.speed import LIMIT, angular_speed

WRIST_DEG = 45.
CUFF_FRACTION = .25
ACCELERATION = 9000.


def _number(value):
    return type(value) in (int, float) and math.isfinite(value)


def screen_frames(data):
    """Check every frame independently, then temporal joins. Keep both sides' findings."""
    names, frames = data["names"], data["frames"]
    start, end, loop, fps = (data[k] for k in ("start", "end", "loop", "fps"))
    require(type(start) is int and type(end) is int and end >= start, "bad frame range")
    require(type(loop) is bool and _number(fps) and fps > 0, "bad loop or fps")
    require(names == sorted(PROFILE) and data["rules"] == PROFILE, "missing or stale body profile")
    require(isinstance(frames, list) and len(frames) == end-start+1, "incomplete frame range")
    indices = {name:i for i,name in enumerate(names)}
    rotations = [n for n in names if n.endswith((".turn_deg", ".elbow_angle_deg"))]
    findings = []

    def check(kind, metric, frame, value, limit, **details):
        if value > limit:
            findings.append(dict(kind=kind, metric=metric, frame=frame,
                                 value=value, limit=limit, **details))

    for i,row in enumerate(frames):
        frame = start+i
        require(isinstance(row, list) and len(row) == len(names) and all(map(_number, row)),
                f"incomplete or nonfinite sample at frame {frame}")
        for side in "LR":
            arm = f"arm.{side}."
            wrist = arm+"wrist_angle_deg"
            cuff = arm+"cuff_glove_radial_offset"
            bend, offset = row[indices[wrist]], row[indices[cuff]]
            radius = min(row[indices[arm+"cuff_"+key]] for key in ("width","depth"))/2
            require(0 <= bend <= 180 and radius > 0 and offset >= 0,
                    f"invalid {arm}wrist or cuff at frame {frame}")
            check("wrist deflection", wrist, frame, bend, WRIST_DEG)
            check("cuff eccentricity", cuff, frame, offset, radius*CUFF_FRACTION,
                  radius=radius, fraction=offset/radius)
        for metric in rotations:
            require(0 <= row[indices[metric]] <= 180, f"invalid {metric} at frame {frame}")

    for metric in rotations:
        col = indices[metric]
        angles = [row[col] for row in frames]
        # The rig turn is already an unsigned shortest arc. Elbow angles support
        # signed differences, so an immediate reversal contributes to acceleration.
        velocity = [(v-angles[i-1])*fps if metric.endswith(".elbow_angle_deg")
                     else angular_speed(metric, angles[i-1], v, fps)
                     for i,v in enumerate(angles)]
        for i in range(0 if loop else 1, len(frames)):
            before = (i-1) % len(frames)
            check("angular speed", metric, start+i, abs(velocity[i]), LIMIT,
                  previous=start+before)
            if loop or i >= 2:
                check("angular acceleration", metric, start+i,
                      abs(velocity[i]-velocity[before])*fps, ACCELERATION,
                      previous=start+before, first=start+(i-2)%len(frames),
                      from_deg_s=velocity[before], to_deg_s=velocity[i])

    for row in delayed_catches(data, loop):
        findings.append(dict(kind=row["kind"], metric=row["metric"], frame=row["peak"],
                             value=row["candidate"], limit=row["threshold"], ranges=row["ranges"],
                             elbow_drop=row["elbow_drop"], wrist_lift=row["wrist_lift"]))
    return sorted(findings, key=lambda row:row["frame"])


def _relative(path, directory):
    return os.path.relpath(path, directory) if path.drive == directory.drive else str(path)


def build_screen(capture, candidate, output):
    capture, candidate, output = (Path(p).resolve() for p in (capture,candidate,output))
    require(candidate.suffix.lower()==".blend", "expected saved .blend candidate")
    raw = capture.read_bytes()
    data = json.loads(raw)
    require(isinstance(data,dict), "invalid body capture")
    require((capture.parent / data["source"]).resolve() == candidate, "capture source mismatch")
    require(digest(candidate)==data["sha256"], "candidate changed since capture")
    capture_hash = hashlib.sha256(raw).hexdigest()
    companion = capture.with_name("report.json")
    if capture.stem in ("candidate","reference") and companion.is_file():
        report = json.loads(companion.read_bytes())
        require(report["captures"][capture.stem] == capture_hash, "capture changed since body scan")
        require(report["checker"] == revision(), "stale body scan revision")
    findings = screen_frames(data)
    return dict(schema=1, status="blocked" if findings else "pass",
                candidate_sha256=data["sha256"], capture_sha256=capture_hash,
                capture=_relative(capture,output.parent), checker={"screen":digest(Path(__file__)), **revision()},
                start=data["start"], end=data["end"], fps=data["fps"], loop=data["loop"],
                findings=findings)


def _reason(result):
    first = result["findings"][0]["frame"]
    issues = [f"{r['kind']} ({r['metric']})" for r in result["findings"] if r["frame"]==first]
    return f"screen blocked at frame {first}: " + ", ".join(issues)


ERRORS = (ValueError, OSError, TypeError, KeyError, OverflowError, IndexError)


def validate_screen(path, candidate, *, diagnostic=False):
    """Return verified data. Diagnostic callers may inspect blocked results only."""
    try:
        path = Path(path).resolve()
        saved = json.loads(path.read_bytes())
        require(isinstance(saved,dict) and saved.get("status") in ("blocked","pass"),
                "missing or invalid technical screen")
        current = build_screen(path.parent/saved["capture"], candidate, path)
        require(saved == current, "stale or modified technical screen")
        if current["findings"] and diagnostic is not True:
            raise ValueError(_reason(current))
        return current
    except ERRORS as exc:
        raise ValueError(f"technical screen: {exc}") from exc


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        result = build_screen(args.capture, args.candidate, args.out)
    except ERRORS as exc:
        result = dict(schema=1, status="invalid", error=str(exc))
    try:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf8") as dest:
            json.dump(result, dest, indent=2, allow_nan=False)
    except OSError as exc:
        print(f"screen output unavailable: {exc}", file=sys.stderr)
        return 2
    if result["status"]=="invalid":
        print("invalid technical screen:", result["error"], file=sys.stderr)
        return 2
    if result["findings"]:
        print(_reason(result))
        return 1
    print("technical screen passed", args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
