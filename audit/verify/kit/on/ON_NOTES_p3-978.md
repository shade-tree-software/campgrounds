# Ontario notes, p3-978 (2026-12-13)

## Findings for the next batch (p3-978, 2026-12-13)
- Refused (one try each, not retried): koa.com/campgrounds/barrie/ 403; otonabee.goingtocamp.com/api/resourceLocation 403; www.grcacamping.ca 403.
- Camping In Ontario slugs: barrie-koa -> 301 barrie-koa-campground (works); blairton-tent-trailer-park, blairton-trailer-park, blueberry-hill-campground all 404.
- Let's Camp booking.platform must be "operator" (91 existing entries); "letscamp" fails the schema. Sites with dates give no rates off-season (no futureAvailableDates).
- GRCA: grandriver.ca/outdoor-recreation/conservation-areas/<park>/ (season, site counts) + .../conservation-area-fees/<park>-fees/ (nightly table incl. HST, includes a 'Premium Unserviced (waterfront)' class) + campsite map PDF on media-001-ca.cdn.govstack.com (2 pages; page 2 = per-site map).
- Operator maps: blairtontrailerpark.ca parkMapLite_2017_final.gif colours Rental/Transient/Seasonal; blueberryhillcampground.ca BBH-MAP.pdf needs https (http 301); Breakwater map at blog.meldrumbaymarina.ca/wp-content/uploads/2022/03/Breakwater-Park-Campground-Map.jpg.
- Blueberry Hill's 'no overnight camping (COVID)' banner is inside an HTML comment - not displayed.
- Beavermead: Otonabee map + rates on otonabee.com; Arrowhead/Awenda park_map.pdf scaled (Awenda's rotated).
