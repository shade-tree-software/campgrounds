# QC_NOTES p3-1022 (2026-12-17)
- Helpers in w/: h2t.py (html->text, regex+ctx), satu.py (Esri export URL EPSG:3857, no UA), cross.py, px.py, dist.py, gm2.py (gm.py minus UA + SNIP + address), pgt.py (headless text+html), sq.py (Sépaq cache summary per entry id), wr.py (result from r/<id>.py).
- Google (gm2, counts hidden): Floribell 4.1 ('3-star hotel', shared with inn), Parc Estrie 4.5, Ange-Gardien 4.3 (typed 'Sugar shack'), Érables 4.3, Lac Libby 4.5 (Google phone 1-800-361-3765), Mill Dam Park 4.6 (Park; +1 819-647-2979, 74 Rue Clarendon).
- Process slip: one Bash call chained sed && wr.py (15030). One command per call after that.
## 15030 Floribell (done): /camping 2026 (updated 2026-03-18), plan 2019 PDF legend (Saisonniers white; ~24 RV + 3 tent nightly of 144), BQ 02ee (154, 2027 May 8-Oct 4 tbc). Lakefront -> lakeview (lake rows seasonal; LAC 1 behind the beach).
- 15160 Parc Estrie: RMS 8773 three 2027 dates; map colour count ~28% nightly; no lot sales (dealers sell units).
- 15142 Ange-Gardien: 2025 table still posted, BQ 2027 max 57.5 matches; online engine closed -> phone; nightly unmeasured (Oct engine ~25%).
- 15154 Érables: RMS 8772 (2027 47-76); 2026 map south-up, Voyageur ~121 / ~610 (~20%); trout pond ~1.2-1.5 ha, nightly 1402-1426 even + 1501-1510 'Overnight Partial Service Waterfront' -> pond kept.
- 15359 Lac Libby: 2027 rates 47/55/57/70, season 05-14..10-11; shore rows seasonal; Yogi 1/2/4 hedged both sides -> lakeview not proven, downgrade recommended. blobs.py now takes MINPX env.
- Process slip #2: one px.py call chained two commands with ';'.
- 12525 Mill Dam: town policy PDF (Res #107-25, C$20/day, C$100/wk after 2 wk, fair weekend via Minor Hockey) + MRC page ('Free RV Rest Stop', 3 spaces, self check-in). Inclusion borderline (RV stop). Phone 819-647-2979. Water hookup unsupported.
- Sépaq: Wayback site pages web/2025id_ or 2026id_ + w/sqp.py (gzip-aware parser of the site block). mot information.dot 2025-11 capture = 403; 20250601id_ works (819 688-2281). aig phone 819 637-7322 (637-2480 = staff ext). mme 819 888-2941.
- 12503 Abijévis: only 26 has a lake view; semi sites RV<20; lead Espace VR Barlow (Lac Loïs) not in DB.
- 12518 Cascapédia: all sampled RV<40 (templated), 10% grade 4 km flagged; 2026 season 'Apr 24 - Nov 26' as posted.
- 12502 Franceville: 76 campsites; no water.
- 12498 Grand-Pin: 1, 2, 15 (50 in 2018) RV<25; most <20 or tents; phone -> 819-688-2281.
- 12487 Lac-Escalier: 4-7 'View of a lake or river' + RV<30 -> lakeview recommended; max rig 30.
- apply.py: 15142 fees would overwrite manual note -> dropped the fees group (values unchanged). All 11 clean.
