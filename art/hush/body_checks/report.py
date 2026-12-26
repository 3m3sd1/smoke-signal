"""Offline regression analysis. Values use Blender units unless labelled."""
import hashlib
import json
import math
from pathlib import Path
from .speed import LIMIT, angular_speed


def require(condition, error):
    if not condition:
        raise ValueError(error)


def ranges(frames):
    intervals = []
    for n in frames:
        if intervals and intervals[-1][1] == n-1:
            intervals[-1][1] = n
        else:
            intervals.append([n,n])
    return ", ".join(str(x) if x==y else f"{x}–{y}" for x,y in intervals)


def risk(name):
    if ".intersects." in name and (name.startswith(("upper.cuff.", "upper.hand.")) or
            name in {"upper."+part+".intersects.hood" for part in ("grip","guard","tip","scarf.high","scarf.low")}
            or name=="upper.collar.intersects.tunic"):
        return .5
    if name.endswith(".sole.ground_z"):
        return .015
    if name.startswith("leg.") and name.endswith("_overlap"):
        return .01
    if name.startswith("rig."):
        if name.endswith("rest_scale_error") or name.endswith("scale_spread"):
            return .05
        if name.endswith("turn_deg"):
            return 35.
        if name.startswith("rig.Shoulder.") and name.endswith(".socket"):
            return .344
        if name.startswith(("rig.Elbow.","rig.Hand.","rig.Shin.","rig.Ankle.")) and name.endswith(".socket"):
            return .01
    return None


def delayed_catches(data, loop):
    """Find sustained opposing vertical travel followed by rapid elbow recovery."""
    count = len(data["frames"])
    window = max(1, round(data["fps"]*.1))
    for side in "LR":
        metric = f"arm.{side}.elbow_z"
        if metric not in data["names"]:  # historical diagnostic captures
            continue
        e, w = (data["names"].index(f"arm.{side}.{part}_z") for part in ("elbow","wrist"))
        path = [(row[e],row[w]) for row in data["frames"]]
        if loop:
            path *= 2
        def opposing(i):
            a,b = path[i],path[i+1]
            return None not in a+b and b[0]<a[0] and b[1]>a[1]
        for i in range(count if loop else count-1):
            if not opposing(i) or ((i or loop) and opposing((i-1)%count)):
                continue
            j = i+1
            while j+1<len(path) and opposing(j):
                j += 1
            drop = path[i][0]-path[j][0]
            lift = path[j][1]-path[i][1]
            if j-i<2 or drop<.02 or lift<.08:
                continue
            for k in range(j+1,min(j+window+1,len(path),i+count)):
                if path[k][0] is None:
                    break
                recovery = path[k][0]-path[j][0]
                if recovery>=.04:
                    start,turn,end = (data["start"]+n%count for n in (i,j,k))
                    yield dict(metric=metric,kind="delayed elbow catch",ranges=f"{start} → {turn} → {end}",
                               peak=end,reference=None,candidate=recovery,threshold=.04,
                               elbow_drop=drop,wrist_lift=lift,turn=turn)
                    break


