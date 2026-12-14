import json, re, sys
S = sys.argv[1]
snaps = ["972bf9ab", "227cad15", "85171121", "6bd40e86", "22e1e7f6"]
data = {s: {e["id"]: e for e in json.load(open(f"{S}/cg_{s}.json"))} for s in snaps}
live = {e["id"] for e in json.load(open(f"{S}/cg_9d0403ed.json"))}
drops = {}
for l in open("audit/price_research/dropped_2026-10-19.jsonl"):
    x = json.loads(l)
    if x.get("action") == "removed" and re.search(r"gate", x["why"].split("(AWH")[0], re.I):
        drops[x["id"]] = dict(src="oct-sweep", state=x["state"], name=x["name"], why=x["why"].split(" (AWH 2026-10-19 standing")[0], evidence="")
for x in json.load(open("audit/verify/removals.json")):
    if re.search(r"price|gate", x["reason"], re.I) and not re.search(r"minimum|long-stay test", x["reason"], re.I):
        drops[x["id"]] = dict(src="phase7", state=x["state"], name=x["name"], why=x["reason"], evidence=x["evidence"])
out = []
for i, d in drops.items():
    if i in live: continue
    e = None
    for s in reversed(snaps):
        if i in data[s]: e = data[s][i]; break
    fees = (e or {}).get("fees") or {}
    note = (e or {}).get("note") or ""
    txt = " ".join([d["why"], d["evidence"], note, fees.get("note", "") if isinstance(fees, dict) else ""])
    cad = d["state"] in ("ON","QC","BC","AB","SK","MB","NB","NS","PE","NL")
    gate = 69 if cad else 50
    amts = [float(a) for a in re.findall(r"\$\s?(\d{2,3}(?:\.\d\d)?)", txt)]
    cheap = sorted({a for a in amts if 15 <= a <= gate})
    words = re.findall(r"un-?serviced|no[- ]hook-?ups?|dry (?:camp|site)|primitive|non-?electric|water[- ]only|without (?:hookups|electric)|rustic|boondock", txt, re.I)
    d.update(id=i, found=bool(e), cheap=cheap, words=sorted({w.lower() for w in words}),
             fees={k: fees.get(k) for k in ("nightly_low", "nightly_high", "currency")} if fees else {},
             website=(e or {}).get("website"), phone=(e or {}).get("phone"), location=(e or {}).get("location"),
             hookups=(e or {}).get("hookups"), note=note)
    out.append(d)
json.dump(out, open(f"{S}/all.json", "w"), ensure_ascii=False, indent=1)
flag = [d for d in out if d["cheap"] or d["words"]]
print("drops", len(out), "notfound", sum(not d["found"] for d in out), "flagged", len(flag))
from collections import Counter
print(Counter(d["src"] for d in flag))
for d in flag: print(d["id"], d["state"], d["name"][:40], d["cheap"], d["words"], d["fees"].get("nightly_low"))
