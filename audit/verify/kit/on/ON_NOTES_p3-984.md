# Ontario notes, p3-984 (2026-12-13)
- Helpers in w/: satu.py (Esri export URL, EPSG:3857 bbox, no UA), cross.py (crosshair + 100 m bar + optional green marks), gm2.py (gm.py minus UA + SNIP), gmrev.py (tries the Reviews tab - Canadian panels are 'limited view' with NO tabs, so counts stay hidden), rvl.py (RV Life Algolia, public key as in audit/private_gap_list.py; aroundLatLng works when the name query returns nothing).
- 8329 Rocher Rouge: camp.zone page is an UNCLAIMED directory listing ('claim this directory listing') - not an operator site. OPCA listing slug rocher-rouge-campground works; Wayback capture of OPCA listings dates a rate change (Dec 2025 $28-30 -> 2026 $35-40).
- Esri export at 0.40 m/px (200 m half-width) -> HTTP 500 at Killarney; 400 m half-width works - crop/upscale.
- 8178 Sandbanks: /maps has only the Gatehouse point; park_map.pdf has an overview (scale bar) + insets per campground (Cedars/Outlet River, Richardson's, Woodlands, West Lake 800-874). Stored pin sits at Woodlands. Outlet River dune rows behind the designated swim beach -> coastal shore.

## Later entries
- 8251 Sleeping Giant: stored pin is in forest ~1.2 km SE of the loops; loops centre ~48.3665,-88.8045 (OM 236 m). Maps page only has the Park Entrance point. Campground PDF: /pdf/maps/sleepinggiant/park_campground.pdf. The 300's west-shore sites and the 18 lakeside premium sites are capped at 18 ft.
- 12700 Sleepy Cedars: OPCA 113 full season / 42 RV / 23 tent nightly. Campspot cache 15 A C$61 Oct 2026; no summer rates. Ottawa gateway 24 km.
- 12701 Sleepy Hollow: live rates C$75 serviced / C$55 unserviced (Wayback July 2025: 65/50). No gateway within 40 km, so it's a drop candidate on price. No OPCA listing. Pages conflict on sewer.
- apply.py dry run: 11 ready, 0 "!!".