def compare(ref, cur, loop):
    for key in ("names","rules","start","end","fps","mode","blender"):
        require(ref[key]==cur[key], f"Different {key}. Use a phase-matched baseline and one capture configuration.")
    names = cur["names"]
    fps = cur["fps"]
    require(math.isfinite(fps) and fps>0, "Invalid playback fps")
    start,end = cur["start"],cur["end"]
    count = end-start+1
    require(count>0 and names and len(set(names))==len(names) and set(names)==cur["rules"].keys(), "Invalid metric coverage")
    for data in (ref,cur):
        require(data.get("loop") is loop,"Inconsistent loop capture")
        require(len(data["frames"])==count and all(len(row)==len(names) for row in data["frames"]), "Incomplete frame coverage")
    findings = []
    for i,name in enumerate(names):
        rel,floor = cur["rules"][name]
        require(all(math.isfinite(x) and x>=0 for x in (rel,floor)), "Invalid threshold")
        a,b = ([row[i] for row in d["frames"]] for d in (ref,cur))
        issues = {}
        def flag(kind,idx,v,w,limit,score):
            row = issues.setdefault(kind, {"metric":name,"kind":kind,"frames":[],"score":-1})
            row["frames"].append(start+idx)
            if score>row["score"]:
                row.update(peak=start+idx,reference=v,candidate=w,threshold=limit,score=score)
        for j,(v,w) in enumerate(zip(a,b)):
            if v is None or w is None:
                flag("unverified",j,v,w,None,0)
                continue
            require(math.isfinite(v) and math.isfinite(w), f"Non-finite value for {name}")
            lim = max(rel*abs(v),floor)
            if abs(w-v)>lim+1e-6:
                flag("change",j,v,w,lim,abs(w-v)-lim)
            cap = risk(name)
            # Negative ground heights/overlap indicate sinking or separation.
            if name.endswith((".sole.ground_z","_overlap")):
                rv,rw=-v,-w
            else:
                rv,rw=v,w
            if cap is not None and rw>cap+1e-6:
                flag("shared risk" if rv>cap+1e-6 else "new risk",j,v,w,cap,rw-cap)
            if (j or loop) and a[j-1] is not None and b[j-1] is not None:
                speed = angular_speed(name, b[j-1], w, fps)
                if speed is not None and speed > LIMIT:
                    baseline = angular_speed(name, a[j-1], v, fps)
                    flag("angular speed (deg/s)", j, baseline, speed, LIMIT, speed-LIMIT)
                    issues["angular speed (deg/s)"].setdefault("pairs", []).append(
                        dict(start=start+j-1 if j else end, end=start+j,
                             reference=baseline, candidate=speed))
                av,bv = v-a[j-1],w-b[j-1]
                step_limit = max(lim,rel*abs(a[j-1]),abs(av)+lim*.5)
                if (av*bv<0 and min(abs(av),abs(bv))>.1*lim and
                        abs(bv-av)>max(lim,rel*abs(a[j-1]))+1e-6):
                    limit=max(lim,rel*abs(a[j-1]))
                    flag("reversal" if j else "seam reversal",j,av,bv,limit,abs(bv-av)-limit)
                elif abs(bv)>step_limit+1e-6:
                    flag("seam" if not j else "step",j,av,bv,step_limit,abs(bv)-step_limit)
        findings.extend(issues.values())
    for row in findings:
        row["ranges"] = ranges(row.pop("frames"))
        del row["score"]
    findings.extend(delayed_catches(cur,loop))
    return findings


def publish(folder,ref,cur,loop,stamp,binding=None):
    issues = compare(ref,cur,loop)
    checks = {n: hashlib.sha256((folder/(n+".json")).read_bytes()).hexdigest() for n in ("reference","candidate")}
    report = dict(schema=1,binding=binding,checker=stamp,loop=loop,captures=checks,start=cur["start"],end=cur["end"],
                  metrics=len(cur["names"]),findings=issues)
    (folder/"report.json").write_text(json.dumps(report,indent=2,allow_nan=False),encoding="utf8")
    def fmt(x):
        return "unknown" if x is None else f"{x:.5g}"
    lines = ["# Whole-body comparison", "",
             f"Frames {cur['start']}–{cur['end']} at {cur['fps']:g} fps. {len(cur['names'])} measurements per frame. Loop comparison {loop}.",
             "",f"Reference {ref['source']}","",f"Candidate {cur['source']}","",
             "A change needs review. A step compares signed frame deltas. A shared risk exceeds the same limit in both files. The peak is the largest threshold excess.",
             "","| ID | Check | Metric | Frames | Peak | Reference | Candidate | Limit |","|---|---|---|---|---:|---:|---:|---:|"]
    for i,r in enumerate(issues,1):
        lines.append(f"| {i} | {r['kind']} | {r['metric']} | {r['ranges']} | {r['peak']} | {fmt(r['reference'])} | {fmt(r['candidate'])} | {fmt(r['threshold'])} |")
    (folder/"report.md").write_text("\n".join(lines)+"\n",encoding="utf8")

    return 1 if issues else 0
