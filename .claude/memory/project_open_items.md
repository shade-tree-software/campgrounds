---
name: project-open-items
description: Where things stood at the end of the 2026-12-09 session - what's paused, what AWH still owes an answer on, what's unverified, dated follow-ups
metadata:
  type: project
---
State at end of 2026-12-09 (everything committed, pushed and deployed, PA healthy; the three plans in sync with PA as of the 2026-12-08 Mill Creek swap — AWH edits plans on PA, so `./plan-pa.sh pull` before touching one here).

**Paused / dated**
- **Phase 7 PAUSED 2026-12-09 after OR p3-954** (AWH); resume at p3-955 via `audit/verify/kit/or/RESUME_OR.md` (203 OR entries left; the per-batch extra-rules paragraph is `kit/or/extra_rules.txt`; 11053 John Neal and 11092 John P. Amacher still queued, both Cloudflare-walled; 11 OR leads incl. the Chimney Rock 9-campground split). Pushed + deployed 2026-12-09 through p3-954. See [[project-phase7-verification]].
- **2027-01-01:** also re-read 13191 Delintment Lake (Second Flat Fire, FSR 41 order to 2026-12-31).
- **2027-01-01:** also re-read 10813 Mud Lake (Forest Order 06-16-01-26-03, Jul 21-Dec 31 2026, "The entire Mud Lake Campground"; with Anthony Lake 10666).
- **2027-01-01:** also re-read 10895 Islet (Waldo Lake; Cedar Creek Fire closure order #06-18-10-26-04 to 2026-12-31, closed under these orders since at least May 2025 - if the order is renewed with no reopening, weigh the 18-month rule).
- **2027-01-01:** clear 10666 Anthony Lake's `temporarily_closed` (Forest Order 06-16-01-26-03 ends 2026-12-31) unless renewed; clear 10785 Riverford's (Austin Fire order, same end) - re-read both first.
- **2027-01-01:** if still relevant, set Honeyman SP 10613 `temporarily_closed` (OPRD closes it Jan 1 – Feb 28, 2027 for construction; already in its note).

**AWH owes an answer**
- 11167 Prineville Reservoir Resort (OR; dropped p3-940 on presence: dead domain, Facebook 2017): restore if Google shows 25+ reviews (it shows 4.2).
- Google rating + review count wanted (headless hides it, no allcampsandparks page; under 4.0 with 25+ = drop): 11098 Knox Butte RV Park (Albany OR, kept borderline at $52.86), 11189 Kampers West RV Park (Warrenton OR, Google 4.1), 11132 Life Northwest RV & Lodging (Pleasant Hill OR, 4.3 shared with the hotel; also no RV rate posted).
- 11143 Hidden Pines RV Park (La Pine, OR; p3-936): website hijacked (removed), Google 4.3/36, no rate since 2020 (a directory says from $80) - kept with a call line; call 541-536-0500 for the nightly rate, or drop.
- 11142 East Lake Resort (OR; p3-935): $49 + tax, $1 under the gate; Google rating/count unreadable here - glance at Google (under 4.0 with 25+ reviews = drop).
- 11067 Cow Hollow Park (Malheur County, OR; p3-934): county-owned, run by a private non-profit association - stay `local`, or private (then the private gates, and no rate is posted)?
- 11023 Baker Bay (Lane County, OR; p3-933): booking page says 'All RVs must have a tow vehicle on-site for the entire reservation' - kept with a call-to-confirm line; drop if a motorhome without a towed car is refused.
- Reversible drops from p3-948..954 AWH may overrule: 13199 Big Bend BLM (rec.gov recommends 4WD; restore on 2WD confirmation), 10707 Canyon Meadows + 10992 Elk Creek (no longer listed; Malheur 541-575-3000 / Whitman RD 541-523-6391), 10811 Big Pine + 10829 Apple Creek + 10801 Coolwater (~18-mo closures). Open questions: 10779 Carter Bridge closed since the 2020 fire? (Clackamas River RD 971-333-4100 - if so, drop); 10710 Camp Comfort closure start (2025 = drop).
- Calls AWH may place (remind with number + questions, [[feedback-phone-call-source]]): Corral Creek 10873 (Bly RD 541-353-2427: open? reopening?); D & W Lake (217-356-3732: one-night Friday OK on the July 4th weekend?).
- Reversible calls from p3-955..960 (2026-12-10): 10790 Lockaby KEPT with fit caveat (stale rec.gov 'RVs over 16 feet are not recommended' vs five 23-26 ft RV sites) - drop if AWH reads the 16-ft line as binding; 10764 Lund Park DROPPED (rec.gov tent-only, no length) - restore if Cottage Grove RD 541-767-5000 confirms RV use; 13620 Malin RV Park kept with call line (City Hall 541-723-2021: nightly rate? site count? overnight travelers taken?).; 10626 McCubbins Gulch DROPPED p3-961 (FS: inside the McCubbins Gulch OHV designated trail system, "ATV amenable") - restore if AWH reads it as general camping with an OHV side. 11020 Nesika County Park DROPPED p3-963 (ruling 4: Coos County no longer names it, but prices unnamed primitive sites and had a host July 2025) - restore if Coos County Parks 541-396-7755 says it is open. 10998 Sacandaga DROPPED p3-966 (rec.gov car/tent equipment only, no length) - restore if Middle Fork RD 541-782-2283 confirms RVs fit. 10644 Silver Creek Marsh DROPPED p3-967 (horse corrals in its only loop, no separation) and 10968 Scout Lake KEPT (rec.gov "Group Campground", every RV site a double/triple at $60-90, booked one by one) - either reversible. 10847 Slocum Creek / Leslie Gulch DROPPED p3-968 (BLM "high-clearance vehicles are recommended. Large recreational vehicles are not recommended" in a flash-flood/wet-road sentence) - restore if read as weather-only.
- QUESTION for AWH (p3-963): Islet 10895 and North Waldo 10996 (Waldo Lake) are kept temporarily_closed under a dated Cedar Creek Fire order (to 2026-12-31), but each annual order has replaced the last since the 2022 fire (rec.gov no season since 2022). Does a rolling annual order count as indefinite (drop under the 18-month rule) or dated (keep)? Kept for now.
- Offers not taken up: car app "Tonight" ETA using door-to-door (nearby stops already 0.89 x OSRM); car app "Set home here"; checking other St. Croix County WI parks for RV camping.

**Built but never seen in a browser** (no browser on this box; AWH reports problems): plan share links (guest view), day figures on hover/click on the campground map (hit band in the canvas, `hitBehind`), stops/outings UI, New plan / nights editing, quick waypoint click, Name & dates panel. Car app builds pass CI but are untested on Android Auto ([[project-android-auto-app]]).

**Roadside:** 87 interstate rest areas carry direction + bearing; I-95 DC-Jacksonville adds 332-357 (Santee NB closed until ~2030; VA/GA welcome-center statuses unconfirmed). The car app's "All directions" arrow now leads the distance (`↙ 1.2 mi SW`) — AWH had misread it as the side of the road.
