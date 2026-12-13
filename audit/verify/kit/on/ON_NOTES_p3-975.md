# Ontario notes, p3-975 (2026-12-13)

- Ontario Parks park pages: facility icons carry COUNTS in their title attribute ('Campsites (Car Camping) (103)',
  'Campsites (Electrical) (65)', 'Campsites (Seasonal Campsite Rental) (45)'); opicons.py prints them (active = src without 'inactive').
  The Seasonal Campsite Rental count is the provincial seasonal program - it explains why the GTC cache lists fewer sites.
- reservations.ontarioparks.ca/api/resourceLocation: one curl, 403 Azure WAF captcha (2026-12-13) - same as p3-974.
- Ontario Parks campground map PDFs: /park/<slug>/maps lists them (/pdf/maps/<slug>/<name>_campground_map.pdf); electrical site numbers in red, scale bar.
- Esri export at 150 m half-width -> HTTP 500 in northern Ontario (as p3-974); 200 m works.
- Fair Havens 8340: a MANDATORY per-person 'facility amenity fee' (C$10/adult/night) pushes the C$55 site to C$75 - read
  the fees page of any camp/conference centre; written as fees.entrance per person_day.
- Camping In Ontario listing slugs: try the bare name first; a 301 points to the current slug (grand-valley -> grand-valley-daiva-rv-resorts).
- Google web search (google.com/search) answers a captcha to headless - don't use it for counts.
- Family Paradise uses RMS (bookings.rmscloud.com) - JavaScript only; rates from the operator page.
- Parks Canada Hattie Cove: map at pcweb2.azureedge.net/-/media/pn-np/on/pukaskwa/WET4/2026/PNP-Campground.png (electrical sites yellow).
- Agawa Bay: OP camping page states 'More than half of the campsites have a view of Lake Superior' - coastal shore.
  Esri imagery shows the pine strip but no pads; the map is the site source.

## 8370 Latibule / 12672 McGowan / 8344 Merrickville / 8220 Mille Roches (2026-12-13)
- Let's Camp: plain curl + `X-Tenant-Type: camp` works: /api/camps/<slug>?locale=en (status, allowOnlineBookings, info.amenities, settings.rulesTermsConditions, siteTypes) and /api/camps/<_id>/sites?locale=en (siteNumber, electrical amps list, water/sewer, maxRvLength.amount, startingNightlyRate, description with "lake view").
- Hipcamp __NEXT_DATA__ "sites":{"edges":[...]}: pricePerNightBase.format = host price; serviceFee separate.
- mcgowanlake.com wp-content uploads 403 without a Referer; `-e <page url>` fixes it.
- facilities has NO boat_ramp key (apply.py: unknown field) - put boat launches in the note. wifi exists.
- SLPC (St. Lawrence Parks): /alerts/, /operating-dates/, /fees/, /reservations/ all plain curl; the 2026 campground map PDF carries the site classes (waterfront red, premium waterfront orange, 15A black, 30A yellow, 50A green) and a page of park rules (min stays, 23-night max, generator hours). Map is drawn with WEST at the top.
- Seasonal-heavy private parks: the operator's own site map legend (seasonal = white) gives the nightly share directly.
