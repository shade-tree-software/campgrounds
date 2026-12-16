# QC_NOTES p3-1003 (2026-12-16)
- Helpers in w/: satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair+100 m bar+marks), px.py, dist.py, gm2.py (gm.py minus UA + SNIP), h2t.py, anem.py (Anemone engine headless search), wr.py (result writer from r/<id>.py).
## 12626 Rivière Matane (done)
- montcastor.ca camping page plain curl: 2027 rates before tax; map PNG wp-content/uploads/2026/07/camping-2026.png (no seasonal class; 'Routes quatres roues').
- Anemone engine (anemonecamping.com RecherchePartenaire.aspx?PartenaireID=...): ASP.NET postbacks; w/anem.py headless: contract 'Voyageurs camping', Equipement Motorisé '49-0', length options 15/20/25/30... ft (no 23 -> use 25), services 'Tous' -> per-site list with prices. Works.
- Esri export 150 m half-width -> HTTP 500 again; crop/upscale the 300 m frame.
## 12474 Rivière-à-la-Pêche (done): PC camping page + tarifs-fees + heures-hours plain curl; park phone on /pn-np/qc/mauricie home (819-538-3232); info/coord-contact 404.
- Google panels (gm2.py, one run): St-André 4.7, St-Joseph 4.5, Un Air d'Été 4.1 (site campingairdete.com), Plateau 4.4 ('Temporarily closed' = winter), Soleil Couchant 4.5, Sous-Bois 4.2 (phone 581-500-5311), Plage 4.3, Chenal-du-Moine 4.2. Counts hidden.
## 12577 St-André (done): reservationcamping plain POST works (w/rcq.py summarises); plan download_file JPG (no seasonal class); Esri 180 m half-width 500.
## 12553 St-Joseph (done): site 403 'Malware detected' to curl, fine in headless (w/pgt.py, w/pwget.py for the PDF). Map 2023 legend seasonal green.
## 12603 Un Air d'Été (done): operator site campingairdete.com (http only); engine map /plans/airdete_map.jpg legend seasonal orange -> ~36/347 nightly (10.4%).
## 12597 Plateau 5 Étoiles: NOT WRITTEN - campingauplateau.ca = Cloudflare 'Just a moment'/'Performing security verification' to curl AND headless (2026-12-16); Wayback CDX (domain match, any date) empty + availability API empty; repo caches (price_research 2026-10-16 pages/browser, hightier engines) only 403/blank; campin.ca slug 500; Bonjour Québec listing URL not findable (search page JS, sitemap has no listings). Google 4.4; GS directory no rate; RV Life 5.0/3, $$$, 222 sites.
## 12566 Soleil Couchant (done): terrains page rates (modified 2025-08-29); engine dc231ec80c870d729210989df0 (no unserviced for motorhome); plan 2024 legend seasonal yellow.
## 12606 Sous-Bois (done): engine 82e27d3c...; plan 2025 Plan_Camping_Sous-Bois_2025; nightly ~35/155.
## 12541 Carleton (done): tarifs 2027; Anemone 72372ba4 (needs persons fields + 'Réservation en ligne' contract; results by section Est 111/Ouest 138); imagery ~41 m to water.
## 12546 Plage (done): Checkfront inventory GET works plain; 2027 season unset; riverview kept (tree band).
## 12552 Chenal (done): engine f2d457be...; 2027 69 May / 79 July; map 2026 Carte-Normal-JPG; gateway none.
## Finish (2026-12-16): 10 of 11 results written; 12597 not written (all own pages refused - Cloudflare). apply.py dry run: "10 results ready, 10 note rewrites", no !!.
