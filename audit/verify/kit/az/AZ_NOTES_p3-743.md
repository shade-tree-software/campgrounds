# AZ p3-743 working notes (2026-12-01)

Results written: 11386 11488 11529 11389 11564 11319 11567 11489 11545 14852 14850 (all eleven). apply.py dry run: 11 ready, 11 note rewrites, no "!!".

## Lessons / tool notes
- Esri export (sat.py/satpts.py) returns HTTP 500 at small extents; tilepts.py / satz.py (tile stitching) work.
- EPQS hangs; 3DEP ImageServer getSamples (w/el.py) works, retry on 502/504.
- gm.py / pw.py need PYTHONPATH=/home/andrew/.cache/ekko-pw and NO `python3 -I`.
- Newbook (Desert Gardens): plain GET with available_from/available_to returns the form only; the rates load by ajax -> pw.py on the same URL gives per-category $/night.
- desertpueblorv.com has an incomplete TLS chain: curl fails (curl -k was refused by the permission system); headless Chrome loads it.
- Squarespace/Muse sites put rate tables in images (Cottonwood Springs, Desert Palms): fetch the image and view it.

## Decisions to report
- Drop candidates: 11488 (Google 3.9/235), 11564 (Adults Only + residential), 14852 (over-55 + $53 winter, no gateway), 14850 (55+, mostly seasonal).
- Waterfront: 11386 lakefront confirmed (site 44, 56); 11389 creekside confirmed (sites 0021-0023 by lidar under canopy).
- Policy contradiction: 11319 Navajo-run, "National Park Passes or Discount cards are not accepted", FCFS, year-round.
- Leads: Spider Rock Campground (Chinle, Navajo-run, private) not in DB - unvetted.
