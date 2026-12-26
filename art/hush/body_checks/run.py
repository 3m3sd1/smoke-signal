"""Compare two registered Hush scenes at every playback frame in background Blender."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from body_checks.gate import revision, digest, PROFILE
from body_checks.report import publish
GROUPS = ("rig", "arms", "lower", "upper")


def capture(src, stem, args):
    key = digest(src)
    folder = args.out
    with tempfile.TemporaryDirectory(dir=folder) as scratch:
        raw = Path(scratch)/"capture.json"
        command = [args.blender, "-b", "--factory-startup", "--disable-autoexec", "-t", str(args.threads),
                   str(src), "--python-exit-code", "1", "--python", str(HERE/"capture.py"),
                   "--", str(raw), ",".join(GROUPS), args.mode, "loop" if args.loop else "once"]
        log = folder/(stem+".log")
        with log.open("w", encoding="utf8") as output:
            result = subprocess.run(command, stdout=output, stderr=subprocess.STDOUT)
        if result.returncode or not raw.is_file():
            raise RuntimeError(f"Blender failed. See {log}")
        data = json.loads(raw.read_text(encoding="utf8"))
        if digest(src) != key:
            raise ValueError(f"File changed during capture: {src}")
        data["sha256"] = key
        data["source"] = os.path.relpath(src,folder) if src.drive==folder.drive else str(src)
        return data


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline", type=Path)
    p.add_argument("candidate", type=Path)
    p.add_argument("--out", type=Path, required=True, help="New directory for this check")
    p.add_argument("--blender", default=shutil.which("blender") or r"C:\Program Files\Blender Foundation\Blender 4.3\blender.exe")
    p.add_argument("--mode", choices=["matched","native"],default="matched")
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--jobs", type=int, choices=(1,2), default=2,
                   help="Number of simultaneous Blender processes. Use 1 for serial capture.")
    p.add_argument("--loop", action="store_true", help="Also check changes across the playback seam")
    p.add_argument("--proof",type=Path)
    p.add_argument("--version")
    args = p.parse_args()
    if bool(args.proof)!=bool(args.version):
        p.error("supply --proof and --version together for approval")
    binding = dict(version=args.version,proof_sha256=digest(args.proof)) if args.proof else None
    args.out = args.out.resolve()
    a,b = args.baseline.resolve(),args.candidate.resolve()
    if a==b or any(not f.is_file() or f.suffix.lower()!=".blend" for f in (a,b)):
        p.error("provide two distinct saved .blend paths")
    args.out.mkdir(parents=True,exist_ok=False)
    stamp = revision()
    with ThreadPoolExecutor(args.jobs) as pool:
        jobs = [pool.submit(capture,src,stem,args) for src,stem in [(a,"reference"),(b,"candidate")]]
        ref,cur = [job.result() for job in jobs]
    for label,data in [("reference",ref),("candidate",cur)]:
        (args.out/(label+".json")).write_text(json.dumps(data,allow_nan=False),encoding="utf8")
    if revision()!=stamp:
        raise RuntimeError("Checker changed during capture. Repeat with the new revision.")
    if binding and digest(args.proof)!=binding["proof_sha256"]:
        raise RuntimeError("Proof changed during scan")
    if cur["rules"]!=PROFILE or cur["names"]!=sorted(PROFILE):
        raise ValueError("Incomplete or changed metric profile")
    status = publish(args.out,ref,cur,args.loop,stamp,binding)
    print(args.out/"report.md", "review findings" if status else "no threshold crossings")
    return status


if __name__ == "__main__":
    sys.exit(main())
