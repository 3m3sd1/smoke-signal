"""Exercise the complete review path on fixtures and inspect a real diagnostic orbit."""
import argparse
from pathlib import Path
import json
import subprocess
import sys

from gate import ANGLES, check_png, require
from viewer import Review, digest

HERE = Path(__file__).resolve().parent


def inspect(folder, blend, proof):
    path = folder / "manifest.json"
    manifest = json.loads(path.read_bytes())
    require(manifest["diagnostic"] is True, "use a dedicated diagnostic capture")
    for file, field in [(blend, "candidate_sha256"), (proof, "proof_sha256"),
                        (HERE/"worker.py", "worker_sha256")]:
        require(digest(file.read_bytes()) == manifest[field], f"stale {field}")
    require(not (folder/"reviews.pending").exists() and not (folder/"reviews.json").exists(),
            "use an unreviewed diagnostic directory")
    review = Review(path, "Preflight")
    frames = {row["frame"] for row in manifest["images"]}
    require(len(frames) == 1 and set(review.frames) == ANGLES and len(review.items) == 72,
            "need all 72 views of one frame")
    require(len({row["sha256"] for row in review.items.values()}) == 72, "duplicate camera output")
    for key, row in review.items.items():
        a, e, f = key
        require(row["path"] == f"f{f:05d}/a{a:03d}_e{e:+03d}.png", "wrong view path")
        check_png(folder/row["path"], row["sha256"])
        with review.read(key) as image:
            require(any(lo != hi for lo, hi in image.getextrema()[:3]), "empty view")
    print(f"Frame {frames.pop()} loaded in the review reader at all 72 views.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("folder", "blend", "proof"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        inspect(args.folder, args.blend, args.proof)
        for suite in (HERE/"test_gate.py", HERE/"test_viewer.py", HERE.parent/"test_check_review.py"):
            subprocess.run([sys.executable, "-B", str(suite)], check=True)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"BLOCKED: {error}")
    print("Orbit preflight passed. No animation has been reviewed or approved.")
