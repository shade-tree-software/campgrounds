# AL_NOTES p3-1038 (2026-12-18)
- Batch (4): 14440 Unhitched RV Cullman, 13387 Van de Graaff, 4919 Wheeler Reservation, 4994 Wills Creek.
- Helpers (no UA): pwt.py (headless default-UA page text + html), nb.py (Newbook: select #equipment_type 4 = Class C, fill #equipment_length 23, Tab + jQuery change -> results refresh; DON'T click input[value=Search], that's the WP site search), esri.py (Esri/USGS export URL, 3857 square frame).
- allcampsandparks: city list at /parks/alabama/<city> gives the real slug (unhitched-cullman-cullman-alabama-cullman-al).
## 14440 Unhitched Cullman DONE: Newbook $45 Jan+Jun 2027 (weekly also $45/n); 110 RV sites on 2026 map; Google 4.6/697; background-check line; pin ok.
## 13387 Van de Graaff DONE: TCPARA page $15/20, 10 RV water-only + 6 tent + 14 walk-in = 30; WebTrac (altuscaloosaweb.myvscloud.com) Cloudflare-blocks curl AND headless; OSM caravan_site way 519474583 (cap 10) ~48 m from pin; 8.4-acre pond ~50 m N through trees -> nwf kept.
- OSM API 0.6 map bbox (plain curl) is the quickest site locator when imagery predates or canopy hides pads.
## 4919 Wheeler Reservation DONE: county page $15/$10 sr, 28 sites W/E (amps unstated), showers/dump, FCFS except phone-reserved opening weekend (fcfs after_cutoff cleared), 14 vs 30-day max conflict, season late Mar-mid Oct (2026 opened Apr 4); 2022 hand map pads 30/50/75; lakeview kept (pads ~40 m through forest, 177.6 vs water 168.2); pin on AL-101 ~220 m -> 34.81667,-87.38041 (180.7); phone -> 256-764-1388.
- SLIP: one 'curl ; cat' chain for the first EPQS call.
## 4994 Wills Creek DONE: now steadystays.com page; Campspot white-label book.steadystays.com (ParkId 4186): csui.py clicks 'Select Dates', day aria-label '12 January 2027', next = button[data-direction=next], Search; type detail page shows '$55.00 x 1 Night / Taxes / Booking Fee $3.00'. $55 Jan/Mar/Jun 2027 -> PRICE DROP CANDIDATE (no GS/gateway); Google 4.3/227; 65 RV (44 'Monthly' types but sold nightly, 35-38 open); pin ~380 m -> 34.45865,-85.73734 (256.2); nwf (creek 60-70 m behind trees).
## DRY RUN: apply.py 4 ids -> 4 results ready, 4 note rewrites, no !!
