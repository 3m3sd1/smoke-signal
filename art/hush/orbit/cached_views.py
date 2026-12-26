"""Inspect selected saved orbit views without Blender, including partial captures."""
import argparse
import hashlib
import html
import json
import os
from pathlib import Path
from urllib.parse import quote


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def metadata(folder, source):
    camera = json.loads((folder / "camera.json").read_text(encoding="utf8"))
    job = json.loads((folder / "job.json").read_text(encoding="utf8"))
    if any(camera.get(k) != v for k, v in job.items() if k != "frames"):
        raise ValueError(f"Camera and job differ in {folder}")
    if digest(source) != camera["candidate_sha256"]:
        raise ValueError(f"Capture does not belong to {source}")
    return camera


def selected(folder, frames, azimuths, elevations):
    for f in sorted(set(frames)):
        root = folder / f"f{f:05d}"
        hashes = json.loads((root / "hashes.json").read_text(encoding="utf8"))
        for az in dict.fromkeys(azimuths):
            for el in dict.fromkeys(elevations):
                path = root / f"a{az:03d}_e{el:+03d}.png"
                if path.name not in hashes or digest(path) != hashes[path.name]:
                    raise ValueError(f"Missing or changed view {path}")
                yield (f, az, el), path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--candidate", type=Path, required=True)
    p.add_argument("--frames", type=int, nargs="+", required=True)
    p.add_argument("--azimuths", type=int, nargs="+", choices=range(0,360,15), default=[0,45,90])
    p.add_argument("--elevations", type=int, nargs="+", choices=[-30,0,30], default=[-30,0,30])
    p.add_argument("--after", type=Path)
    p.add_argument("--revised", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if bool(args.after) != bool(args.revised) or args.out.suffix.lower() != ".html":
        p.error("Use --after and --revised together. Output must be a new .html file.")
    inputs = [(args.folder, args.candidate, "Before")]
    if args.after:
        inputs.append((args.after, args.revised, "After"))
    pages = []
    columns = []
    for folder, source, label in inputs:
        meta = metadata(folder, source)
        if columns:
            if meta["candidate_sha256"] == original["candidate_sha256"]:
                p.error("The two captures use the same source")
            for field in ("center", "ortho_scale", "fps", "render_subdivision_limit",
                          "simplify", "blender", "worker_sha256"):
                if meta[field] != original[field]:
                    p.error(f"Cannot compare matched views with different {field}")
        original = meta
        columns.append(dict(selected(folder, args.frames, args.azimuths, args.elevations)))
        pages.append(f"<p>{label} · {html.escape(source.name)} · {meta['candidate_sha256'][:12]}</p>")
    for (f, az, el) in columns[0]:
        pages.append(f"<h2>Frame {f} · {az}° · elevation {el:+d}°</h2><section>")
        for views, (_, _, label) in zip(columns, inputs):
            path = views[f, az, el].resolve()
            link = quote(Path(os.path.relpath(path, args.out.resolve().parent)).as_posix())
            pages.append(f'<a href="{link}">{label}<img loading="lazy" src="{link}" alt="{label}"></a>')
        pages.append("</section>")
    with args.out.open("x", encoding="utf8") as out:
        out.write("""<!doctype html><meta charset="utf-8"><title>Hush · saved views</title>
<style>body{font:16px system-ui;background:#f8f4ea;color:#15352e;max-width:1300px;margin:auto;padding:2em}
section{display:flex;gap:1em}a{color:inherit;flex:1;max-width:720px}img{display:block;width:100%;aspect-ratio:1;margin-top:.5em}</style>
<h1>Hush · saved views</h1><p>Diagnostic only. Select a view for native resolution. These links use the original files.</p>""")
        out.write("\n".join(pages))
    print(f"{len(columns[0])*len(columns)} verified views in {args.out}")


if __name__ == "__main__":
    main()
