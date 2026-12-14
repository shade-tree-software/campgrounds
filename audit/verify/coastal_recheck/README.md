# Coastal shore re-check (AWH 2026-12-14: "yes, run a dedicated pass")

The 2026-11-28 rename (commit 0209f076) turned 95 big-water `bayview` and 30 Great-Lake
`lakeview` entries into `coastal shore` mechanically. Many of those view calls rested on
operator prose only; Vanderbilt County Park 3963 (MI) turned out to have no view
(coastal inland, 3bbace9d). This pass re-judges the rest from imagery, heights and photos.

- 125 renamed; 3 gone, 2 already down to coastal inland, 2 back to bayview; 3 re-verified
  since with a real sightline (7039, 12684, 13564) - skipped. 115 queued in
  batches/cs-01 .. cs-12 (ten each, by state).
- Per batch: fill brief_template.txt (__BATCH__ = cs-NN, __SCRATCH__ = a scratch dir),
  ONE agent at a time (alternating with phase 7 batches), results/<id>.json, then
  `python3 -I audit/verify/coastal_recheck/apply.py --apply <ids>` (dry run without
  --apply; note lines are printed for a hand edit), commit.

NEXT: cs-01.
