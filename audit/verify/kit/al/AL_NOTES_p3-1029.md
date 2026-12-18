# AL_NOTES p3-1029 (2026-12-18)
- Batch: 4937 Moundville, 4932 Noccalula Falls, 4947 Northgate, 4890 Pickensville, 4891 Prairie Creek, 4983 Quail Creek, 14437 Scenic Drive, 4892 Service Park, 4906 Sharon Johnston, 4893 Six Mile Creek, 4907 Spring Villa.
- Helpers (no UA): h2t.py, pwt.py (headless default UA page text), esri.py url|draw, osmfind.py (OSM API 0.6 map bbox -> tagged features; api.openstreetmap.org answers plain curl, finds camp_pitch nodes when no other site map).
## 4937 Moundville DONE: moundville.museums.ua.edu AWS WAF challenge to curl -> headless OK. 34 sites (5 FHU/24 WE/5 prim), $25 (+$8 adult admission one day), FCFS no reservations, 14/30, year-round w/ closure dates, winter RV-only; pin 810 m -> 33.0025,-87.6368 (48.5); phone 205-371-2234; not wf.
## 4932 Noccalula DONE: Park With Us availability renders only in headless; "Show next 30 sites" button hidden -> JS textContent click (pwnext.py). 73 sites FHU 30/50A 48-78 ft, $65/$75, year-round; pin 415 m -> 34.0418,-86.0245 (214.1); not wf.
## 4947 Northgate DONE: $50 total cash (page LM 2026-04-16), phone booking, Google 4.2/310 acp, no showers/restrooms, no weekly/monthly; pin ok; phone 256-232-8800.
## 4890 Pickensville DONE: rec.gov $32/34/36 (price_range per site in catalog search!), 176 sites, yr-round; lakeview -> RIVERFRONT rec (105-110, channel ~95-130 m, water 41.36 m); pin 2.6 km -> 33.2386,-88.3002 (43.0); phone 205-373-6328.
## 4891 Prairie Creek DONE: $26/32 (052 sewer), 62 sites, yr-round; lakeview -> LAKEFRONT rec (peninsula 37/41/43 photos, 38-48 pts; lake 37.61 m); pin 370 m -> 32.3408,-86.7700 (40.0); phone 334-418-4919.
## 4983 Quail Creek DONE: $45 posted (GS 40.50, monthly 625+), GraceSoft engine Cloudflare (unread), RVL 4.5/88 via campgrounds.rvlife.com/api/reviews/park/<objectID> + Algolia GET /1/indexes/park?query=..., "many permanent residents" Dec 2026 -> borderline keep caveat.
## 14437 Scenic Drive DONE: Campspot avg $54.50 = $50 + 1.50 processing + 3 booking (Oct capture itemised), 36 sites, 10-24 nightly, Google 4.6/173, year-round.
## 4892 Service DONE: riverfront rec (01-14, NED profiles via nedprof.py), season 03-15..11-30, pin 1.4 km, elev 36 vs 12.9.
## 4906 Sharon Johnston DONE: county site Akamai 403 (curl+headless); Wayback 2025-07 capture used; fees left; phone host 256-425-3016; pin 300 m.
## 4893 Six Mile DONE: creekside rec 04-06; river row on 9 m bluff; season 04-01..09-07. ALSO 4892 revised to riverview stays (2.4-3.5 m bank at 25-30 deg = Diabase view rule).
## 4907 Spring Villa DONE: $35 confirmed, phone 787-0647 confirmed, pin 300 m.
