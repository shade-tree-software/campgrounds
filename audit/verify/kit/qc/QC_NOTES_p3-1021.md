# QC_NOTES p3-1021 (2026-12-17)
- Helpers in w/: h2t.py (html->text, regex+ctx), satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair + 100 m bar + marks), px.py, gm2.py (gm.py minus UA + SNIP + address), netcap.py (headless capture of matching responses + page text), rpasum.py (reservationpleinair unite/unites summary), blobs.py (colour-component count on an operator plan).
- Google (gm2, counts hidden): Diable 4.0, Mine de Cuivre 4.3, Chutes Fraser 4.2 (Google pin 47.6769,-70.1770 - 1.7 km from stored), Chutes Hunter 4.0, Étoiles 4.7, Gouffre 4.3, Lac Lyster 4.4, Parc 4.5, Rivage 4.1, Descente des Femmes 4.0, Frelighsburg 4.5. All phones match stored.
- Process slips: the first gm2 call was `cd X && ... ; cat` (chained); two later calls piped to head/sed. One command per call after that.

## 15052 Diable (done)
- New static site (wpax): /tarifs (2026 'à partir de' 51/66/74/80 +tx), /plan-du-camping -> /uploads/documents/2025-plan.pdf (DWG plan, legend traveller 0/2/3-svc colours vs Saisonniers red, Annuels blue).
- reservationpleinair 'diable': netcap on /fr/choix-unite/CP/liste -> api/diable/unite/unites (220 online). Unserviced all tent-only.
- PrixBase GET https://www.reservationpleinair.ca/api/<slug>/Unite/<id_unite>/PrixBase?dateDebut=YYYY-MM-DD&datefin=YYYY-MM-DD&idEquipement= answers plain curl with a bare number: P8 73 (2026) / 76 (2027), 3-svc 30 A 82, 50 A 87 - all above the posted 'from' prices. Price drop candidate (borderline, reviewer).
- Riverview kept; riverfront lead 16A-20A (tree band).

## 15158 Mine de Cuivre, 15019 Chutes Fraser, 15163 Chutes Hunter, 15145 Étoiles, 15153 Gouffre, 15040 Lac Lyster, 15137 du Parc, 15150 Rivage (done; see result flags)
- campin.ca (Camping Québec engine) GET search with authorized_equipments=3, max_length_equipment=23 answers plain curl (Fraser).
- Anemone (Gouffre) and reservationcamping.ca (Étoiles) have no 2027 inventory loaded.
- reservationpleinair 'parc' slug is dead (502).

## 15129 Descente des Femmes (done)
- Operator site stale ('saison 2024 est terminée'); reservation page C$45 3-svc 15 A, tents C$37, phone only, cash only. Services page still says showers/laundry 'fermés pour la saison 2021'.
- Imagery: pond ~0.2 ha; Saguenay shore ~200-300 m S beyond village. Not waterfront.

## 15144 Frelighsburg (done)
- /tarifs: 44.50 / 53 / 58 / 65 (avant taxes), season 2,240-2,585; 2-night weekend, 3-night holiday minimums.
- Plan 2024 (plan_2024-1.jpg): no seasonal class in legend; 'Terrains disponibles pour voyageurs' beside the river sites.
- RPA 'frelighsburg' 25 units online (18 MH23). PrixBase 011 2027-07-07 = 44.50.
- Creekside kept: river ~18-21 m; riverside nightly 011/021/029 fit a 23-ft motorhome.
- fees.seasonal is a time-of-year rate list (name/opens/closes/nightly), NOT season-long prices - put season prices in fees.note.
