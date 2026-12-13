# Ontario notes, p3-977 (2026-12-13)

- reservations.ontarioparks.ca/api/resourceLocation: one curl, 403 Azure WAF captcha again (same as p3-974/975).
- Ontario Parks park_map.pdf (Silent Lake) has site numbers, electrical in red, scale bar - pdftoppm -r 80 is readable.
- SLPC Woodlands: 2026 map PDF legend = unserviced (blue), 2-service 15/30/50 A + water, waterfront (red), premium waterfront (orange);
  no 3-service (fees page limits 3-service to Farran & UCMBS). Operating-dates page lists 'Extended Stay' only where seasonal exists.
- Stanley Park (Manitoulin): operator site-map page lists the transient site numbers with per-site trailer lengths; the 2019
  map gif is drawn SOUTH-UP. OPCA listing gave 220 full season / 9 tent / 14 RV.
- gm2.py (gm.py minus user_agent + SNIP of first 8 lines) gives rating + 'Temporarily closed' (winter) for ON panels; counts hidden.

## Later findings (p3-977)
- Daiva Stoney Lake map: squares = seasonal, circles = serviced nightly, triangles = unserviced.
- Tiny Village Woodland books RV/tent on ResNexus (redirect from woodlandparkarden.com/b94c...) - never opened; map image is WO+Map.png.
- Tomahawk RV park has its own site tomahawkrv.com (rates, 3-night advance minimum).
- Twin Lakes: WP REST page list via index.php?rest_route=/wp/v2/pages&per_page=50&_fields=id,title,modified; map legend colours seasonal vs nightly.
- koa.com: Cloudflare challenge to headless Chromium (2026-12-13); 1000islandscamping.com 301s to koa.com. Use audit/koa_backlog_2026-10-19 dumps + OPCA listing (slug 1000-islands-mallorytown-koa-holiday-campground) for counts and the park's local phone.
- TRCA: trca.ca park pages read fine (2027 fees posted, effective Jan 1 2027); camping.trca.ca = Azure WAF (403). Campground map PDF on trcaca.s3 (link next to 'Download PDF').
- Algonquin Pines: no OPCA listing (both slugs 404); Campspot 2027 not open until January 2027; FAQ says no sewer sites; 2023 map at wp-content/uploads/2023/05/2023_Map_AlgonquinPines-1-1536x1191.jpg. Wayback CDX was 'Temporarily Offline' 2026-12-13.
- Algonquin campground sub-pages (ontarioparks.ca/park/algonquin/<cg>/camping|facilities|alerts) have no facility icons - use text + Friends of Algonquin map (algonquinpark.on.ca/images/map_campground_<cg>.jpg). Alerts list trailer sanitation stations (Minnesing km 23 by Canisbay).
