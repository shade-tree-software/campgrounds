# Ontario notes, p3-983 (2026-12-13)
- Esri export with bboxSR=4326 + imageSR=4326 and a square size STRETCHES the frame vertically (server widens the degree
  bbox to square degrees). Use imageSR=3857 (square metres) - w/satu.py fixed.
- Pancake Bay 8224: pin was IN Lake Superior; /maps 'Gatehouse' point sits at the strip's west end (doesn't match the map).
- Pinery 8164: Old Ausable Channel open water ~20-35 m at Riverside -> creekside; Dunes CG in the shore dunes (~43.2560,-81.8508).
- Presqu'ile 8206: pin + stored 'dunes' evidence were on the west-side DAY-USE beach; campgrounds are on the south (Lake Ontario) shore,
  High Bluff at ~43.9903,-77.7240; campground_map.pdf is rotated (render at 150 dpi and rotate -90 to read site numbers).
- West Elgin (Port Glasgow): westelgin.net = Cloudflare challenge; new CMS URLs /recreation-and-culture/port-glasgow-trailer-park/{transient-sites,seasonal-rentals}
  readable via Wayback 2026-10-29. Wayback PDFs >1 MB came back truncated at 1048576 bytes.
- Google website buttons again pointed to spam (tripca.cyou for Port Glasgow).

## Later entries (2026-12-13)
- 8245 Quetico: stored season note is MANUAL -> apply.py '!!' if overwritten; left it and put suggested wording in a flag. Chippewa vs Ojibwa signposted 2 km apart (split flag). Phone on park page 807-597-2735 (stored 807-929-2571).
- 8252/8253 Rainbow Falls: camping page gives per-campground counts (Rossport 36/23 elec; Whitesand 97) and says pull-throughs only at Whitesand (Selim/Whitesand loops). Dump only at Whitesand entrance; Rossport fill only. Whitesand pin ~350 m off -> 48.8417,-87.3942 (299 m).
- 8327 Red Oak: curl 403 (Apache), headless browser fine. 2026 fee PDF under wp-content/uploads/2025/03; 2023 park map lists the nightly sites (21 of 105). Campspot curl 403.
- 12691 Riverside Park: plain curl fine; map is an SVG (render via data: URL in playwright). 2026 closes Oct 12. Google lists it as '2-star hotel' 4.0.
- gm2.py: a long name query can land on a different business (Campark) - query by street address instead.
