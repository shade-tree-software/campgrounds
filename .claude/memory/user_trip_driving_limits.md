---
name: user-trip-driving-limits
description: "AWH's road-trip planning limits — ≤8.5 h DOOR TO DOOR a day, no mileage cap; one long day ≤10 h per 5 driving days (not first/last day, not to/from family) (AWH 2026-12-08, on trial), dump + potable water at least every other night, hookups not needed, US highways West / interstates East"
metadata:
  node_type: memory
  type: user
  originSessionId: e7b48c5d-c302-4ad2-ae35-950406c4c26e
  modified: 2026-11-29T17:01:06.865Z
---

AWH's rules for planning an EKKO road trip (2026-11-29, fall Grand Canyon plan):

**Strict when I DRAFT a plan, informational on the plan page (AWH 2026-12-08).** A draft must not break the driving limits below; if a route can't fit, say so instead of shipping it. Once the plan is the family's, the page only notes a day past the limits (level `info`), because exceeding one is then their call. Detail: docs/pages.md "The driving limits".

- **No more than 8.5 hours DOOR TO DOOR a day, stops included, and no mileage cap** (AWH 2026-12-08: "let's try door to door, 8.5 and 10, and see how it works"; was 7.6 h of OSRM driving, before that 300 mi / 6 h, then 7 h, then briefly 360 mi / 7.6 h). Door to door is estimated from OSRM's hours as 0.17 + 1.14 x OSRM ([[reference-ekko-vs-osrm-times]]), so 8.5 h ≈ 7.3 OSRM hours and 10 h ≈ 8.6 — a little stricter than the old 7.6/8.8 (≈ 8.8/10.2 door to door). On first run it newly flagged Fort Myers day 1 (8.7 h, first day out) and day 2 (10.1 h) and Rockies day 28 (8.6 h, a second long day too soon). **One long day of up to 10 h door to door is allowed in any 5 driving days**, only when needed to reach an acceptable campground or meet another requirement, and **never on the first day out of home, the last day arriving home, or a day that starts or ends at a family location**. Defaults live in `trip_plans.DEFAULT_LIMITS` (`max_total_hours_per_day`, `long_day.max_total_hours`); plans carry no caps of their own (a plan's `constraints` can still override, and the old `max_drive_hours_per_day` keys still work). At the wheel EKKO is ~0.89 x OSRM's car time, but stops more than cancel that.
- **No hookups needed**, but **a dump station and fresh-water fill at least every other night.** A sewer hookup counts as a dump, and a water hookup counts as fill. A town stop (e.g. a Moab gas-station dump) counts if it's on the day's route.
- **Road preference:** two-lane US highways in the West (US-34/US-36 to Rocky Mountain NP were more enjoyable than interstates). In the East, US highways are too slow and congested, so use interstates there.
- **Season:** prefers fall over spring for the Southwest. In fall, do the high country first, then come home through the south.
- Sightseeing east of the Mississippi is saved for separate trips; long trips just pass through the East.

Rig limits apply too: [[user-ekko-width]] (8 ft 1 in with mirrors, so over Zion's 7'10" tunnel limit), [[user-ekko-grade-limit]], [[user-ekko-height]]. See [[project-trip-planner-feature]].
