# QC_NOTES p3-1004 (2026-12-16)
- Earlier batches' w/ helpers were gone; rewrote in w/: h2t.py (html->text, grep mode), satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair + 100 m bar + marks), sq.py (Sépaq cache summary per leaf pattern, with site details).
- sepaq.com /pq/<code>/ = 403 challenge (curl). Wayback: exact-URL CDX works (no filter); prefix/wildcard CDX = 'Temporarily Offline'. Capture id_ fetch fine.
- Sépaq camping map PDFs fetch LIVE with plain curl: https://www.sepaq.com/sites/default/files/documents/<code>_carte_camping_<sector>.pdf (the /resources/docs/pq/<code>/ link 301s there).
## 12499 Frontenac Rivière-aux-Bluets (done): 30 two-service (113-141,143) + 10 Étoile; 30 A; site 113 RV<20 ft, 130/131 <30 ft. Pin 360 m off -> 45.9327,-71.1558.
## 12492 Jacques-Cartier (done): 'Camping de la Vallée' is not a Sépaq name; covers Escarpement/Alluvions/Bétulaie + Espace VR (all within ~0.7 km at km 10). Esri imagery predates Alluvions/Bétulaie. General map 'Secteur Centre' inset (imagescloud jac_carte_generale.pdf) places them. Phone 418-848-3169.
## 12493 Yamaska (done): map yam_carte_camping.pdf (2026-05); 118 sites page; non-potable advisory Sept 2026; phone 450-776-7182.
## 12494 Lac-Fraser (done): semi-serviced sites RV<=20 ft; electric (Branchu/Colvert) RV<25 ft -> tight fit. 148 sites. Phone 819-843-9855. Wayback mor 2026-12-07 capture is a 403 - use 2026-06-20.
## 12491 Lac-Stukely (done): Frêne 3-service 50 A -> hookups fixed; 273 sites (page).

## 12627 Camping du Phare à Percé - written
- campingduphareaperce.com /camping/ (2027 rates, 112 sites, 10% shoulder discount), map CarteCamping2023.jpg (no seasonal class), /reservation/ (Anemone, opens June 1 2027). Coastal shore confirmed on imagery. max_rig 55 cleared (note prose).

## 12616 Le Genévrier - written
- genevrier.com/en/hebergement-camping/ 2026 rate table (4 site types x 3 periods), 2-night reservation minimum + 3 on holidays; map PDF Carte-Genevrier-2026-Web.pdf colour count ~137 seasonal vs ~167 nightly. Anemone PartenaireID B6A39DA0-... Phone added 418-435-6520.

## 12612 Boisé du Domaine - written
- hoteldudomaine.com Cloudflare-walled (curl + headless); Wayback 2025-05-23 capture read; 2025-10 capture is the wall. Plan webp live. Anemone (C565504A-...) search form answered but my headless search never left step 1 - no quote. Pin ~270 m off (hotel lot). Waterfront lead: lake-side row ~35-45 m from the 4 ha swimming lake.

## 12580 Camping Alouette - written
- Parkbridge page + map PDF (uploads/2026/12/...pdf, '2026.06.30 Alouette Map Pad'): block count ~202 seasonal / ~115 voyageur / 11 premium. RMS 8767/137 Rates page works headless with the rms.sh URL: spring C$45 30A, July C$55; season priced Apr 13 .. night of Oct 23 2027.

## 12630 Camping Baie de Gaspé - written
- /camping/: 140 serviced (50 A + sewer) + 13 unserviced, pull-thru. RéservPro widget has a camping service (35149) but 2027 not open; no rates anywhere. Gateway Forillon 8 km. Coastal shore candidate (open hillside, bay 250-450 m, highway between).

## 15363 Camping Bas-Saint-Laurent - written
- Former KOA. reservationpleinair bsl-resort list URL (rpa.sh pattern) works headless: May/Sept 2027 C$57-58, July C$71-73; Oct 5 priced, Oct 19 not. 2024 plan: ~114 seasonal vs ~113 nightly. Operator photo of site H19 shows the lake -> lakeview evidenced. Pin on office, ~350 m off.

## Dry run
- apply.py over all 11: "11 results ready, 11 note rewrites", no "!!".
