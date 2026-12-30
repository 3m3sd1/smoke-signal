"""Lets a motion the user has accepted keep its own speeds. The shared limits in screen.py stay as they are.

approved.py record NAME CAPTURE.json SCENE.blend --words "..." --date YYYY-MM-DD [--also "wrist deflection" ...] [--gaps hips.hem.]
approved.py check  NAME CAPTURE.json SCENE.blend

Record only after the user has watched and accepted that motion. The measured findings become its own limits, one per joint and frame.
A check passes when every finding is on record for the same joint and frame and no more than 2% above its recorded value.
Anything faster, anywhere else, or of another kind still blocks. By default only speed and acceleration can be recorded. `--also` and
`--gaps` need the user's explicit word for that motion: other kinds of finding, and readings the scanner cannot take.
A pass here permits a render of that motion. It is not production approval.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from body_checks.gate import digest, revision
from body_checks.report import require
from body_checks.screen import _number, screen_frames

BOOK = Path(__file__).with_name("approved_motions.json")
SPEED = ("angular speed", "angular acceleration")
ROOM = 1.02


def measured(capture, scene):
    """Findings of a current capture, and the readings it lacks. Refuses stale or foreign evidence, like screen.py."""
    capture, scene = Path(capture).resolve(), Path(scene).resolve()
    raw = capture.read_bytes()
    data = json.loads(raw)
    require((capture.parent / data["source"]).resolve() == scene, "capture source mismatch")
    require(digest(scene) == data["sha256"], "scene changed since capture")
    report = json.loads(capture.with_name("report.json").read_bytes())
    require(report["captures"][capture.stem] == hashlib.sha256(raw).hexdigest(), "capture changed since body scan")
    require(report["checker"] == revision(), "stale body scan revision")
    names, frames, gaps = data["names"], data["frames"], {}
    for column, name in enumerate(names):
        good = [i for i, row in enumerate(frames) if _number(row[column])]
        lost = sorted(set(range(len(frames))) - set(good))
        if lost:
            require(good, f"{name} was never measured")
            gaps[name] = [data["start"] + i for i in lost]
            for i in lost:          # stands in only so the other checks can run; the gap itself is reported
                frames[i][column] = frames[min(good, key=lambda j: abs(j - i))][column]
    return data, screen_frames(data), gaps


def judge(entry, data, findings, gaps):
    """Everything that is not covered by the accepted motion."""
    require([entry[k] for k in ("start", "end", "fps", "loop")] == [data[k] for k in ("start", "end", "fps", "loop")],
            "not the accepted frame range or speed")
    limits = {(kind, metric, frame): value for kind, metric, frame, value in entry["limits"]}
    blocked = [f"{x['kind']} {x['metric']} at {x['frame']}: {x['value']:.4g}" for x in findings
               if x["value"] > limits.get((x["kind"], x["metric"], x["frame"]), 0) * ROOM]
    for name, frames in gaps.items():
        new = sorted(set(frames) - set(entry["gaps"].get(name, [])))
        if new:
            blocked.append(f"no reading of {name} at {new}")
    return blocked


def check(name, capture, scene, book=BOOK):
    entries = json.loads(Path(book).read_text(encoding="utf8"))
    require(name in entries, f"{name} is not an accepted motion")
    return judge(entries[name], *measured(capture, scene))


def record(name, capture, scene, words, date, also=(), gaps_ok=(), book=BOOK):
    data, findings, gaps = measured(capture, scene)
    other = sorted({x["kind"] for x in findings} - {*SPEED, *also})
    require(not other, f"not covered by the user's word: {other}")
    require(all(n.startswith(tuple(gaps_ok)) for n in gaps) if gaps_ok else not gaps, f"missing readings: {sorted(gaps)}")
    book = Path(book)
    entries = json.loads(book.read_text(encoding="utf8")) if book.is_file() else {}
    require(name not in entries, f"{name} is already recorded; a changed motion needs a new acceptance and a new name")
    entries[name] = dict(accepted=date, words=words, also=sorted(also), start=data["start"], end=data["end"], fps=data["fps"], loop=data["loop"],
                         gaps=gaps, limits=[[x["kind"], x["metric"], x["frame"], round(x["value"], 5)] for x in findings])
    lines = [f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in entries.items()]
    book.write_text("{\n" + ",\n".join(lines) + "\n}\n", encoding="utf8", newline="\n")
    return len(findings)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=("record", "check"))
    p.add_argument("name")
    p.add_argument("capture", type=Path)
    p.add_argument("scene", type=Path)
    p.add_argument("--words")
    p.add_argument("--date")
    p.add_argument("--also", nargs="*", default=())
    p.add_argument("--gaps", nargs="*", default=())
    a = p.parse_args()
    if a.what == "record":
        if not (a.words and a.date):
            p.error("record needs the user's own words and the date")
        print(a.name, record(a.name, a.capture, a.scene, a.words, a.date, a.also, a.gaps), "limits recorded")
    else:
        bad = check(a.name, a.capture, a.scene)
        print(a.name, "passes as accepted" if not bad else "BLOCKED: " + "; ".join(bad))
        sys.exit(bool(bad))
