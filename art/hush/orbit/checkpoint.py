"""Private review before spending time on the full orbit. Grants no approval."""
import json
import math
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from body_checks.gate import digest, revision
from body_checks.report import compare
from body_checks.screen import validate_screen


CHECKS = ("front_normal", "front_slow", "side_normal", "side_slow", "detail", "speed", "findings")


def probe(path, timing=None):
    """Decode the video stream to check actual frame count and presentation times."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "frame=best_effort_timestamp_time", "-of", "json", str(path.resolve())],
        capture_output=True, text=True)
    if result.returncode or result.stderr.strip():
        raise ValueError(f"Cannot decode clip: {path}")
    frames = json.loads(result.stdout)["frames"]
    if not frames:
        raise ValueError(f"No video frames: {path}")
    if timing:
        fps = timing["fps"]
        times = [float(frame["best_effort_timestamp_time"]) for frame in frames]
        if len(times) != timing["end"] - timing["start"] + 1 or any(
                not math.isclose(t - times[0], i / fps, abs_tol=0.0011) for i, t in enumerate(times)):
            raise ValueError(f"Need the complete route at saved speed: {path}")


def evidence(path, directory, timing=None):
    path = path.resolve()
    if timing is None and path.suffix.lower() in {".png", ".jpg", ".jpeg"}:
        from PIL import Image
        with Image.open(path) as image:
            image.load()
    else:
        probe(path, timing)
    return dict(path=os.path.relpath(path, directory), sha256=digest(path))


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing {label}")


def screen_route(args):
    if not args.screen:
        raise ValueError("Supply --screen from body_checks/screen.py before orbit capture.")
    screen = validate_screen(args.screen, args.candidate, diagnostic=bool(args.frames))
    if args.loop != screen["loop"]:
        raise ValueError("Loop setting does not match screen.")
    if args.frames:
        route = range(screen["start"], screen["end"] + 1)
        if len(set(args.frames)) >= len(route) or any(f not in route for f in args.frames):
            raise ValueError("Diagnostic frames must be a proper subset of the route.")
    return screen


def body_template(args, screen, job):
    capture = args.screen.resolve().parent / screen["capture"]
    path = capture.with_name("report.json")
    if capture.name != "candidate.json" or not path.is_file():
        raise ValueError("Full capture needs a screened candidate.json with adjacent body report.json.")
    report = json.loads(path.read_bytes())
    ref = path.with_name("reference.json")
    reference = json.loads(ref.read_bytes())
    if (report["schema"] != 1 or report["checker"] != revision() or report["loop"] is not args.loop or
            report["captures"]["candidate"] != screen["capture_sha256"] or
            report["captures"]["reference"] != digest(ref) or reference["sha256"] == job["candidate_sha256"] or
            digest(path.parent / reference["source"]) != reference["sha256"] or
            report["binding"] != dict(version=args.version, proof_sha256=job["proof_sha256"])):
        raise ValueError("Body report must match reference, screened capture, checker, version and proof.")
    current = json.loads(capture.read_bytes())
    if (report["metrics"] != len(current["names"]) or report["start"] != screen["start"] or
            report["end"] != screen["end"] or report["findings"] != compare(reference, current, args.loop)):
        raise ValueError("Body comparison has changed.")
    resolutions = {}
    for i, finding in enumerate(report["findings"], 1):
        if finding["kind"] == "unverified":
            raise ValueError(f"Body finding {i} lacks measurement.")
        metric = finding["metric"]
        contact = ".intersects." in metric or metric.endswith(("_overlap", ".sole.ground_z"))
        resolutions[str(i)] = dict(metric=metric, contact=contact, decision="unverified", evidence="")
    return dict(report=os.path.relpath(path, args.checkpoint.parent), sha256=digest(path),
                candidate_sha256=job["candidate_sha256"], proof_sha256=job["proof_sha256"],
                version=args.version, loop=args.loop, baseline_reason="",
                resolutions=resolutions)


def check_body(body, answer):
    # A pending camera confirmation is not a final contact disposition.
    require_text(answer["baseline_reason"], "baseline reason")
    if body.keys() != answer.keys() or any(body[k] != answer[k] for k in body.keys() - {"baseline_reason", "resolutions"}):
        raise ValueError("Wrong body record")
    if answer["resolutions"].keys() != body["resolutions"].keys():
        raise ValueError("Incomplete body resolutions")
    for i, row in body["resolutions"].items():
        actual = answer["resolutions"][i]
        allowed = ("orbit-only",) if row["contact"] else ("intended", "verified-safe")
        if (actual["metric"] != row["metric"] or actual["contact"] is not row["contact"] or
                actual["decision"] not in allowed):
            raise ValueError(f"unresolved body finding {i}: {row['metric']}")
        require_text(actual["evidence"], f"body finding {i} evidence")


def review(args, job, screen):
    path = args.checkpoint
    if not path:
        raise ValueError("Full capture needs --checkpoint. Create one with --prepare first.")
    timing = {k: screen[k] for k in ("start", "end", "fps")}
    body = body_template(args, screen, job)
    binding = dict(job=job, screen_sha256=digest(args.screen), timing=timing,
                   report_sha256=body["sha256"])
    if args.prepare:
        if not args.side or not args.detail:
            raise ValueError("--prepare needs --side and --detail")
        side, details = args.side, args.detail
    else:
        record = json.loads(path.read_bytes())
        if record["schema"] != 1 or record["binding"] != binding:
            raise ValueError("Stale checkpoint for this route, version, candidate, proof or screen.")
        if record["decision"] != "proceed" or record["open_findings"] != []:
            raise ValueError("Checkpoint rejected, unresolved or awaiting explicit clearance.")
        for field in ("reviewer", "authorization"):
            require_text(record[field], field)
        check_body(body, record["body"])
        if set(record["checks"]) != set(CHECKS):
            raise ValueError("Incomplete checkpoint checks")
        for name in CHECKS:
            check = record["checks"][name]
            if check["verdict"] != "pass":
                raise ValueError(f"Unresolved checkpoint: {name}")
            require_text(check["notes"], f"{name} observations and evidence")
        side = path.parent / record["side"]["path"]
        details = [path.parent / item["path"] for item in record["details"]]
    probe(args.proof, timing)
    side_ref = evidence(side, path.parent, timing)
    detail_refs = [evidence(file, path.parent) for file in details]
    hashes = {job["proof_sha256"], side_ref["sha256"], *(r["sha256"] for r in detail_refs)}
    if not details or len(hashes) != 2 + len(details):
        raise ValueError("Supply distinct delivered, side and targeted evidence.")
    if args.prepare:
        draft = dict(schema=1, binding=binding, side=side_ref, details=detail_refs, body=body,
                     reviewer="", checks={k: dict(verdict="unverified", notes="") for k in CHECKS},
                     open_findings=[], decision="unverified", authorization="")
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf8") as stream:
            json.dump(draft, stream, indent=2)
        print(f"Unverified checklist: {path}. No orbit captured or approved.")
    elif record["side"] != side_ref or record["details"] != detail_refs:
        raise ValueError("Changed side or detail evidence.")
    return timing
