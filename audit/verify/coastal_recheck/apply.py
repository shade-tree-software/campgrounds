#!/usr/bin/env python3
"""Apply coastal re-check results (results/<id>.json) to campgrounds.json.

    python3 -I audit/verify/coastal_recheck/apply.py [--apply] id ...

Sets waterfront to the proposed value and prepends the new evidence to the stored
waterfront_evidence (the old text is kept after 'Previous:'). note_line is printed
for a hand edit, never written. Applied results move to results/applied/.
Dry run unless --apply.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, ROOT)
import campground_store  # noqa: E402

VALUES = {"coastal shore", "coastal inland", "bayfront", "lakefront", "bayview", "lakeview",
          "riverfront", "riverview", "creekside", "pond", "not waterfront"}
ids = [int(a) for a in sys.argv[1:] if a.isdigit()]
cg = campground_store.load(os.path.join(ROOT, "campgrounds.json"))
by = {e["id"]: e for e in cg}
done = []
for i in ids:
    r = json.load(open(os.path.join(HERE, "results", f"{i}.json"), encoding="utf-8"))
    e = by[i]
    assert r["proposed"] in VALUES, (i, r["proposed"])
    old = e.get("waterfront")
    # An owner-audited value (--AWH) changes only on AWH's word (Lamoine 4173).
    if ("--AWH" in (e.get("note") or "") + (e.get("waterfront_evidence") or "")
            and r["proposed"] != old and "AWH 2026" not in r["evidence"]):
        print(f"  HOLD {i} {e['name']}: --AWH entry, ask AWH first"); continue
    print(f"  {i} {e['state']} {e['name']}: {old} -> {r['proposed']} ({r['basis']}, {r['confidence']})")
    if r.get("note_line"):
        print(f"      NOTE LINE (hand edit): {r['note_line']}")
    for f in r.get("flags") or []:
        print(f"      FLAG {f}")
    e["waterfront"] = r["proposed"]
    e["waterfront_evidence"] = r["evidence"].strip() + " | Previous: " + (e.get("waterfront_evidence") or "")
    done.append(i)
if "--apply" in sys.argv and done:
    campground_store.save(cg, os.path.join(ROOT, "campgrounds.json"))
    os.makedirs(os.path.join(HERE, "results", "applied"), exist_ok=True)
    for i in done:
        os.replace(os.path.join(HERE, "results", f"{i}.json"),
                   os.path.join(HERE, "results", "applied", f"{i}.json"))
    print("written", len(done))
