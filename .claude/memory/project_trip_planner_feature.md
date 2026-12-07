---
name: project-trip-planner-feature
description: "Trip planner: step 1 (read-only /plans viewer, contributor-only) BUILT 2026-11-30; plan->trip conversion and editing LATER; plans live in gitignored trip_data/trip_plans/"
metadata:
  node_type: memory
  type: project
  originSessionId: e7b48c5d-c302-4ad2-ae35-950406c4c26e
  modified: 2026-11-29T17:01:06.598Z
---

AWH 2026-11-29: "I'd like to add a trip planner and viewer capability to the EKKO app, but not right now."

**AWH 2026-11-30: "1 now, 3 later, editing later".** Step 1 BUILT: a read-only viewer at `/plans` and `/plans/<slug>` (`trip_plans.py` + `templates/trip_plans.html` / `trip_plan.html`, `tests/test_trip_plans.py`, detail in docs/pages.md). It checks each stop against the live DB: dropped, closed, season, limits, dump/water, booking window. Step 3 (turn a plan into a trip) and browser editing wait until AWH asks. **Visibility was my default, AWH did not answer it:** contributors only, never share links or the campgrounds-only role. Revisit if AWH says otherwise.

The first planned trip (a fall 2027 Grand Canyon loop, 29 days since the 2026-11-30 reroute: out via Corridor H, the Hal Rogers Parkway, US-68, US-60 and US-400 across Kansas, i.e. south of Lexington/St. Louis/Kansas City, no Babcock; home via US-60, Socorro, US-60/US-54 to Santa Rosa (AWH: not via Albuquerque), I-40; uploaded to PA 2026-11-30) is saved in **`trip_data/trip_plans/2027-fall-grand-canyon.json`** (structured: per-day `campground_id`, nights, miles, drive_hours, route text, `dump` / `potable_water` true/false/null, notes, cautions) plus a readable `.md` beside it. The JSON was shaped to seed the planner: stops reference campgrounds by id, like trips do.

**Why it lives in trip_data/ (gitignored):** the repo is PUBLIC, and a dated future itinerary says when the house is empty. Keep exact travel dates out of tracked files, this memory included. **Moving plans (2026-11-30, AWH approved):** `./plan-pa.sh status|pull|push <slug>` moves plans to and from PA, hash-guarded both ways. Uploads go through the deploy key's `put-plan` command. `sync-from-pa.sh` now skips `trip_plans/` (and `--delete` can no longer remove plans), so after editing a plan locally, PUSH it, or PA keeps the old one.

**How to apply when the feature starts:** planning rules AWH gave are in [[user-trip-driving-limits]]. Leg distances came from the OSRM router the campground map's route tool already uses (car-speed times). Dump/water facts came from each entry's `facilities`/`hookups`, and the unknowns were in states phase 7 hadn't reached ([[project-phase7-verification]]).

Third plan: `2026-winter-fort-myers` (rebuilt 2026-12-07). Down: I-95 to north of Jacksonville, nights at Little Pee Dee SP and Lake Dorr (Ocala NF), 4 nights at Encore Gulf Air. Home: Rodman, Ponderosa RV Park (GA), Hagan-Stone (NC); AWH avoids the Statesboro bypass (Clito Road, or Millen/Metter routings). Offered but not chosen yet: Magnolia Springs in place of Ponderosa (most even days). Plan maps now label each stop with its date. Lesson: in late December nothing with dump + water is open on US-29 between Lynchburg and Reidsville.

**Editing BUILT 2026-12-07 (AWH asked):** swap a night's campground (Replace… on the day card, or "Put in plan" in a campground-map popup with ?plan=) and edit a leg's waypoints (Edit route: click line to add, drag, click to remove). Browser re-routes flagged legs via OSRM; Undo via trip_data/trip_plans/.history/. Edits made on PA must be pulled (`./plan-pa.sh pull`) before editing locally. Details in docs/pages.md and CLAUDE.md "Trip plan edits".

**Every plan needs `route_anchor`** (the public point near home, same as the Fort Myers plan's): without it the home legs draw as dashed lines on the plan page and not at all on the campground map. Added to the Rockies and Grand Canyon plans 2026-12-07.
