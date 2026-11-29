# p3-684 notes

Batch: 13633 11941 11988 11985 12004 11675 12005 11964 13637 11854 11931 -- all 11 result files written; apply.py dry run: "11 results ready, 11 note rewrites", no "!!" (full output in dryrun.txt beside this file).

## Lessons / tool notes
- Modesto WebTrac (web2.myvscloud.com): Cloudflare 403 to curl; pw2.py headless under flock works. vsloop.py pagination is BROKEN - do not reuse.
- fire.ca.gov (CAL FIRE state forests): Akamai 403 to curl AND headless; Wayback 2026-06-07 capture is current enough. 14 CCR 1401.1 on Cornell LII gives the state-forest fee.
- recreation.pge.com: the camping index embeds `jsonPlaces` (every PG&E park, with description, phone, minNights/maxNights); grep by `"idno":<park>`. The "Opening & Closing Dates" link is a Cloudinary PDF (pdftotext -layout) listing only what is open now (11/25/2026 sheet omits Navy Camp = closed for season).
- Nominatim "Access denied", Overpass non-JSON this session.
- rec.gov search API finds info-only (non-reservable) facilities whose campground API returns 404 (Niagara Creek 245566).

## Per-entry one-liners
- 13633 Modesto Reservoir: $40/$60, 190 sites, 30A/W/S on A-C, WebTrac; NO PETS; waterfront lead on S-shore peninsula loop (~37.6610,-120.6620) not acted on.
- 11941 Mokelumne: riverfront -> not waterfront; pin move ~385 m to 38.4780,-120.2711; Scan & Pay => FCFS.
- 11988 Mono Creek: DROP CANDIDATE - rec.gov types all 13 sites tent-only (FS posts 25-ft vehicle max).
- 11985 Mono Hot Springs: $39, 23 sites, six pads 15-20 ft; riverview kept.
- 12004 Monte Cristo: FCFS $20, 19 sites, year-round.
- 11675 Frazier Mill (Mountain Home DSF): 49 sites, $30, May-Oct, only ADA site reservable.
- 12005 Mountain Oak: FS 'RVs up to 18'' vs rec.gov 24-38 ft - human call.
- 11964 Mt Pinos: rec.gov 'RVs over 22 ft. and trailers are not recommended' - borderline, max_rig_ft 22.
- 13637 Napa Valley Expo RV Park: $70 ($63 GS), fairground test passes; no price gate (public fairground).
- 11854 Navy Camp: $16 FCFS PG&E, Google 3.8/11 (under 25 reviews), HAB advisory, Potter Valley decommissioning caveat kept.
- 11931 Niagara Creek: $20 cash FCFS, 10 sites, May-Oct, district renamed Sugar Pine.
