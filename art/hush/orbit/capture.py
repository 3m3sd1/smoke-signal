"""Capture a saved Hush route in background Blender. Repeat the command to resume."""
import argparse
import json
from pathlib import Path
import subprocess

if __package__:
    from .checkpoint import digest, review, screen_route
else:
    from checkpoint import digest, review, screen_route

WORKER = Path(__file__).with_name("worker.py").resolve()
BLENDER = "C:/Program Files/Blender Foundation/Blender 4.3/blender.exe"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("candidate", type=Path)
    p.add_argument("--route", required=True)
    p.add_argument("--version", required=True)
    p.add_argument("--proof", type=Path, required=True)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--loop", action="store_true")
    p.add_argument("--blender", default=BLENDER)
    p.add_argument("--frames", nargs="+", type=int, help="Diagnostic only. One to five frames.")
    p.add_argument("--screen", type=Path, help="Current absolute body screen")
    p.add_argument("--checkpoint", type=Path, help="Private pre-orbit checklist")
    p.add_argument("--prepare", action="store_true", help="Write a new unverified checklist only")
    p.add_argument("--side", type=Path, help="Matched side clip for --prepare")
    p.add_argument("--detail", nargs="+", type=Path, help="Targeted images or clips for --prepare")
    args = p.parse_args()
    if args.candidate.suffix.lower() != ".blend" or not args.route.strip() or not args.version.strip():
        p.error("Supply a saved .blend, route and version.")
    if args.frames and (len(args.frames) > 5 or args.prepare or args.checkpoint):
        p.error("Use one to five diagnostic frames separately from the full checkpoint.")
    if (args.side or args.detail) and not args.prepare:
        p.error("--side and --detail are for --prepare only.")
    try:
        capture(args)
    except (ValueError, OSError, TypeError, KeyError, IndexError, AttributeError, OverflowError) as exc:
        p.error(f"BLOCKED: {exc}")


def capture(args):
    out = args.out.resolve()
    frames = sorted(set(args.frames or []))
    # Keep the single-frame rig preflight available before a body capture exists.
    screen = screen_route(args) if len(frames) != 1 else None
    inputs = {"candidate_sha256": args.candidate, "proof_sha256": args.proof, "worker_sha256": WORKER}
    job = dict(schema=1, loop=args.loop, route=args.route, version=args.version,
               diagnostic=bool(frames), frames=frames)
    job.update({k: digest(path) for k, path in inputs.items()})
    if not frames:
        if args.checkpoint and out in args.checkpoint.resolve().parents:
            raise ValueError("Keep the checkpoint outside the capture directory.")
        timing = review(args, job, screen)
        if args.prepare:
            return
        checkpoint_sha = digest(args.checkpoint)
    if any((out / name).exists() for name in ("reviews.json", "reviews.pending")):
        raise ValueError("Orbit review already started. Preserve the review and resume in the viewer.")
    out.mkdir(parents=True, exist_ok=True)
    request = out / "job.json"
    if request.exists():
        if json.loads(request.read_text(encoding="utf8")) != job:
            raise ValueError("Capture inputs changed. Choose a fresh output directory.")
    elif any(out.iterdir()):
        raise ValueError("Choose an empty output directory.")
    else:
        request.write_text(json.dumps(job, indent=2), encoding="utf8")
    cmd = [args.blender, "-b", "--factory-startup", "--disable-autoexec", "--python-exit-code", "1",
           "-P", str(WORKER), "--", str(args.candidate.resolve()), str(out)]
    with (out / "blender.log").open("ab") as log:
        result = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
    if result.returncode:
        raise SystemExit(f"Orbit capture failed. See {out / 'blender.log'}")
    if any(digest(path) != job[k] for k, path in inputs.items()):
        raise SystemExit("Inputs changed during capture. Start in a new directory.")
    pending = out / "pending.json"
    if not frames:
        if digest(args.checkpoint) != checkpoint_sha:
            raise ValueError("Checkpoint changed during capture.")
        review(args, job, screen_route(args))
        manifest = json.loads(pending.read_bytes())
        if any(manifest[key] != value for key, value in timing.items()):
            raise ValueError("Saved playback timing differs from screen.")
    pending.replace(out / "manifest.json")
    print(out / "manifest.json")


if __name__ == "__main__":
    main()

