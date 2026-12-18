# usage: python3 -I audit/verify/kit/or/apply_parent_edits.py <lead result json> <lead slug> [--apply]
# Applies a split lead's "parent_edits" block to the parent entry (written by the lead verifier).
# Each changed group is {"from", "to", "provenance_source"}: "from" must match what is stored (asserted),
# "to" replaces it, and the provenance becomes manual with today's date. waterfront_evidence and
# inclusion_evidence are APPENDED (the audit record keeps its history). name/note/waterfront/location are
# {"from","to"}. Keys holding a plain string ("values unchanged ...") are informational and skipped.
import json, sys, os, datetime
sys.path.insert(0, os.path.abspath('.'))
import campground_store
src, slug = sys.argv[1], sys.argv[2]
APPLY = '--apply' in sys.argv
D = datetime.date.today().isoformat()
pe = json.load(open(src, encoding='utf-8'))['parent_edits']
P = 'campgrounds.json'
d = campground_store.load(P)
by = {c['id']: c for c in d}
c = by[pe['id']]
assert '--AWH' not in (c.get('note') or ''), 'parent carries --AWH text: apply by hand'
GROUPS = ('sites', 'hookups', 'facilities', 'fees', 'season', 'booking')
for k in ('name', 'note', 'waterfront', 'location', 'phone', 'website'):
    v = pe.get(k)
    if isinstance(v, dict) and 'to' in v:
        assert c.get(k) == v['from'], (k, c.get(k), v['from'])
        print(f'{k}: {v["from"]!r} -> {v["to"]!r}')
        c[k] = v['to']
        if k == 'location':
            print('  !! location changed: re-fetch elevation by hand')
for k in GROUPS:
    v = pe.get(k)
    if isinstance(v, dict) and 'to' in v:
        if 'from' in v:
            assert c.get(k) == v['from'], (k, c.get(k), v['from'])
        prov = c.setdefault('provenance', {}).get(k, {})
        assert prov.get('method') not in ('reported',) or '--AWH' not in json.dumps(prov), k
        print(f'{k}: {json.dumps(c.get(k))[:120]} -> {json.dumps(v["to"])[:120]}')
        c[k] = v['to']
        c['provenance'][k] = {'source': v.get('provenance_source') or v.get('source') or f'lead {slug}', 'checked': D, 'method': 'manual'}
for k in ('waterfront_evidence', 'inclusion_evidence'):
    v = pe.get(k)
    if isinstance(v, dict):
        v = v.get('append')
    if isinstance(v, str) and v.strip():
        c[k] = (c.get(k) or '').rstrip() + f' | {slug} ({D}): ' + v.strip()
        print(f'{k}: appended {len(v)} chars')
if APPLY:
    campground_store.save(d, P)
    print('written')
else:
    print('dry run (pass --apply)')
