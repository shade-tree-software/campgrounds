# ON_NOTES p3-996 (2026-12-15)
- reservations.ontarioparks.ca/api/resourceLocation: one curl, 403 Azure WAF (same as p3-974..995). Not retried.
- Helpers in w/: satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair + 100 m bar + marks), gm2.py (gm.py minus UA + SNIP), opicons.py (OP facility icons), opcache.py (on_booking_fees cache by park name), wr.py (result writer from r/<id>.py).
- Esri export: 200 m half-width at 1000 px -> HTTP 500 near Port Severn; 300 m @ 800 px worked.
- 8199 Six Mile Lake: camping page 'Lakeview Heights ... premium waterfront sites with views of Six Mile Lake'; park_map.pdf (300 m bar) site numbers; Lakeview sites east of the road 24,26,29,30,50,52,53 under canopy.
- 8174 Turkey Point: /maps Gatehouse point in forest ~450 m E of the real entrance; loops ~1.3 km from Long Point Bay with village between -> not waterfront.
- 8254 White Lake: stored pin AND /maps Gatehouse ~2-2.8 km N of the campground (access road). Campground on the point at ~48.695,-85.645. Map not to scale.
- 8228 Windy Lake: 2026 winter row = roofed only; 2027 winter row adds Camping. Cache 'Windy Creek' 17 W-sites (C$42) unclear vs 7 walk-ins.
- 8292 Byng: GRCA fee page (HST incl) has nightly 'Premium Unserviced (waterfront)' C$58 and 'Waterfront Serviced (water only)' C$60.50; tear-off map /media/unvbhkc5/byngtearoff-2026_final_web.pdf (5 campgrounds). Pin was on the pool.
- AGENCY CHANGE: GRCA + LPRCA + Kettle Creek + Catfish Creek amalgamate into ELERCA on 2027-02-01 (lprca.on.ca transition page). Flag on GRCA/LPRCA entries.
- 8293 Deer Creek: lprca location page body is EMPTY now; data on /outdoor-recreation/conservation-areas/#dcca (phone 519-875-2874), 2026 fee schedule PDF (HST incl; authority-wide), map /wp-content/uploads/2026/04/DCCA-Map-2026.pdf (star = premium if seasonal).

## 8300 Lion's Head (done)
44 sites (9 tent, 6 transient, 29 seasonal); C$50 unserviced / C$65 serviced HST incl; May 15-Oct 15; portal opens Jan 1 2027 (button hidden). Map: transient 1-6 on shore row (24-38 ft), 19 (22 ft), 23. Imagery: shore row ~8-15 m over sand/boulders -> lakefront (Great Lakes vocab). Google 4.5, phone 519-793-3522 (stored 1-833 municipal kept).
## 8287 Pinehurst (done)
233 sites (169 hydro+water, 64 unserviced); C$52.50/62.50 HST incl; camping May 1-Oct 15; County of Brant road works. Not waterfront (loops 300 m+ from lake). Seasonal count unpublished. Google 4.4.
## 8316 Point Park (done)
URL moved to /town/external-partners/point-park/camping. 18 hydro+water (12 x 30 A, 6 x 15 A), 40-ft RVs, ~80 tent, honour system, no reservations, office closed until further notice. Phone 807-274-5323. Lakeview kept (~60-90 m across park road). No rate/season online.
## 8196 Sibbald Point (done)
577 car / 270 elec / 61 pull-through / 583 total; 2026 May 8-Oct 26; no laundry, no seasonals. 10 campgrounds in West/East blocks ~600 m apart, one entrance -> no split. Not waterfront (East rows ~150-180 m behind day-use strip/beach).
## Dry run
apply.py dry run: 11 results ready, 11 note rewrites, 0 "!!". No browser left running.
