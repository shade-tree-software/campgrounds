---
name: user-trip-driving-limits
description: "AWH's road-trip planning limits — ≤360 mi / 7.6 h a day, one long day ≤460 mi / 8.8 h per 5 driving days (not first/last day) (AWH 2026-12-07), dump + potable water at least every other night, hookups not needed, US highways West / interstates East"
metadata:
  node_type: memory
  type: user
  originSessionId: e7b48c5d-c302-4ad2-ae35-950406c4c26e
  modified: 2026-11-29T17:01:06.865Z
---

AWH's rules for planning an EKKO road trip (2026-11-29, fall Grand Canyon plan):

- **No more than 360 miles or 7.6 hours of actual driving a day** (AWH 2026-12-07; was 300 mi / 6 h, then 7 h). **One long day of up to 460 mi or 8.8 h is allowed in any 5 driving days**, only when needed to reach an acceptable campground or meet another requirement, and **never on the first day out of home or the last day arriving home**. These are the defaults in `trip_plans.DEFAULT_LIMITS`; plans no longer carry their own caps (a plan's `constraints` can still override). OSRM gives car-speed times, so flag days near the cap: EKKO runs slower on mountain roads.
- **No hookups needed**, but **a dump station and fresh-water fill at least every other night.** A sewer hookup counts as a dump, and a water hookup counts as fill. A town stop (e.g. a Moab gas-station dump) counts if it's on the day's route.
- **Road preference:** two-lane US highways in the West (US-34/US-36 to Rocky Mountain NP were more enjoyable than interstates). In the East, US highways are too slow and congested, so use interstates there.
- **Season:** prefers fall over spring for the Southwest. In fall, do the high country first, then come home through the south.
- Sightseeing east of the Mississippi is saved for separate trips; long trips just pass through the East.

Rig limits apply too: [[user-ekko-width]] (8 ft 1 in with mirrors, so over Zion's 7'10" tunnel limit), [[user-ekko-grade-limit]], [[user-ekko-height]]. See [[project-trip-planner-feature]].
