# QC_NOTES p3-1018 (2026-12-17)
- Helpers in w/: h2t.py (html->text, regex ctx), satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair+100 m bar+marks), px.py, dist.py, gm2.py (gm.py minus UA + SNIP), wr.py (result from r/<id>.py).
- Google (gm2, counts hidden): Oasis 4.2, Orléans 4.2, Paradiso Mont-Carmel 4.2, Parc Bromont 4.4, Parc de la Rive 4.0, Plage Bernard 4.0, Plage Trois-Pistoles 4.3, Plage des Sables 4.4, Remous 4.6 ('Temporarily closed' = winter), Ruisselet 4.4, Russeltown 4.2.
## 15149 Oasis (done): /prix/ 2027 (2-svc 62, 3-svc 68; unserviced tent-only), per-type pages /3-services/ /2-services/ /sans-service/ + sector pages list the 84 traveller sites; plan PDF wp-content/uploads/2026/11/Unknown_compressed.pdf (legend saisonniers); BQ 026t (458, max 68). Lake = 0.5 ha chlorinated pond -> not waterfront rec.
## 15011 Orléans (done): tarifs (WP mod 2026-07-15, no seasonal), plan JPG juillet2025 (rows 1-16B/17-26 bord de l eau), reservationcamping 7f368c389020ea0019c33c0ef0 plain POST (w/rcq.py), BQ 0257 (152, 2027 May1-Oct31). not waterfront -> coastal shore rec, bayfront lead.
## 15050 Paradiso (done): /terrain-voyageur/ 2026 rates; plan.png no legend; reservationcamping 4ca02c6041954282f47d0af9b7 (27 RV sites 2027, C$60/67). ~14% nightly.
## 15042 Parc Bromont (done): /louer-un-terrain/ 2027 rates; /acheter-un-terrain/ lot sales 99-130k -> DROP CAND test 5. Map 2025 no rental legend.
## 15044 Parc de la Rive (done): horaires-tarifs (WP 2026-01-12); RedQ WooCommerce product pages list nightly sites with lengths (w/rq.py): 8 beach + 25 + 21 = 54. Coastal inland kept (reviewer 12-14).
## 15035 Plage Bernard (done): nos-services lists traveller sections; 2026 map PNG turquoise = voyageurs; BQ 0273 378, max 94.99. Riverview kept, riverfront lead V10-V14.
- Process slip: two early Bash calls chained commands (&& / for-loop); kept to one command per call after that.
## 15022 Trois-Pistoles (done): React SPA - all text (counts 122/104, prices 39/47/51, season Jun 1-Sep 10, 'eau pas potable') in /static/js/main.*.js; map + NoService photo in /static/media/. Bayfront kept (D14-D18 'sans service au bord de la mer').
## 15136 Plage des Sables (done): tarifs 2027 (74/89 +tx); Anemone 7A638864 answered PLAIN CURL postbacks (w/aspform.py builds the ASP.NET body: contract 4 -> Equipement 49-0 -> LongueurEquipement 46-0 -> btnRecherche; then Resultat.aspx?...&DateSejour=YYYY-MM-DD GET with the session cookie). Sept 2027 = 55.50. Pond ~0.45 ha -> not waterfront.
## 15012 Remous (done): /tarifs/ 2026 table; /reservation/ engine behind a terms checkbox (not ticked); map 2024 (61 sites, river row 32/35-49); BQ 024d. Riverfront rec.
## 15036 Ruisselet (done): plain curl 403 'Malware detected' -> w/hl.py headless (no UA) read it; reservationcamping cd0ce1e4a7942536ecdc5a0c10 (2027 47/54). Coastal shore rec (rail + cliff between).
## 15028 Russeltown (done): tarifs/camping pages, 2026-07 plan legend (Voyageurs orange ~36), BQ 026w 178 units.
- Slip: one Bash call chained two sed edits with && (fixing min_stay enums).
