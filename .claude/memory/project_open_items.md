---
name: project-open-items
description: Where things stood at the end of the 2026-12-09 session - what's paused, what AWH still owes an answer on, what's unverified, dated follow-ups
metadata:
  type: project
---
State at end of 2026-12-09 (everything committed, pushed and deployed, PA healthy; the three plans in sync with PA as of the 2026-12-08 Mill Creek swap — AWH edits plans on PA, so `./plan-pa.sh pull` before touching one here).

**Paused / dated**
- **Phase 7 PAUSED** after OR p3-931 (AWH 2026-12-08). Resume at p3-932 only when AWH asks, via `audit/verify/kit/or/RESUME_OR.md` (11053 John Neal still queued; 5 OR leads). See [[project-phase7-verification]].
- **2027-01-01:** if still relevant, set Honeyman SP 10613 `temporarily_closed` (OPRD closes it Jan 1 – Feb 28, 2027 for construction; already in its note).

**AWH owes an answer**
- `/tmp/claude-1000/s/396909128510/scratchpad/held-p3-931/` (~16 MB, the p3-931 agent's scratch, cleanup refused by the permission check): delete or keep? Scratch dirs vanish on reboot anyway.
- 11176 Elaine's RV Park (dropped p3-926, Google review count unreadable): restore if AWH sees 25+ Google reviews.
- Calls AWH may place (remind with number + questions, [[feedback-phone-call-source]]): Caddo River 14664 (870-356-5336 / 870-828-4993: nightly price, 2 adults, water/electric); Corral Creek 10873 (Bly RD 541-353-2427: open? reopening?); D & W Lake (217-356-3732: one-night Friday OK on the July 4th weekend?).
- Offers not taken up: car app "Tonight" ETA using door-to-door (nearby stops already 0.89 x OSRM); car app "Set home here"; checking other St. Croix County WI parks for RV camping.

**Built but never seen in a browser** (no browser on this box; AWH reports problems): plan share links (guest view), day figures on hover/click on the campground map (hit band in the canvas, `hitBehind`), stops/outings UI, New plan / nights editing, quick waypoint click, Name & dates panel. Car app builds pass CI but are untested on Android Auto ([[project-android-auto-app]]).

**Roadside:** 87 interstate rest areas carry direction + bearing; I-95 DC-Jacksonville adds 332-357 (Santee NB closed until ~2030; VA/GA welcome-center statuses unconfirmed). The car app's "All directions" arrow now leads the distance (`↙ 1.2 mi SW`) — AWH had misread it as the side of the road.
