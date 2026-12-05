---
name: feedback-offroad-parks-out-of-scope
description: Off-road parks and OHV staging campgrounds (any owner) are not in scope; general campgrounds with an OHV side stay
metadata:
  type: feedback
---

Off-road parks are not in scope (AWH 2026-10-02, settling the AL private-gap holds Boggs & Boulders and Northwest Alabama Mountain Ride). Skip them with kind_of_no "out of scope (off-road park)"; don't hold them for AWH.

**Why:** AWH ruled the question rather than per-park; the campground exists for the riders, not as a transient RV stop.

**How to apply:** applies to every owner (AWH 2026-10-02, after seeing the list): off-road parks, OHV areas and OHV staging/trailhead campgrounds are out; a general campground that also has an OHV side stays. 58 existing entries removed that day (audit/offroad_scope/decisions.jsonl has each reason, plus the 14 borderline ones kept as general, e.g. St. Joe SP, Mack Lake ORV, the Alberta PRAs, Lizzie and Charlie's). Rule is in docs/campground-curation.md "Never add". Related: [[project-private-gap]].

**Big Scrub 4731 (USFS Ocala NF) KEPT by AWH 2026-10-21.** It's a 46-site Forest Service campground that is "perennially popular with off-road vehicle enthusiasts", with a trailhead inside that gives riders campsite-to-trail access. So a full-service agency campground with its own OHV trailhead still counts as general. Only a camp that exists for the riders is out (the Wolf Den Run and St. John's Rock drops, 87 and 64).

**Mack Lake ORV 3756 (USFS Huron-Manistee) KEPT again by AWH 2026-10-25** when phase 7 re-raised it (FS: "primarily used by ORV trail riders"). It has 41 lakeside family sites, a swim area, and "ORVs may not be used within campgrounds", and the trailhead is listed as a separate area. It was already on the 2026-10-02 kept-as-general list (audit/offroad_scope/decisions.jsonl), so check that list before asking about an ORV-named campground.

**PA state forest ATV lots, AWH 2026-11-10:** "Drop sites that are specifically named as ATV parking." A reservable campsite inside a lot the agency names as ATV trail parking is out even though anyone may book it (Piney Mountain 15268, Big Flat 73, Buchanan CV013/SH035/SH032 dropped). I had kept five of these with a caveat and asked; don't ask again.

**AWH 2026-11-10:** a state forest campsite the agency places in a snowmobile parking area drops too (Sproul SS016), and so did SS017 beside a gas compressor station. Same day: a page giving a 25-ft vehicle limit beside shorter driveway/spur figures stays with a fit caveat (HY040, CR020).

**AWH 2026-11-10 (later):** campsites that are part of an ATV trail system drop even when not in a parking lot (Sproul WS011-013: "ATV tracks run right through... doesn't sound very appealing. Drop them."). A roadside site on a road ATVs share stays with the wording in the note (my reading; SS003 kept).

**AWH 2026-11-10 (third):** "Drop 15321" - Tiadaghton MF 001, which the agency calls adjacent to the ATV trail system with trail noise in season. So adjacent-with-an-agency-noise-warning drops too, not only part-of.

**Jericho Mountain SP 4110 (NH) KEPT with a caveat, AWH 2026-11-23**: a state park built around 75 mi of OHRV trails that riders reach from their sites on the campground roads, but with a beach, boat launch, showers and a new full-hookup RV loop. The note warns of ATV traffic and engine noise. **Jericho Gateway 14368 next door DROPPED** the same day: a private rider base ('no reason to trailer your machine'), mostly primitive sites sold weekly or monthly. So an agency park with real general amenities stays with the noise caveat, and a private camp pitched at riders goes.

Folders under `audit/` that this note cites were removed from the working tree on 2026-11-21 (commit c086982c, finished passes). Read them with `git show c086982c^:<path>` or list them with `git ls-tree -r --name-only c086982c^ audit/<folder>`.

**Narrowed (AWH 2026-11-30, default ruling 6):** a private RV park MARKETED to ATV riders (ride from your site, rentals, ATV wash, "base camp") stays with a noise caveat; out only when riding happens on its own grounds, it charges riding fees, or an agency calls it an OHV staging area. Monroe Canyon 10175, South Forty 10173 and Rocky Ridge 10172 restored. See [[feedback-default-borderline-rulings]].

**K River Campground 6724 (OK, Antlers) RESTORED by AWH 2026-12-05** ("Restore K River w/caveat"): a general private campground (river beach, cabins, $45-50, Google 4.7/478) with ATV trails on its own 100 acres and a daily off-road pass stays, with the off-road traffic/noise named in the note. Own-ground ATV trails at a park that is otherwise a general campground = keep with caveat, not ruling 6. (Robbers Cave Pine Trails, a loop INSIDE an ATV riding area with no amenities of its own, stays skipped.)
