# QC_NOTES p3-1017 (2026-12-17)
- Helpers in w/: h2t.py (html->text, regex ctx), satu.py (Esri export URL EPSG:3857, no UA), cross.py, px.py, dist.py, gm2.py (gm.py minus UA + SNIP), pgt.py (headless page text), campin.py (campin.ca result cards), wr.py.
- curl needs -g for campin.ca bracketed query params (exit 3 otherwise).
## 15048 Lac du Repos (done): React SPA (headless); bundle names campin.ca slug camping-lac-du-repos (id 95); plan PNG legend Voyageur orange ~47/320. 2027 55/68/70.
## 15133 Lac et Forêt: RéservPro check-disponibilites answers plain POST (interface -9656) -> per-type price, NbrDispo, minimum. 5-night min on all 2027 dates.
## 15131 Lac-aux-Sables: tarification 2027 +tx, plan PDF 2024 legend (green seasonal), Anemone 1FB1C050. LAC row 204-209 across closed road + public beach -> lakeview.
## 15134 Lac-des-Plaines: tarifs 2026 65-72, request form only (phone), map 2022 legend ~45 nightly/211.
## 15146 Larochelle: RéservPro -9280 502 (Cloudflare) 2026-12-17; BQ 023s 455 units, max 72; 111 RV + 16 tent nightly.
## 15024 Levesque: static 2025 site (tax-incl 35/40/45, 36 sites, form broken -> phone), photos + Esri 200 m: edge pads 10-25 m from beach/rocks over open grass -> bayfront kept (no site numbers published).
## 12543 Manic 2: /tarifs/ (2026, 'accès au lac' classes), /nos-terrains/ per-site catalogue (lengths, lake access 48/52-54/61-67), plan 2026 PNG legend grey seasonal 24/78, BQ 02c8. Esri export 500s at <150 m half-width -> crop a 300 m frame instead.
## 12475 Mistagance: PC camping/tarifs/heures pages + CarteCamping-Mistagance-web.jpg (loop A 26 electric, B 65, O oTENTiks). Lengths only on reservation.pc.gc.ca (excluded).
## 15039 Mon Plaisir: prices.php Tarification 2027, home '192 sites dont 72 voyageurs', reservationpleinair mon-plaisir (headless; api/<slug>/TypeUnite, Taxe), BQ 023p.
## 15020 Mont-Plaisant: Shopify pages/hebergements-et-tarifs (2027 tax-incl), Kampwise; campingquebec Cloudflare -> Wayback 20260406 ('Emplacements voyageurs : 72%', 203 sites).
## 12540 l'Oasis: villefalardeau.ca/campingmunicipal (Wix; 2026 tax-incl rates, cash/debit), plan PDF a2af3d_8275...; camp.zone 404. BQ 02ht.
## apply.py dry run 2026-12-17: 11 results, no '!!' (fixed booking.max_stay -> max_stay_nights on 15131).
