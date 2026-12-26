"""Print a route's orbit block. This never creates verdicts or grants approval."""
import argparse
import hashlib
import json
import os
from pathlib import Path


def evidence(folder, directory):
    block = {}
    for key in ("manifest", "reviews"):
        path = folder / (key + ".json")
        block[key] = Path(os.path.relpath(path, directory)).as_posix()
        block[key + "_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    return block


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Capture folder containing manifest.json and reviews.json")
    parser.add_argument("record", type=Path, help="Review record whose directory anchors relative paths")
    args = parser.parse_args()
    try:
        print(json.dumps({"orbit": evidence(args.folder.resolve(), args.record.resolve().parent)}, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
