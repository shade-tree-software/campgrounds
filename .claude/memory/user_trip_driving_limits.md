---
name: user-trip-driving-limits
description: "AWH's road-trip planning limits — ≤300 mi or 7 h driving a day (was 6 h until 2026-12-07), dump + potable water at least every other night, hookups not needed, US highways West / interstates East"
metadata:
  node_type: memory
  type: user
  originSessionId: e7b48c5d-c302-4ad2-ae35-950406c4c26e
  modified: 2026-11-29T17:01:06.865Z
---

AWH's rules for planning an EKKO road trip (2026-11-29, fall Grand Canyon plan):

- **No more than 300 miles or 7 hours of actual driving a day**, whichever comes first (AWH 2026-12-07 raised the default from 6 h to 7 h; every plan's `constraints.max_drive_hours_per_day` is 7). OSRM gives car-speed times, so flag days near 7 h, since EKKO runs slower on mountain roads.
- **No hookups needed**, but **a dump station and fresh-water fill at least every other night.** A sewer hookup counts as a dump, and a water hookup counts as fill. A town stop (e.g. a Moab gas-station dump) counts if it's on the day's route.
- **Road preference:** two-lane US highways in the West (US-34/US-36 to Rocky Mountain NP were more enjoyable than interstates). In the East, US highways are too slow and congested, so use interstates there.
- **Season:** prefers fall over spring for the Southwest. In fall, do the high country first, then come home through the south.
- Sightseeing east of the Mississippi is saved for separate trips; long trips just pass through the East.

Rig limits apply too: [[user-ekko-width]] (8 ft 1 in with mirrors, so over Zion's 7'10" tunnel limit), [[user-ekko-grade-limit]], [[user-ekko-height]]. See [[project-trip-planner-feature]].
