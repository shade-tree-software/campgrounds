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

Plans as of 2026-12-09 (all three in sync with PA; PA is authoritative, `./plan-pa.sh pull` before any local edit; limits are now 8.5 h / 10 h DOOR TO DOOR, see [[user-trip-driving-limits]]):
- `2026-winter-fort-myers`: down I-95 to north of Jacksonville, Little Pee Dee SP, Juniper Springs (AWH's PA edit; the 8.7 h day 2 is the allowed long day), 4 nights Encore Gulf Air. Home (AWH's PA edits): Rodman, George L. Smith SP, Lake Reidsville, Charlotte routing (I-77/I-85). AWH avoids the Statesboro bypass (Clito Road / Millen / Metter routings). Roadside gap on the Callahan-Twin City day filled 2026-12-07 (Folkston Funnel, Bill Morris Park Jesup, Jack Hill SP); nothing else worth stopping at between them.
- `2027-summer-canadian-rockies` (2026-12-08 swaps: night 2 Charlarose -> D & W Lake, Champaign, because July 4th weekend minimums; night 30 West Branch SP -> Mill Creek, Berlin Lake, because Ohio State Parks require 2 nights on a Friday (moved policy page, Wayback 2026-09-28) and Mill Creek's rec.gov record has no minimum) (rebuilt 2026-12-07 under the old 7.6 h rule): leave 07-01, Madison (family, routed to the house) 07-03..04, 5 days Madison->Edmonton with short first/last days, Edmonton 07-09..10, Jasper 2, Lake Louise 2, Banff 2, Waterton 2, Many Glacier 3, Lake McDonald 3, home in 7 days via US-2 / Upper Peninsula / Mackinac (AWH kept the UP over the quicker Madison reverse), home 07-31. Day 25 to Fort Peck (8.2 h) is the long day.
- `2027-fall-grand-canyon`: unchanged.
Lesson: in late December nothing with dump + water is open on US-29 between Lynchburg and Reidsville.

**Editing BUILT 2026-12-07 (AWH asked):** swap a night's campground (Replace… on the day card, or "Put in plan" in a campground-map popup with ?plan=) and edit a leg's waypoints (Edit route: click line to add, drag, click to remove). Browser re-routes flagged legs via OSRM; Undo via trip_data/trip_plans/.history/. Edits made on PA must be pulled (`./plan-pa.sh pull`) before editing locally. Details in docs/pages.md and CLAUDE.md "Trip plan edits".

**Every plan needs `route_anchor`** (the public point near home, same as the Fort Myers plan's): without it the home legs draw as dashed lines on the plan page and not at all on the campground map. Added to the Rockies and Grand Canyon plans 2026-12-07.

**Planned stops + outings BUILT 2026-12-08 (AWH design calls):** non-campground places (museums, POIs) are per-plan, never in the DB. On a drive they're `via` items with `stop: true` + minutes/note/url, so routing includes the detour; **AWH: time planned at a stop counts toward the door-to-door limits check**. On a day at camp (nights after the first), **AWH: outings route as an out-and-back from the campground, several places = a loop** (`outings` on the stop; OSRM trip service orders the loop). Car app gets `stops` per leg and each outing as its own leg (`outing: true`). When drafting a plan, put a chosen museum in as a stop with its minutes so the limits check counts it.

**Plans made on the page BUILT 2026-12-08 (AWH asked: "add my own planned trips … a simple day trip with an outing or a multi-day camping trip with campspots"):** + New plan on /plans; a day trip = a plan with no nights (places are stops on its one home-and-back drive). Nights added/removed/resized on the page; dates always derived from depart + nights (`_redate`). Plans started on PA come down with `./plan-pa.sh pull`. Only campgrounds can be added as nights (family needs a public point for car data).

**Plan share links BUILT 2026-12-08 (AWH):** share link with `plan: <slug>` → campground map only, plan drawn, home + family markers ON ("I will only give it out to people I trust"), other campgrounds + roadside OFF by default, no other pages. Made from the plan page's Share link… (admin) or the Users page. Guest is the campgrounds_only role underneath (default-deny).

**Since 2026-12-08:** Reserved checkbox + user note per night (✓ badge on the map; notes never reach share links or the car app); each day's route stretch shows its figures on hover/click (`static/plan-legs.js`); plan waypoint clicks name the spot with one quick geocode (`/api/reverse-geocode?quick=1`). Undo history stays on the machine where the edit was made, so a local edit pushed to PA can't be undone on PA.
