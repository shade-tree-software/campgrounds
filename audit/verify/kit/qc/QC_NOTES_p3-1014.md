# QC_NOTES p3-1014 (2026-12-17)
- Helpers in w/: satu.py (Esri export URL EPSG:3857, no UA), cross.py, px.py, dist.py, gm2.py (gm.py minus UA + SNIP), h2t.py.

## 15029 Aqua-Parc (done): .asp site cp1252; camping.asp 2027 rates; zoneclient/camping_quickresultats.asp answers a plain GET (date_de=YYYY/M/D, typeEmplacement VOYAGEUR_3/VOYAGEUR_2/SAUVAGE, typeEquipementPermis MOTORISE, dimensionsPermises 20_24) with free counts by length + quote. ~37% nightly. BQ 02fl.
## 15037 Bonnet Rouge (done): Astro site; /reservation/ 2026 tax-incl + pre-tax; plan PNG legend 37 seasonal / 34 nightly; phone only.
## 15038 Vieux Foyer (done): Wix; plan PDF via filesusr redirect; RéservPro new portal: w/rpro2.py (headless: set #dt-arrivee, click button.btn-sejour, capture ?action=check-disponibilites JSON). C$70, ~10% nightly - borderline x2.
## 15141 Rivière-Noire (done): tarif page has a Lorem-ipsum block with the old stored figures; reservationcamping POST (w/rcq.py) 62 free; plan /plans/emilie.jpg; BQ 028p 251. River ~12-22 m -> creekside.
## 15043 Aventure Sentinelle (done): voyageurs page 67.95-79.95; RPA unit list JSON (64 online; rustic 0-20 pi); plan PNG 2026-08-26; BQ 029i 145.
## 12520 Baie Pénicouane (done): nibiischii + sepaq + quebecvacances + rvezy Cloudflare; Wayback offline; BQ 02bn read (24 sites, 55 max, Jun 4-Sep 6 2027); repo fee cache; clouds over the camp; gravel approach on imagery.
## 15126 Baie du Diable (done): tarifs 2024 (+tax) 50/60; plans Pionniers/Aventuriers no nightly legend; BQ 029j 316, May15-Oct1 2027; nightly share unmeasured; lakefront -> lakeview rec.
## 15014 Baie-des-Sables (done): tarif 2027 49-75; map 2025 seasonal 1-68 of 350; lakeview -> not waterfront rec; ownership lead (Ville de Lac-Mégantic).
## 15151 Beau-Soleil (done): tarifs + politique (plus tax); RPA unit list 25 (12 motorhome); BQ 029b 144; 49-60.
## 12539 Camp d'Accueil (done): tarifs 2026 tax-incl 37.70 + entrance; plan PDF (Campin 2020); off-season = municipal line; pin in lake (96 m move optional); lakefront -> lakeview rec.
## 15051 Caravelle (done): tarifs 2027 45/60 +tax; plan 2025 legend Voyageurs only 179-181, 250-252 (+tents 271-273, pull-thru 126-134/254-260) of 402 -> DROP CANDIDATE <10%.
## Finish (2026-12-17): 11 of 11 written; apply.py dry run '11 results ready, 11 note rewrites', no !!. Drop candidate 15051 (<1 in 10 nightly on its own legend). Wayback offline today; nibiischii/sepaq Cloudflare.
