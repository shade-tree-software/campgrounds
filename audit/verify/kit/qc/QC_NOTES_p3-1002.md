# QC_NOTES p3-1002 (2026-12-16, first Quebec batch)
- Helpers in w/: satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair + 100 m bar + marks), px.py (pixel->lat,lng), dist.py, gm2.py (tools/gm.py minus UA + SNIP), h2t.py.

## 12507 Baie-Éternité (done)
- sepaq.com: HTTP 403 Sépaq security challenge ('Un instant…', "veuillez effectuer l'action demandée") to plain curl AND headless Chromium default UA (2026-12-16). Not solved. Wayback works: CDX without &filter (filter -> 'Temporarily Offline'), captures come gzipped (w/ungz.py). Per-site pages /en/reservation/camping/<park>/<sector>/<loop>/<site> are captured (2024-25) -> eligible equipment (w/sqdet.py).
- Repo cache: audit/state_park_fees/qc_sites_2026-10-12.json (every Sépaq site, 2027 prices for 06-08/07-13/07-17/09-07) + qc_site_details_2026-10-12.json (a few sites per type). CAUTION: the cache's fits() counted 'Trailer under 8 m' as fitting; Sépaq semi-serviced sites often list 'Camping van' + 'Trailer under X' but NO 'Recreation vehicle' -> a motorhome can't book them. Check for 'Recreation vehicle' before taking the semi-serviced base.
- General park maps on imagescloud.s3.amazonaws.com/documents/cartes-generales/<code>_carte_generale_*.pdf (plain curl OK; huge, render crops with pdftoppm -x -y -W -H).
## 12558 Cabano (done)
- campingcabano.com = casino spam (2025+), DNS dead now. Booking on campin.ca: page /fr/search/campings/<slug> has hidden camping_id + 'Ouvert du YYYY-MM-DD au ...'; search URL from README works with plain curl (equipment 3 = Motorisé, 1 tente, 2 tente-roulotte, 4 roulotte, 6 van-life, 7 caravane portée); 10 cards/page, campsite_page=N; card label '<span> 076 </span> (30pi/0S/0A)'. w/campin.py parses cards.
- bqread.py passes -A (refused) -> curl the listing plainly, parse with w/bqp.py. allcampsandparks: no Quebec pages (404). Google panel counts hidden (gm2.py ratings only).
- w/rvl.py = RV Life Algolia aroundLatLng.
## 12613 Dam-en-Terre (done): damenterre.qc.ca rates page plain curl (2027 rates), site map carte.jpg (service colours only, map drawn east-up), seasonal rules PDF gives season rule; Reservit engine 500 headless.
## 12478 Des-Rosiers (done): parks.canada.ca avant-front (current counts), tarifs-fees, Wayback heures-hours 2026-05 for campground dates; map PDF on pcweb2.azureedge.net (not to scale).
## 12631 Griffon (done): campinggriffon.com plain curl OK now (no captcha); campin.ca camping_id 98 ('Aucun saisonniers, 100% passant'); 2027 not loaded on campin in Dec.
## 12551 Hatley (done): campinghatley.com /tarifs/ + /le-camping/ + /plan/ (map legend separates 3 SERVICES (nightly) from SAISONNIER).
## 12599 Lac Saint-Michel (done): campingunion.com plain curl fine; plan JPG URL hidden in Divi JSON (Plan-St-Michel-2026.jpg); 'From' prices = 25% low-season rebate off the table.
## 12602 Lac des Pins (done): campinglacdespins.ca /tarifs/ /services/ /carte-plan-du-camping/ (map PNG 9600x7200, no legend; grey = rate-class blocks). Phone reservations only.
## 12574 Lac des Plages (done): reservationcamping.ca engine answers a plain curl POST (action=10, date_arrivee=YYYY-MM-DD, type_equip=7 motorhome, longueur=23, service checkboxes) -> w/rcq.py parses. Same engine as Hatley. Plan PDF on the Wix plan-du-site page.
## 12622 Paradis Marin (done): new one-page operator site (2026) has no rates; old tarifs.html still captured in Wayback 2026-07 (tax incl). Esri export 500'd on a 150 m zoom 3x.
## 12604 Plage Champlain (done): Google Sites page; Drive PDF via drive.google.com/uc?export=download&id=... (plain curl OK) = rates + hatched-seasonal plan.

## For later Quebec batches
- Private Quebec operator maps usually colour seasonal sites ('saisonnier', hatched/orange/red) - the fastest way to measure the nightly share and to check that shore rows are seasonal (Hatley, Plage Champlain, Lac des Plages: every shore row seasonal -> waterfront downgrades).
- reservationcamping.ca (Pixum) engines answer a plain curl POST to /cgi-bin/reservation.cgi with action=10, camping_id=<hex>, date_arrivee=YYYY-MM-DD, nuitees=1, type_equip=7 (Autocaravane), longueur=23, sans_service/un_service/deux_service/trois_service=1 -> w/rcq.py. 2027 dates already loaded in December.
- campin.ca: 2027 not loaded yet in December for some parks (Griffon) - fall back to the operator fees page.
- Camping Union network (campingunion.com): 'From' prices = 25% low-season rebate off the table; plan JPGs hide in Divi JSON ('url' near btn-plan-*).
- Google Sites operators link Drive PDFs: drive.google.com/uc?export=download&id=<id> works with plain curl.
- Old operator sites survive in Wayback with 2026 captures even after a redesign drops the rates (Paradis Marin).
- Esri export: 150 m zooms at 48.275,-69.46 returned HTTP 500 three times - crop the larger frame instead.
- dry-run apply.py: 11 results ready, 11 note rewrites, no '!!'.
