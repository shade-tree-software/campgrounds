# QC_NOTES p3-1019 (2026-12-17)
- Earlier batches' w/ helpers gone; rewrote in w/: gm2.py (gm.py minus UA + SNIP + address), h2t.py (html->text, regex+ctx), satu.py (Esri export URL EPSG:3857, no UA), cross.py, px.py, dist.py, pgt.py (headless text+html).
- Process slips: setup call chained mkdir && cd && heredocs; one gm2 call prefixed with `cd ... &&`. Absolute paths only after that.
- Google (gm2, counts hidden): Saint-Boniface 4.7 (1850 Bd Trudel E), Ste-Madeleine 4.0, Soleil 4.7, St-Louis 4.1, St-Polycarpe 4.5, Du Zoo / St-Édouard 4.4, Ste-Anne 4.1, Témilac Inc 4.1, Union Parc de la Chaudière 4.4 (site button campingchaudiere.com), St-Félicien 4.1, Sainte-Véronique 4.1. Phones all match stored.

## Per-entry findings (2026-12-17)
- 15138 Saint-Boniface: campin.ca; 45-56; 20 motorhome sites free 2027-07-07 of ~70 (~29%). Keep.
- 12535 Saint-Félicien: reservationcamping engine 33.22-65.61 (2027); ownership municipal unconfirmed; water = Rivière aux Saumons, not waterfront; lead St-Prime BQ 02lw.
- 15156 Sainte-Madeleine: RPA unit list; creek row 60-69 / 203/301/302 capped 10-20 ft -> creekside -> not waterfront. 77/282 online.
- 12526 Sainte-Véronique: town (Ville de Rivière-Rouge); 2026 May 9-Sep 28; côté Lac/côté Rivière classes; lakefront -> lakeview recommended; Kampwise unread; BQ says year-round.
- 15143 Soleil: RPA PrixBase GET per unit gives dated prices: T05 2-svc 65 (2027-07-07), 30 (2027-05-12); N03 3-svc 73. 74 online units of ~305.
- 15026 St-Louis: Anemone (date fields did not take headless); 2026 36.37-59.99; share unmeasured.
- 15045 St-Polycarpe: 2026 map legend blue/yellow nightly ~47 of ~287; Anemone answered 'Aucune disponibilité' for 2027-07-07 (not loaded).
- 15128 St-Édouard: 2024 plan legend; Île 1-3 traveller on pond island (~2-3 ha dammed pond); pond kept.
- 15018 Ste-Anne: 2026 plan one 'Voyageurs' block 401-418 (+419-428?) of ~273 -> 6-10% -> DROP CANDIDATE (borderline).
- 15054 Témilac: counters 108 full / 24 tent 2-svc / 14 tent; 2-svc and unserviced are tent-only -> cheapest RV 59; red Passant ~44/108; lakeview kept (sites 6,7,9-15).
- 15161 Union Chaudière: 80 of 178 passage; river nightly 17,19,21,22,26,27,29,31,32,33; river ~150 m; campingchaudiere.com redirects to Union page.
- apply.py dry run: first pass flagged facilities.propane unknown (15018, 15045) - removed; second pass clean, 11 ready.
- Helper anem.py: Anemone partner search needs typed dates (keyboard) + __doPostBack; worked for 15045 after the fix.
