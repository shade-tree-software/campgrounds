# Ontario notes, p3-979 (2026-12-13)

- gm2.py = tools/gm.py minus user_agent + SNIP (first 8 lines of the panel) + aria-label 'review' scan. Counts still hidden for
  Canadian places (the aria-label scan only catches nearby hotels' counts - ignore them). Ratings read: Brennan Harbour 3.6,
  Brownlee 4.7, Cameron's Beach 4.4 ('Temporarily closed' = winter), Crystal Lake 3.9, Fairview 4.3.
- Esri: satu.py (prints export URL; curl it plainly) + cross.py (crosshair + 100 m bar) - no UA anywhere.
- Brennan Harbour: operator map PDF (Map-Brennan-Harbour-RV-Park.pdf, Dec 2024) labels every site SEASONAL except 24
  'TRANSIENT OVERNIGHT SITE' and 15 'RENTAL UNIT'; OPCA slug brennan-harbour-rv-park: 40 Full Season / 2 Overnight RV.

## Later findings (p3-979)
- Cameron's Beach now books via Lime Reservations (cameronsbeachcampground.limereservations.com) -> platform "operator".
- RV Life Algolia (tools/rvl.py) gives star_rating + cg_rating_count when Google hides counts (Crystal Lake 4.5/45).
- GRCA Elora: grandriver.ca CA page + fees page (HST incl.); phone on the page 519-846-9742.
- MVCA Falls Reserve: 2027 approved fee schedule PDF at mvca.on.ca/wp-content/uploads/2026/11/2027_Fee_Schedule_FRCA.pdf (HST incl., season Apr 16-Oct 11 2027); camping page gives counts (170 total, 43 seasonal, 89 serviced); booking maitlandvalley.goingtocamp.com.
- SLPC Farran: campground page has the phone (613-537-8600) + 2026 map PDF; operating-dates page per campground; 3-service sites only Farran & UCMBS.
- Fairview (North Bay): RoverPass listing is a claimed, bookable listing ('Last Updated: 11/30/2026') with open dates and occupancy; operator map 2024 colours nightly vs seasonal.
- Esri export 130 m half-width -> HTTP 500 in north Ontario; 200-250 m works.
