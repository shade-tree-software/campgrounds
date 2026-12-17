# QC_NOTES p3-1013 (2026-12-17)
- Helpers in w/: h2t.py, satu.py (Esri export URL EPSG:3857, no UA), cross.py, px.py, dist.py, gm2.py (gm.py minus UA + SNIP), wr.py.
- Google (gm2, counts hidden): Québec en ville 4.1, 2 Rivières 4.3, Ange-Gardien 4.2, Jonquière 3.4 (!; ph 418-542-0176), Île Melville 4.3.
## 12527 Québec en ville (done): /fr/tarifs (undated nightly, 2027 seasonal), plan PNG 2025-12 legend Passant yellow/orange vs Saisonnier green -> 42/165; BQ 023x 166, max 63. Pin entrance 236 m.
## 12530 Beauport (done): city fiche iframe affichagesite.villequebec.quebec/installations-sportives/fiche/?IdFiche=43 (rates tax-incl, rules, counts); plan PDF 2023 no seasonal; campin id 73 (2027 not loaded).
## 12510 La Loutre (done): live map sites/default/files/documents/lau_camping_loutre.pdf (dotAsset 7e473874...), Wayback site pages (2026 season, no lake-view line), cache 119 sites. lakeview -> not waterfront rec. Lead Belle-Rivière.
## 12542 Godbout (done): municipalites-du-quebec.com/godbout/camping.php (official town site; 2025-26 rates, 12 sites, phone/email), BQ 033o (2027 Jun 6-Sep 13 tbc, 30 A, 10). Esri 150 m frame 500 -> crop. riverview -> coastal shore rec.
## 12538 Saint-Fabien (done): /camping/ 2027 rates+counts; plan 2024 (no seasonal); reservationcamping 237ca38c... (2026 Jun 19-Sep 20, 2027 not loaded).
## 12534 Pointe-Scott (done): roberval.ca attraits page halte block + 2026 rules card/site plan PNGs on cdn.prod.website-files.com (30 places, 2 nights, free, no reservation). lakeview kept borderline.
## 12532 Chibougamau (done): faunenord.org/camping-2/ (FR current; EN stale 2023), campin id 87, BQ 02hk max 38.01. No site rates posted.
## 12533 Jonquière (done): /horaire-et-tarifs/ undated, plan-camping2026-compressed.pdf (no seasonal class), Anemone a3300bef (hall rental only until Feb 1), BQ 02hf. Google 3.4. Phone -> 418 542-0176.
## 12529 Melville (done): tarification 2026 (bord de rivière class), reservationpleinair slug melville via w/rpanet.py headless (unite/search + SVG_DATA site plan rendered with w/svgshot.py). riverfront rec; pin in bay -> 46.53206,-72.75169 (76 m).
## 15157 2 Rivières (done): /tarifs-et-reservations/ (2025), RéservPro service pages (plain curl) state per-type online counts of 206 total -> 51 nightly (~25%). Riverview -> not waterfront. campingquebec.com 403.
## 15023 Ange-Gardien (done): /sites rates (48-58 from), site map PNG (no seasonal class), Cloudbeds UI broken headless but page JSON-LD lists nightly units (35) + seasonal "saisonniers et travailleurs" + winter sites. campingquebec.com Cloudflare.
## apply.py dry run (2026-12-17): 11 results ready, 11 note rewrites, no "!!" (fixed 15157 min_stay note -> applies always). No browser left running.
