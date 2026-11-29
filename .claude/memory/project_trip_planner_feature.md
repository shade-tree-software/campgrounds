---
name: project-trip-planner-feature
description: "AWH wants a trip planner + viewer in the EKKO app LATER (not now, 2026-11-29); first plan saved as JSON+MD in trip_data/trip_plans/ as its seed"
metadata:
  node_type: memory
  type: project
  originSessionId: e7b48c5d-c302-4ad2-ae35-950406c4c26e
  modified: 2026-11-29T17:01:06.598Z
---

AWH 2026-11-29: "I'd like to add a trip planner and viewer capability to the EKKO app, but not right now. We'll do that later." Don't start it until AWH asks.

The first planned trip (a fall 2027 Grand Canyon loop, 28 days, out through Kansas/Colorado/Utah, home on I-40) is saved in **`trip_data/trip_plans/2027-fall-grand-canyon.json`** (structured: per-day `campground_id`, nights, miles, drive_hours, route text, `dump` / `potable_water` true/false/null, notes, cautions) plus a readable `.md` beside it. The JSON was shaped to seed the planner: stops reference campgrounds by id, like trips do.

**Why it lives in trip_data/ (gitignored):** the repo is PUBLIC, and a dated future itinerary says when the house is empty. Keep exact travel dates out of tracked files, this memory included. **Caveat:** the file exists only on this machine. `./sync-from-pa.sh --delete` mirrors PA's trip_data/ and would remove it; plain sync and backup.sh are fine.

**How to apply when the feature starts:** planning rules AWH gave are in [[user-trip-driving-limits]]. Leg distances came from the OSRM router the campground map's route tool already uses (car-speed times). Dump/water facts came from each entry's `facilities`/`hookups`, and the unknowns were in states phase 7 hadn't reached ([[project-phase7-verification]]).
