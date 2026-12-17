# QC_NOTES p3-1012 (2026-12-17)
- Helpers in w/: h2t.py, satu.py (Esri export URL EPSG:3857, no UA), cross.py, px.py, dist.py, sq.py (Sépaq cache summary per entry id + site details), wr.py (writes result from r/<id>.py).
## 12571 Lac Rodayer / 12555 Waswanipi (done)
- Official source: Tourisme Eeyou Istchee Baie-James 'Rest areas' PDF (live plain curl OK even though the site's HTML pages 403): eeyouistcheebaiejames.com/fichiersUpload/fichiers/20230616114405-rustic-sites-lookouts-and-trails.pdf - tent icon = rustic overnight site; 'voluntary contribution suggested'; no operator named. Linked from Wayback 2026-05-21 maps-and-routes page. Wayback copy truncated at 5 MiB.
- routebaiejames.com = 2004 fan guide. None of the other Billy-Diamond rustic sites are in the DB (lead list in 12555 flags).
- Esri street map does not draw Route Billy-Diamond.
- Added helpers: hctx.py (html->text lines with context; replaces grep pipes), site.py (one line per Sépaq site page: vehicle lines, services, view/sun, lot).
## Method findings (useful to the next Sépaq batch)
- Sépaq camping maps: /resources/docs/rf/<code>/<code>_carte_camping_<name>.pdf (linked from each reserve's information.dot) 301s to /sites/default/files/documents/... and downloads by plain curl (lvy_carte_camping_lavieille.pdf, pal_carte_camping_echo.pdf). National parks: <code>_carte_camping.pdf (gas, pta) or _<sector> (fro_carte_camping_sud). Mont-Tremblant has none on that path (404); its 'Guide du camping' PDFs are /contentAsset/raw-data/<uuid>/fileAsset (live 403; Wayback copy truncated at exactly 1 MiB, unreadable). Wayback copies of other big PDFs were also cut at 1 MiB this session.
- Wayback site pages: web/2025id_/https://www.sepaq.com/en/reservation/camping/<leaf>/<site-slug> redirects to the nearest capture; most sites have one. They carry 'View of a lake or river', sun/shade, pets and Eligible Equipment (the 2026-10-12 cache has details for only ~1 site per price group). Photos (imagescloud.s3-accelerate.amazonaws.com/images/galleriemedia/...) download live by plain curl.
- Wayback CDX prefix/matchType queries returned 'Temporarily Offline' pages; exact-URL CDX worked.
- Gzipped Wayback captures (gas info, pal info): decompress with python gzip before parsing.
- 'Seasonal campsite' on a Sépaq site page (Lac-Écho A14/A15) does not mean seasonal-only: A14's 2026 page sells it per night.
## Per entry
- 12500 Frontenac Baie Sauvage: 86 sites (45 two-svc, 17 elec, 24 semi), all 'All types of RV', 30 A; dogs banned in Secteur Sud; not waterfront (east loop 25-60 m in woods behind La Brise trail).
- 12514 Mont-Albert: 76 sites (51 semi, 19 water, 6 elec 15 A) - stored 28 wrong; fit varies by site (45 RV 40 ft; 1 trailer only; 20 RV 30 ft; 16 RV 25 ft); pin 292 m to loops.
- 12504 Camp-de-Touage: 26 unserviced + 44 two-svc 30 A + 10 Espace VR (RV<25 ft); dogs only 466-493 and Espace VR; not waterfront.
- 12483 Lac des Sables: 79 semi only; loops ~400 m from lake; pin 255 m.
- 12482 Lac-Chat: 82 two-svc + 3 full; 50 A at site 1; pads 50-70 m from lake in forest; site 71 photo all woods.
- 12480 Lac de la Vieille: 65 sites (38 full hookup 30 A, non-potable water; 27 semi); view sites 47, 48 (RV 40 ft), 50, 51, 53 - lakeview confirmed; map north arrow ~20 deg left; winter imagery only; pin estimate 364 m.
- 12481 Lac Écho: 48 semi; only A14, A33 (RV<25) and A15 (RV<30, 2023) take a motorhome; view sites A24, A25, A27, A33; lakefront -> lakeview; stored water true wrong.
