# ON notes from batch p3-985 (2026-12-13)

## Methods that worked
- PitchCamp (app.pitchcamp.me campground_availability_search): typing into the date inputs leaves SEARCH disabled. Click calendar day buttons `button[aria-label="Day-Wed Jun 16 2027"]`, next month = `[data-testid="DatepickerNavButton"]` nth(1), then SEARCH. The visitor's own `search_available_lots_client` response lists every online lot with price, size and description (Veilleux: only 4 RV lots online).
- Shopify campground stores (Sutton Bay): products.json returns 429; the collection HTML pages and product pages work. Prices there are BEFORE HST.
- Camping In Ontario (campinginontario.ca/campgrounds/<slug>/): in h2t text each count precedes its label (N x / Full Season / N x / Overnight Tenting / N x / Overnight RV ...). Best single source for the nightly share; also gives open dates, daily-rate range, max amps, max length. Its map point can be km off.
- Long Point Region CA: lprca.on.ca pages fetch plainly; the 2026 fee schedule PDF and per-area campground map PDF (wp-content/uploads/2026/04/WNCA-Map-Base-2026.pdf) carry everything; longpoint.goingtocamp.com API = Azure WAF 403.
- St. Clair Region CA: SCRCA-2026-Approved-Fees.pdf Schedule 2 (tax included); park page via Wayback 2025-08-03; campground map at scrca.on.ca/wp-content/uploads/2015/02/map-cambell-campground.pdf fetched directly.
- Friends of Algonquin campground pages (algonquinpark.on.ca/visit/camping/<name>-campground.php) link a current campground map JPG with electric spec (15 A duplex + 30 A) and site numbers; the Ontario Parks maps page gives the official campground point.
- audit/state_park_fees/on_booking_fees_2026-10-12.json holds per-schedule GoingToCamp counts and fees for Ontario Parks campgrounds (key 'parks', match by resourceLocation id) - site totals = sum of schedules.
- Campspot visitor search before a season's booking opens shows no sites; the footer still names the legal operator.

## Gotchas
- Spring Valley (Parkbridge) RMS rates are JS-only; use the cached price-research read.
- SLPC (St. Lawrence Parks) campground maps are drawn roughly south-up.
- Windmill Point's 2024 park map is rotated ~90 deg (map top = west); Esri frame there is undated and shows a treed west shore where the operator now sells "Waterfront Sites" 201-207.
- Lake of Two Rivers: Highway 60 runs along the campground's NORTH side; the 1-82 loops end at the beach - the old evidence (highway between loops and lake) was wrong. Campground office closed permanently 2026-04-01.
- Anicinabe (Kenora) changed operator in 2025 (family company, Campspot); Google's "Anicinabe Park" panel phone 807-467-2700 is not the campground's.
- Waterford North "pond" value: Pickerel Lake is tens of hectares; shore rows are premium seasonal sites.
