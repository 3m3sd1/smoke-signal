"""Validate a private Hush review record. Never send this record to blind reviewers."""

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
from body_checks.gate import validate_body
from orbit.gate import validate_orbit


def example():
    read = dict(reviewer="", at="", independent=False, blind=False, unprompted=False,
                actual_size=False, normal_speed=False, continuous=False,
                observation="", verdict="unverified", version="", sha256="")
    trait = dict(name="", reference="", phase="", view="", evidence="", verdict="unverified")
    informed = dict(reviewer="", at="", version="", sha256="", independent=False,
                    all_frames=False, whole_character=False, frames="", views="",
                    temporal=dict(continuous_normal_speed=False, slow_playback=False,
                                  ordered_frames=False, joint_paths="", delayed_catches="",
                                  reversals="", twist="", braking="", verdict="unverified"),
                    joins_and_seams="", awkward_shapes="", verdict="unverified")
    approval = dict(decision="pending", at="", version="", sha256="", human="", evidence="")
    body = dict(report="",sha256="",version="",proof_sha256="",candidate_sha256="",
                baseline_reason="",loop=None,resolutions={})
    orbit = dict(manifest="",manifest_sha256="",reviews="",reviews_sha256="")
    route = dict(name="", proof="", sha256="", prior_failures=[],body=body,orbit=orbit,
                 retry=dict(root_cause="", assisted_evidence="", changed_hypothesis=""),
                 reads=[read.copy(), read.copy()], informed=informed, traits=[trait],
                 approval=approval)
    return dict(version="", intent="", confirmed_criteria=[""], proposed_criteria=[],
                routes=[route])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, keys):
    require(isinstance(obj, dict), "expected an object")
    for key in keys.split():
        value = obj.get(key)
        require(isinstance(value, str) and value.strip(), f"missing {key}")


def entries(obj, key, minimum=1):
    items = obj.get(key)
    require(isinstance(items, list) and len(items) >= minimum,
            f"{key} must be a list with at least {minimum} entries")
    return items


def identity(name):
    return " ".join(name.casefold().split())


# The upper-body profile measures gloves as hands and scarf lining as neck.
GARMENTS = {"collar", "neck", "knot", "scarf.high", "scarf.low", "strap.front",
            "strap.rear", "cuff.L", "cuff.R", "hand.L", "hand.R", "tunic",
            "mask", "rim", "hood", "lining"}


def garment_overlap(row, capture):
    metric = row["metric"]
    if not metric.endswith("_overlap"):
        left, separator, right = metric.removeprefix("upper.").partition(".intersects.")
        if not separator or left not in GARMENTS or right not in GARMENTS:
            return False
    # The report records deltas for steps and reversals. Inspect the actual
    # contact at both endpoints, including the last frame for a loop seam.
    column = capture["names"].index(metric)
    for span in row["ranges"].split(", "):
        bounds = span.split("–")
        for frame in range(int(bounds[0]), int(bounds[-1]) + 1):
            index = frame - capture["start"]
            if capture["frames"][index][column] > 0:
                return True
            if row["kind"] in ("step", "reversal", "seam", "seam reversal"):
                if capture["frames"][index - 1][column] > 0:
                    return True
    return False


def check_contacts(body, report, capture):
    # validate_body has already recomputed these findings and checked every
    # resolution. Keep review policy outside the hashed measurement modules.
    for number, row in enumerate(report["findings"], 1):
        answer = body["resolutions"][str(number)]
        metric = row["metric"]
        contact = ".intersects." in metric or metric.endswith(("_overlap", ".sole.ground_z"))
        if not contact and "classification" not in answer:
            continue
        label = f"body finding {number} ({metric})"
        overlap = garment_overlap(row, capture)
        if overlap and answer.get("classification") == "structural-risk" and metric.endswith("_overlap"):
            # Projected bounds can overlap even when the surfaces do not.
            fields(answer, "bounds_only")
        elif overlap:
            require(answer.get("classification") == "concealed-garment" and
                    answer["decision"] == "intended",
                    f"{label} requires intended concealed-garment classification")
            fields(answer, "intent concealment")
            continue
        require(answer.get("classification") == "structural-risk" and
                answer["decision"] == "verified-safe",
                f"{label} requires investigated, verified-safe structural-risk classification")
        fields(answer, "investigation")


