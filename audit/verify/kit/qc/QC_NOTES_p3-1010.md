# QC_NOTES p3-1010 (2026-12-17)
- Helpers in w/: h2t.py, satu.py (Esri export URL EPSG:3857, no UA), cross.py (crosshair + 100 m bar + marks), px.py, dist.py, gm2.py (gm.py minus UA + SNIP), rvl.py (RV Life Algolia aroundLatLng), bqp.py (Bonjour Québec listing lines).
- Bonjour Québec listings answer plain curl (no UA) at /fr-ca/repertoire/hebergement/<slug>/<code>; find the URL with WebSearch '"<name>" <town>' (bonjourquebec results come first).
- Google panels (gm2, ratings only, counts hidden): Plage Laliberté 3.9 (!), Camping Rimouski & Motel de l'Anse 4.1 '2-star hotel' (shared listing, phone 418-721-0322), Tadoussac 4.0 '2-star hotel', Trans-Canadien 4.2 (phone 514-990-6647), Tête d'Indien 4.5, Union Annie -> 'Camping Union Domaine Annie-Sur-Mer' 4.1 '3-star hotel' (domaineanniesurmer.com, 418-936-3563), Au Bord de la mer 4.4, Pignons Verts 4.6, Ste-Agathe 4.4 (campingsteagathe.com, 819-324-0482).
## 12560 Nature Parc (done): no website/Facebook/Google business; BQ only (max C$60, 19 sites, 2027 May 1-Oct 11). Presence drop candidate.
## 12509 Pied-des-Monts (done): sepaq not requested; repo cache qc_sites/qc_site_details 2026-10-12; live grj_carte_camping.pdf (2026); Wayback information.dot 2026-02 (phone 418 439-1227); BQ 024s (season 2027 May 15-Oct 31).
## 12550 Plage La Liberté (done): GoDaddy site /tarifs /plan-2 (PDF on img1.wsimg.com/blobby, legend 6 mois orange / 4 mois blue / journaliers yellow) -> w/blobs.py colour components: ~40 nightly of ~445 = 9% -> DROP candidate + Google 3.9. campin.ca slug camping-plage-la-liberte.
## 12614 Rimouski (done): /services-et-tarifs (2026) + /le-camping (2027 table) + reservationcamping 5aa2a462f2ae947afce470de3b (w/rcq.py: 44 free, C$41.50 no-service for a motorhome). Plan 2025 'vue sur le fleuve' at Secteur E -> coastal shore rec.
## 12578 Ste-Agathe (done): parcregionalsadm.com /camping (2027 tax-incl), map PDF 2024 page 2 legend traveller colours vs brown seasonal; reservationcamping 5c5dbdc14c7b860221d2ae5f9c (pre-tax prices). River du Nord 10-20 m -> riverfront -> not waterfront rec (creekside lead 52/53).

## 12615 Camping Tadoussac (Vacances Essipit)
- Operator page answers plain curl; Tarifs table 2027 (taxes en sus): low 41/49/56 (view 76/83), high 48/58/66 (view 84/92); 'Minimum 2 nuits'; 193 sites; May 21 - Oct 11 2027.
- Plan PDF wp-content/uploads/2026/08/Plan-Camping-Tadoussac-24.pdf: 'Vue panoramique' at the top row 1-16 facing 'Fleuve Saint-Laurent'. Bay ~0.7-0.85 km across the village -> coastal shore lead.
- Google 4.0 on its own listing (typed 2-star hotel because of chalets) - not shared.

## 12575 Trans-Canadien
- Site is behind a 'Vérification de votre navigateur' bot check for curl (503); headless default UA passes it.
- reservationpleinair.ca: rpanet.py (headless, captures api/<slug>/unite/search JSON + PrixBase). 19 visitor units, all 'minimum de 7 jours', C$75. Rate page 'Tarifs 2026': C$55 rock overflow / C$75 regular. gateways: none (Montreal 61 km).
- Drop candidates: nightly ~6-7%, price C$75, 7-night minimum online. Phone -> 514-990-6647.

## 12569 Tête d'Indien
- teteindien.com plain curl. Sites 11-18 deluxe 3-service ocean view in the loop 27-48 m from the cove beach (imagery); 21-28 oceanfront 15 A small rigs. Bayfront kept. 2026 June 6 - Sept 7. C$42-58 + tx.
- Esri export 500s at hw 110-150 here; 200 worked.

## 12623 Camping Union Annie
- /tarifications/ gives 525; use /en/camping-gaspesie/pricing/ and /camping/. Plan-Annie-2026.jpg hidden in Divi JSON (et_pb_text_13 url). 46 orange seasonal of ~181.
- Google: own listing 'Camping Union Annie' 3.7 (campground); 4.1 was the sister lodge Domaine Annie-sur-Mer. DROP CANDIDATE on Google (count hidden).

## 12563 Au bord de la mer (Cap-Chat)
- /fr/tarification 404 now; Wayback 20260608 capture has 2026 rates (31.31-47.84 + tx; 'bord de mer' 30 A C$47.84). ReservPro widget (netcap.py) lists 'BORD DE MER' class. Bonjour Québec 02ch: May 22 - Oct 14 2027 tbc, max 50.84, 79 + 5.
- Coastal: front row ~20 m from beach crest, ~40 m from water -> bayfront.

## 12565 Pignons Verts
- Plan legend: 28 seasonal vs 27 nightly (~49%). Engine 22 units, C$37.40 (15 A) / 43.39 (3 serv), pull-throughs to 55 ft; 15 A + unserviced max 21 ft. ATV trail access (borderline keep). Not waterfront kept.

## Dry run
- apply.py dry run on all 11: '11 results ready, 11 note rewrites', no '!!'.
