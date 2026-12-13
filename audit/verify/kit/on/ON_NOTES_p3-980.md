# Ontario notes, p3-980 (2026-12-13)

- HCA (Hamilton Conservation Authority): conservationhamilton.ca/conservation-areas/fifty-point/ (plain curl 200; address/phone block,
  camping blurb, season Apr 1-Nov 30); /admissions-fees/ (2026 camping fees per area); 2026-Fee-Schedule_FPCA.pdf (reservation fee,
  seasonal rates); /hca-camping-rules-and-regulations/ (11-month window, 6 people, 2 vehicles). Brochure 2023 PDF page 2 = campground
  map with site numbers + '30 full service seasonal campsites, and 40 full service overnight'.
- hcareservations.ca = Azure WAF 403 (one try). Wayback capture 2026-01-28 shows the Camis/GoingToCamp shell (Chrome.png/Firefox.png/
  500_moon.png, main-*.js) -> platform goingtocamp.

## Later findings (p3-980)
- Campspot availability API from page context: guests=0,2 and 0,2,0 -> 400 GATOR-41 "Unknown request"; list page with guests0,2 -> []. Great Canadian (park 3045) closed 2026-10-13..2027-05-13, 2027 inventory not loaded.
- Golden Lake Park map is /campground/ (not /campground-map/).
- FWHP books through reserve.ontario-attractions.ca (inventoryGroup 1811843688).
- Grundy Lake map PDF: /pdf/maps/grundylake/GrundyLake_CampgroundMap.pdf; Halfway Lake map on d3qg2e5mo0nqeo.cloudfront.net/pdf/maps/halfwaylake/campground_map.pdf.
- Camping In Ontario slug happy-hearts-park works (counts: 30 Full Season / 93 tent / 37 RV / 35 wilderness / 6 rental / 8 glamping).
- apply.py dry run: 11 ready, 11 note rewrites, no "!!".
