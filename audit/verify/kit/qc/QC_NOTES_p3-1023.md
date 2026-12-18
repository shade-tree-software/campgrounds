# QC_NOTES p3-1023 (2026-12-17, all Sépaq)
- Helpers in w/: sq.py (Sépaq cache summary for several entry ids: per leaf/type counts, names, 2027 prices, cached site details), sqp.py (parse saved Wayback Sépaq site pages, gzip-aware), satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair + 100 m bar + marks), px.py (pixel -> lat,lng; 'dist' mode).
- Wayback site pages: curl -sL 'https://web.archive.org/web/2026id_/https://www.sepaq.com/en/reservation/camping/<leaf>/<slug>' redirects to the nearest capture (mostly 2025). Season line for 2026 appears on captures from mid-2025 on.
- Process slips: two early calls chained commands (';' between two sq.py runs; 'cd && python3' when editing sq.py). One command per call after that.

## 12488 Lac-Provost (done): 61 electric (RV 30-40 ft) + 21 semi (tent/van only); season Apr 24-Nov 1 2026; pin on day-use beach (~200-390 m from loops, optional move).
## 12486 Lac Savary: lakefront -> lakeview (8, 20, 45, 52 view; 25-40 m wooded band + beach); pin in lake -> 46.7551,-76.3967 (248 m).
## 12485 Lac-Rapide: lakeview confirmed (4, 29 view); pin in reservoir -> 47.2239,-76.7292; website deep link .../lac-rapide.
## 12497 Lac Saint-Bernard: phone 1-800 -> 819-265-2098; count 100 -> 82; max rig 30; lake-side sites are walk-in tents.
## 12484 Lac des Sucreries: ONLY site 8 (electric) takes a 'Recreation vehicle' (25 ft) of 22 sites read; semi sites list camping van/trailers but no RV -> one-site keep with caveat; base -> electric C$42.50-51.90. Dogs only on 35-39.
## 12516 John: 24 sites, RV 25-40 ft on serviced 1-10; semi tents/van. Season May 22-Sep 6 2026. Website deep link .../camping-john.
## 12515 Étang-à-la-Truite: lakeview confirmed (#4-#6 RV<25, view; ~20-30 m behind tree fringe). 15 A at #1-2.
## 12523 Lac Arthur: DROP CANDIDATE - 17 of 30 site pages all tents only.
## 12522 Lac Walker: 46 sites (not 81), no electric, non-potable; lakefront kept borderline (1-12 pad fronts ~40-50 m across open sand).
## 12519 Port-Daniel: river ~15-25 m wide (creek class), only site 33 near it -> not waterfront kept; season May 29-Oct 4 (loops 1/3 Sep 27).
## 12517 Lac Rimouski: lakefront -> not waterfront (RV sites 1-6 inland of the road, no view listed; 7-12 walk-in tent platforms); pin move ~495 m -> 48.0143,-68.2085 (333 m); reception 581-805-8006.
- Methods that worked: Sépaq map PDFs live at /resources/docs/rf/<code>/<name>.pdf (names from the Wayback information.dot page); Esri exports under ~300 m half-width can return HTTP 500 (Lac Walker 220/300 m) - crop a larger frame.
