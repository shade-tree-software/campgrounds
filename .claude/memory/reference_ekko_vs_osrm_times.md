---
name: reference-ekko-vs-osrm-times
description: "MEASURED 2026-12-08 from 201 travel days / 35,900 GPS miles — EKKO's wheel time is 0.89 x OSRM car time; door-to-door travel day = 0.17 h + 1.14 x OSRM (stops included)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 1769352b-eaa0-4daf-876c-fc3838df25ca
  modified: 2026-12-08T14:05:44.230Z
---

Measured 2026-12-08 over every overnight trip's GPS track (2022-2026; day trips left out as maybe-the-car), 20,618 ~1.5 km pieces routed through the public OSRM server (route service with per-point bearings, `continue_straight`; pieces dropped when OSRM's distance differed from GPS by >15%). Only coordinates were sent, never within 3 km of home/family, never timestamps.

- **At the wheel EKKO is FASTER than OSRM's car profile:** 0.87-0.89 x OSRM time, steady across years (0.84-0.91) and road speeds (0.78 on <30 mph roads, ~0.9 on 50-60 mph). So OSRM is not optimistic for EKKO.
- **Door to door (the app's `_drive_days` span, stops included):** median 1.19 x OSRM. Best rule (Theil-Sen): **0.17 h + 1.14 x OSRM** — 2 h → 2.5, 4 → 4.7, 6 → 7.0, 8 → 9.3. Median miss 0, typical miss ±40 min (only 38% within 30 min: some days hold a long sightseeing stop). Plain OSRM came in late on 84% of days.
- Stop time grows with the day: 0.2 h on <3 h days, 0.8 on 3-5, 1.6 on 5-7, 2.4 on 7-9.

AWH 2026-12-08 wants predictions that include the usual stops (stretch/bathroom/lunch/dinner): "if OSRM says 6 h but EKKO typically takes 8, predict 8". Applied 2026-12-08 (AWH): plan pages show driving as 0.89 x OSRM (`trip_plans.wheel_hours`) and check the limit door to door (8.5 h / 10 h, [[user-trip-driving-limits]]); the car app's plan-route ETAs are 0.89 x OSRM (`Ranker.EKKO_PER_OSRM`). Off-plan car ETAs still use the 55 mph x 1.3 straight-line heuristic.

**OSRM demo server limits:** `/match` refuses more than ~10 coordinates ("TooBig", HTTP 400); `/route` takes 100. NoSegment also comes back as HTTP 400: drop the named coordinate and retry, don't count it as an error.

Scripts (scratchpad, may be gone): factor.py / days.py under the session scratchpad `osrm/`. Related: [[project-android-auto-app]], [[project-trip-planner-feature]].
