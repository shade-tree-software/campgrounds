# CA phase 7 p3-692 notes (2026-11-29)

Source tips:
- recreation.pge.com: site search = POST index.asp with actiontype=search, reserve_type=camping, parent_idno=<park>, camping_arrive_date/camping_depart_date (MM/DD/YYYY). Cards carry 'Use Fee' (stay total), 'Parking Length', 'Max People'; the card thumb divs carry data-lat/data-lng per site (same order as the cards).
- The PG&E 'Opening & Closing Dates' PDF lists only facilities open now; closed-for-season parks drop off it. No Wayback copies.
- FS Mendocino slug for Sunset Point is /r05/mendocino/recreation/sunset-campground (FS name 'Sunset Campground').
- NPS seki campground pages are script-loaded: use the NPS API (developer.nps.gov, DEMO_KEY) campgrounds + alerts.
- USGS 3DEP epqs.nationalmap.gov is slow and times out often; query one point at a time with curl -m 12-25.
- rec.gov campground map PDFs (cdn.recreation.gov/public/...) render with pdftoppm; they show which spurs point at the water.

Results:
- 13646 Stanislaus Co. Fairgrounds: $50 FCFS nightly, 30A (not 50), water+sewer; passes fairground test.
- 11935 Stanislaus River: $30 FCFS, 25 sites; creekside lead under canopy.
- 11958 Stough Reservoir: free; lakeview -> not waterfront (~1-acre pond).
- 11897 Strawberry (Sly Creek): $20 FCFS 17 units; max_rig 30 cleared; pin/waterfront lead.
- 11950 Strawberry Point (Ice House): $10 FCFS 10 sites; website/phone; lakeview lead.
- 11889 Stumpy Meadows: $36, 40 sites, max 26 ft, rec.gov + FCFS; not waterfront confirmed.
- 11908 Sundew (Bucks Lake): lakefront confirmed (002/004/005/013); $30 FCFS; 21 sites; no potable water.
- 11974 Sunset (Grant Grove): $32 reservation only; no dump (note fixed); max 47 (NPS 30).
- 13691 Sunset (Union Valley): $36, 121 sites, dump; lakeview lead for 090/091.
- 14935 Sunset Point (PG&E Lake Pillsbury): $16 FCFS 54 sites, max 55; lakeview kept; Google 4.5/29.
- 13265 Table Mountain (Angeles): open; $30, 102 sites, max 61; phone -> (760) 316-7828.

apply.py dry run: 11 results ready, no '!!'.
