# Ontario notes, p3-974 (first ON batch of phase 7, 2026-12-13)

## Ontario Parks
- reservations.ontarioparks.ca (GoingToCamp/Camis): EVERY path, /api/* included, now answers an **Azure WAF CAPTCHA**
  (HTTP 403, title "Azure WAF", challengeType captcha) to plain curl AND to headless Chromium with its default UA
  (gtcb.py: open root, wait 12 s, fetch() from the page -> still 403 WAF). Captcha = never solve. So the live
  /api/resourceLocation, /api/maps, /api/resource/details, feeDetails are UNREADABLE as of 2026-12-13.
- Repo cache that replaces it: audit/state_park_fees/on_booking_fees_2026-10-12.json (gtc_probe.py, read 2026-10-12):
  per park (resourceLocationId) every campsite fee schedule with n sites, map (loop) names, allowed equipment
  ("Trailer or RV up to 18ft/25ft/32ft/over 32ft") and services ("Electrical Service=15/30 Amps"). Fees for
  2026-07-14 / 2026-07-18 / 2027-07-13. No per-site waterfront attribute and no per-site list in it.
  audit/state_park_fees/on_fees_2026-10-12.json = what was written to the entries. on_build.py maps entry -> park/loops.
- www.ontarioparks.ca answers plain curl (200): /park/<slug> (operating-dates table: the icon alt text per row
  says which usage - Day Use / Camping / Roofed / Backcountry - so grep the raw HTML around "Opening and Closing";
  General Information: Phone, address), /park/<slug>/camping (campgrounds, loops, radio-free, walk-in, roofed).
- Esri World_Imagery export: plain curl of the export URL (satu.py prints it). At ~130 m half-width over
  northern Ontario it answered HTTP 500 'Error: bytes' (no deeper imagery); 200 m half-width worked.
- Google panel: gm2.py = tools/gm.py with the user_agent removed (+ status/snippet print). Headless Google shows
  the rating but HIDES the review count for Canadian places. allcampsandparks.com/park/<slug>-<city>-on 404'd for
  every Ontario park tried (Abram Lake: two slugs) and a site: search found no Ontario pages - it seems US-only.
- Private-park rates: small operators post scanned PDF rate sheets (abramlake.ca: pdftotext empty -> pdftoppm -r 80 and read the image).
- Camping In Ontario (OPCA member listings, operator-supplied): plain curl of https://campinginontario.ca/campgrounds/<slug>/
  (e.g. bayview-lodge, booth-landing-camping-cottages) returns the listing server-side: open dates, 'Daily Rate' range,
  phones, and site-type counts. In h2t text the COUNT PRECEDES its label ('180 x | --> | Full Season' is printed as
  'Full Season | 0 x | ...' shifted: read the run as number-then-label; services '191 | ELECTRICAL + WATER + SEWER').
  Check it by summing service counts = site-type counts. The old ?id=N URLs ignore the id (generic list).
  This is the quickest nightly-share measurement for Ontario private parks (Full Season vs Overnight RV/Tent).
- Campspot: repo cache audit/price_research/campspot_tier_2026-10-13.jsonl holds Ontario Campspot parks' types,
  site counts per type and quotes (read 2026-10-13); the number of sites in RV types = the bookable nightly sites.
- Wix operator sites (bayviewlodge.ca): page text is in the HTML; images at static.wixstatic.com/media/<id>~mv2.jpg
  (fetch the bare media URL for full size; the resort map was the one referenced at w_600,h_799).
- Let's Camp: plain curl with header 'X-Tenant-Type: camp': /api/camps/<slug>?locale=en -> JSON {camp:{_id,siteTypes,info{bio,phoneNumber,lat,lng},settings{maxNights,rulesTermsConditions}}}; /api/camps/<_id>/sites?locale=en -> {sites:[...]} with siteNumber, siteTypeIds, electrical [amps], water, sewer, maxRvLength{amount}, adminOnly. The bio carries season-end and 'reserved for seasonal campers' notices (Big Bend).
- Ontario Parks campground maps: /park/<slug>/maps lists named points (Gatehouse, Park Store, campground points) as
  'Latitude:/Longitude:' text, and sometimes a 'Park Maps (pdf)' link = /pdf/maps/<slug>/park_map.pdf (Bonnechere: scaled,
  site numbers, scale bar - pdftoppm -r 110). Bon Echo had no PDF. Algonquin campgrounds: The Friends of Algonquin Park
  pages https://www.algonquinpark.on.ca/visit/camping/<name>-campground.php (site count, dates, lat/lng) and maps
  https://www.algonquinpark.on.ca/images/map_campground_<name>.jpg (site numbers, not to scale; amperage note).
- Park /alerts pages carry closures, water shut-offs and season-extension notices (Bon Echo: Mazinaw water off after Oct 18,
  heated comfort station to Dec 13; 'campground expansion project'). Algonquin's alerts list every office/dump status.
- Ontario Parks fee table (www.ontarioparks.ca/fees/camping/2026 and /2027, identical): levels AA 52.50/46.50, A 47.50/42.00,
  B 43.75/38.75, C 38.75/34.25 (electrical/non-electrical, before HST). Algonquin Kiosk/Raccoon fee answers of 37.50 / 40.75
  match NO table level - flag, don't rebuild.
- GTC cache equipment lists are broad: Bon Echo's Hardwood Hill and Bonnechere's River Loop/Sandy Flats show 'Trailer or RV
  up to 32ft' while the park page says 'tents or tent-trailers' / 'tents to small trailers'. Report both.
- Parks Canada (plain curl works): parks.canada.ca/pn-np/on/<park>/activ/camping/<campground> (site count, max length,
  rules, dump, map image at pcweb2.azureedge.net/-/media/pn-np/on/<park>/WET4/maps-*/<name>-ENG.jpg with scale bar),
  /visit/tarifs-fees (nightly, extra vehicle, fire permit, admission, reservation fee), /visit/heures-hours (campground
  office dates = operating season), /activ/camping/hiver-winter (winter = walk-in tent only at Bruce). Park phone found
  on the camping FAQ page (/cyprus/questions). reservation.pc.gc.ca refuses - never fetch.
- Private ON parks: Camping In Ontario (OPCA) listing gives Full Season / Overnight RV counts -> nightly share for the
  long-stay test. Operator sites: Booth Landing (Rates.aspx, Map.aspx -> Images/Map/Map_V2.jpg legend seasonal vs
  overnight), Covered Bridge (/category/overnight rates + HST; /category/seasonal-sites season dates).
- CampLife quotes cached in audit/price_research/camplife_tier_2026-10-14.jsonl (one json per park; quotes[].sub).
  Live CampLife needs the driver browser (camplife_api.py via drv_server.py) - not used in this batch.
- Hijacked domains: deerpathlodge.com now spam; Google's website button can point at spam (royalca.cyou). Always open
  the stored website, never trust Google's link.
- Refused/unavailable: reservations.ontarioparks.ca (Azure WAF captcha, curl + headless), allcampsandparks.com (no
  Ontario pages; slugs 404), Google review counts hidden in headless panels.