def check_route(route, version, directory, stage):
    fields(route, "name proof sha256")
    history = entries(route, "prior_failures", 0)
    for failure in history:
        fields(failure, "version issue")
    versions = {identity(item["version"]) for item in history}
    require(len(versions) == len(history) and identity(version) not in versions,
            "use distinct versions for failures and candidate")
    if len(history) >= 2 and identity(history[-1]["issue"]) == identity(history[-2]["issue"]):
        retry = route.get("retry")
        fields(retry, "changed_hypothesis")
        require(any(isinstance(retry.get(k), str) and retry[k].strip()
                    for k in ("root_cause", "assisted_evidence")),
                "supply root_cause or assisted_evidence before retrying")

    proof = directory / route["proof"]
    require(proof.suffix.lower() in {".mp4", ".webm", ".mov", ".gif", ".mkv", ".avi", ".apng"},
            "expected timed proof media")
    require(proof.is_file() and proof.stat().st_size, "missing or empty proof")
    digest = hashlib.sha256()
    with proof.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    require(digest.hexdigest() == route["sha256"], "proof SHA256 mismatch")
    try:
        validate_body(route.get("body"),directory,version,route["sha256"])
    except (KeyError,TypeError,IndexError,AttributeError) as error:
        raise ValueError("malformed body evidence") from error

    def event(record):
        fields(record, "version sha256 at")
        require(record["version"] == version and record["sha256"] == route["sha256"],
                "review or approval refers to a different version or proof")
        require(record["at"].endswith("Z") and "T" in record["at"], "use UTC timestamps ending in Z")
        return datetime.fromisoformat(record["at"][:-1] + "+00:00")

    reviewers = set()
    times = []
    for read in entries(route, "reads", 2):
        fields(read, "reviewer observation")
        reviewer = identity(read["reviewer"])
        require(reviewer not in reviewers, "duplicate blind reviewer")
        reviewers.add(reviewer)
        for key in ("independent", "blind", "unprompted", "actual_size", "normal_speed", "continuous"):
            require(read.get(key) is True, f"blind read requires {key}")
        require(read.get("verdict") == "correct", "every blind read must be correct and unambiguous")
        times.append(event(read))

    review = route.get("informed")
    fields(review, "reviewer frames views joins_and_seams awkward_shapes")
    reviewed = event(review)
    require(max(times) < reviewed, "complete blind reads before informed review")
    for key in ("independent", "all_frames", "whole_character"):
        require(review.get(key) is True, f"informed review requires {key}")
    require(review.get("verdict") == "pass", "informed review did not pass")
    motion = review.get("temporal")
    require(isinstance(motion, dict), "missing temporal review")
    for key in ("continuous_normal_speed", "slow_playback", "ordered_frames"):
        require(motion.get(key) is True, f"temporal review requires {key}")
    fields(motion, "joint_paths delayed_catches reversals twist braking")
    require(motion.get("verdict") == "pass", "temporal review did not pass")
    require(identity(review["reviewer"]) not in reviewers, "use a separate informed reviewer")
    # Use the range and rate of the verified Blender capture, never a reviewer's
    # free-text declaration or a potentially shortened orbit manifest.
    body = route["body"]
    report = directory / body["report"]
    capture = json.loads((report.parent/"candidate.json").read_text(encoding="utf8"))
    check_contacts(body, json.loads(report.read_text(encoding="utf8")), capture)
    try:
        validate_orbit(route.get("orbit"), directory, route=route["name"], version=version,
                       proof=route["sha256"], candidate=body["candidate_sha256"],
                       start=capture["start"], end=capture["end"], fps=capture["fps"],
                       loop=body["loop"], reviewer=review["reviewer"])
    except (KeyError, TypeError, IndexError, AttributeError, OverflowError) as error:
        raise ValueError("malformed orbit evidence") from error
    for trait in entries(route, "traits"):
        fields(trait, "name reference phase view evidence")
        require(trait.get("verdict") == "pass", f"mandatory trait did not pass: {trait['name']}")

    approval = route.get("approval")
    fields(approval, "decision")
    if stage == "review" and approval["decision"] == "pending":
        return
    require(approval["decision"] == "approved", "human approval pending or rejected")
    fields(approval, "human evidence")
    require(event(approval) > reviewed, "approval must follow informed review")


def validate(record, directory, stage="approval"):
    fields(record, "version intent")
    confirmed = entries(record, "confirmed_criteria")
    proposed = entries(record, "proposed_criteria", 0)
    require(all(isinstance(item, str) and item.strip() for item in confirmed + proposed),
            "criteria must be nonempty strings")
    require(set(map(identity, confirmed)).isdisjoint(map(identity, proposed)),
            "criterion listed as both confirmed and proposed")
    names = set()
    viewers = set()
    informed = set()
    for index, route in enumerate(entries(record, "routes"), 1):
        try:
            check_route(route, record["version"], directory, stage)
            informed.add(identity(route["informed"]["reviewer"]))
            for read in route["reads"]:
                viewer = identity(read["reviewer"])
                require(viewer not in viewers, "use fresh blind viewers for each route")
                viewers.add(viewer)
            require(not informed.intersection(viewers), "keep informed and blind reviewers separate across routes")
            name = identity(route["name"])
            require(name not in names, "duplicate route")
            names.add(name)
        except (ValueError, OSError) as error:
            raise ValueError(f"route {index}: {error}") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", nargs="?", type=Path)
    parser.add_argument("--example", action="store_true", help="print an incomplete private template")
    parser.add_argument("--stage", choices=["review", "approval"], default="approval",
                        help="review allows pending human approval")
    args = parser.parse_args()
    if args.example and not args.record:
        print(json.dumps(example(), indent=2))
        return 0
    if not args.record or args.example:
        parser.error("provide a record path or --example")
    try:
        record = json.loads(args.record.read_text(encoding="utf-8-sig"))
        validate(record, args.record.parent, args.stage)
    except (ValueError, OSError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {args.stage} evidence for {record['version']} ({len(record['routes'])} routes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
