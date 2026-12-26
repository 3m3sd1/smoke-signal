"""Validate whole-body evidence before Hush review. No Blender or NumPy required."""
import hashlib
import json
from pathlib import Path
from .report import compare,require

METRICS = Path(__file__).with_name("metrics.json")
PROFILE = json.loads(METRICS.read_text())
MODULES = ("gate", "capture", "arms", "lower", "upper", "report", "run", "speed")
REGIONS = ("rig.", "upper.", "arm.L.", "arm.R.", "torso.", "hips.",
           "leg.L.", "leg.R.", "boot.L.", "boot.R.")


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()


def revision():
    return {m:digest(Path(__file__).with_name(m+".py")) for m in MODULES} | {"profile": digest(METRICS)}


def validate_body(record, directory, version, proof):
    require(isinstance(record,dict), "missing whole-body evidence")
    require(record.get("version")==version and record.get("proof_sha256")==proof,
            "body evidence must identify this version and proof")
    for field in ("report","sha256","baseline_reason","candidate_sha256"):
        require(isinstance(record.get(field),str) and record[field].strip(),f"missing body {field}")
    path = directory/record["report"]
    require(digest(path)==record["sha256"], "body report changed")
    result = json.loads(path.read_text(encoding="utf8"))
    require(isinstance(result,dict) and result.get("schema")==1 and
            result.get("checker")==revision(), "body checker changed or missing")
    require(isinstance(record.get("loop"),bool) and result.get("loop") is record["loop"],
            "missing or inconsistent body loop coverage")
    require(result.get("binding")==dict(version=version,proof_sha256=proof),
            "scan is diagnostic or bound to another proof")
    samples = []
    for label in ("reference","candidate"):
        raw = path.parent/(label+".json")
        require(digest(raw)==result["captures"][label],"body capture changed")
        data = json.loads(raw.read_text(encoding="utf8"))
        require(digest(path.parent/data["source"])==data["sha256"], f"{label} blend changed")
        samples.append(data)
    ref,cur = samples
    require(cur["rules"]==PROFILE and cur["names"]==sorted(PROFILE),"partial or modified metric profile")
    require(cur["sha256"]==record["candidate_sha256"],"wrong body candidate")
    require(ref["sha256"]!=cur["sha256"],"body comparison cannot use a copy of itself")
    require(all(any(n.startswith(region) for n in cur["names"]) for region in REGIONS),
            "missing body region")
    require(result["start"]==cur["start"] and result["end"]==cur["end"] and
            result["metrics"]==len(cur["names"]), "body coverage mismatch")
    findings = compare(ref,cur,result["loop"])
    require(findings==result["findings"],"inconsistent body report")
    resolutions = record.get("resolutions",{})
    require(isinstance(resolutions,dict),"expected body resolutions keyed by finding ID")
    for i,row in enumerate(findings,1):
        require(row["kind"]!="unverified",f"body finding {i} lacks measurement")
        answer = resolutions.get(str(i))
        require(isinstance(answer,dict) and answer.get("decision") in ("intended","verified-safe")
                and isinstance(answer.get("evidence"),str) and answer["evidence"].strip(),
                f"unresolved body finding {i}: {row['metric']}")
