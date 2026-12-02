# Phase 7 New Mexico - resume

Queued 2026-12-01: 234 entries (102 private, 78 federal, 38 state, 15 local, 1 wma). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM, TX, OK, AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop. AZ COMPLETE 2026-12-01.

Kit (built 2026-12-01 from kit/az/): nm_head.txt (state brief: ownership incl. tribal = private with the permit price; state:NM row (ReserveAmerica, 6-month window, 7-in-20 summer / 14-in-20 winter, $3.50/night RA fee, resident/non-resident schedule, federal passes not accepted) not written per entry; emnrd.nm.gov answers plain curl, ReserveAmerica answers curl with a cookie jar (probed 2026-12-01); R3 forests + alerts and burn-scar closures; NPS length limits; drawn-down reservoirs to full pool, dam tailwaters judged on the river, dry channels are no water; owner-lot resorts (Ruidoso/Red River/Angel Fire) and snowbird parks; gateways.py is national parks only - Carlsbad Caverns, White Sands), mkpara_nm.py, agent_prompt_template.txt, lessons.txt (AZ's + an AZ-rulings line), lead_build.sh / lead_apply.sh (set -eo pipefail) / lead_template.txt, leads in audit/verify/leads/nm_leads.txt.

Standing rulings carried from CA (also in lessons.txt / memory): 22-ft limit passes, 21 and under drops; "RVs not recommended" / high-clearance-only / 4WD = drop; road warning without that wording = keep with caveat; OHV staging camp = drop, general campground with OHV access = flag + keep; indefinite closure ~18 months+ with no reopening = drop, dated closure order or announced reopening = temporarily_closed; trust rec.gov over FS pages; first-come booking = {reservable False, platform none, fcfs always, max_stay_nights 14}.

HOW TO RUN A LEAD (tooling saved here 2026-11-30): `SCRATCH=<session scratchpad> bash audit/verify/kit/nm/lead_build.sh N SLUG` writes $SCRATCH/lead-SLUG_prompt.txt from lead_template.txt; spawn ONE general-purpose agent told to read and follow that file; review its report, then `SCRATCH=... bash audit/verify/kit/nm/lead_apply.sh SLUG "<commit summary>" "- NM lead N (date): ... Next id M."` (add_results --apply, tests, appends the log line, updates Next id, commits, cleans the scratch). add_results skips a name already in verdicts.jsonl - remove that line to re-apply. A lead result within 300 m of a distinct existing entry needs "separate_from": [id] or add_results refuses (lead_apply now stops on that).

To restart in a new session (repo root; S = the session scratchpad dir; ONE agent at a time; AWH says when to stop):

    N=p3-757; python3 -I audit/verify/queue.py --batch $N --state NM --limit 11 >/dev/null && python3 -I audit/verify/kit/nm/mkpara_nm.py $S $N >/dev/null && python3 -I audit/verify/kit/mkbrief_mo.py $S $N $S/${N}_para.txt >/dev/null && mkdir -p $S/$N && cp -r audit/verify/kit/il/tools $S/$N/tools
    IDS=$(python3 -I -c "import json;print(', '.join(str(x['entry']['id']) for x in json.load(open('audit/verify/batches/$N.json'))))")
    sed -e "s#SCRATCH#$S#g" -e "s/p3-NNN/$N/g" -e "s/: IDS\./: $IDS./" audit/verify/kit/nm/agent_prompt_template.txt > $S/${N}_agent.txt
    printf '\n' >> $S/${N}_agent.txt; cat audit/verify/kit/nm/lessons.txt >> $S/${N}_agent.txt; echo "$IDS"

Launch ONE background general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly. It is your complete task (phase-7 verification of eleven New Mexico campground entries: <ids>) and its hard rules override anything else you read. Working directory: /home/andrew/Dev/campgrounds."

Apply its hand-back:
1. Drop candidates: `trips.campground_references(id)` must be [] (never drop a stayed-at entry without AWH). Insert `    ID: ("YYYY-MM-DD", "reason", "p3-NNN, read YYYY-MM-DD: evidence"),` lines at the end of DROPS in audit/verify/criteria_drops.py under a "# New Mexico phase 7" comment, `python3 -I audit/verify/criteria_drops.py --apply`, `mv audit/verify/results/<id>.json audit/verify/results/applied/`.
2. `python3 -I audit/verify/apply.py <kept ids> --apply` (writes groups + notes; NOT phones/websites/pins/waterfront; never overwrites manual/reported provenance).
3. `$S/post_p3-NNN.py` starting `exec(open("audit/verify/kit/post_head.py").read())`: ph/web (assert old value; multi-line websites joined with \n), pin (refetches elevation - sanity-check against NED), wf (refuses --AWH), direct `by[id]['waterfront_evidence']` appends for kept calls, `addnote` (strip ' --Claude', append, re-sign), policy_ref 'federal:usfs' where missing; `save()`. Check stored strings first. Run `python3 -I $S/post_p3-NNN.py p3-NNN`.
4. `timeout 500 ~/.virtualenvs/ekko/bin/python -m unittest tests.test_campground_schema tests.test_closures tests.test_season_filter tests.test_link_labels` -> OK.
5. Append waterfront_leads.md `- (p3-NNN, NM date) ...`, criteria_followups.md `- **p3-NNN (NM, date):** ...`, questions to asks.md; `cp $S/p3-NNN/NM_NOTES_p3-NNN.md audit/verify/kit/nm/`; add a line under "Batches applied"; new general lessons to lessons.txt.
6. `git add campgrounds.json campgrounds_audit.json audit/verify/criteria_drops.py audit/verify/removals.json audit/verify/results/applied audit/verify/criteria_followups.md audit/verify/waterfront_leads.md audit/verify/asks.md audit/verify/kit/nm` (never batches/*.json, gitignored), commit on master with the session trailers, `rm -rf $S/p3-NNN $S/p3-NNN_* $S/post_p3-NNN.py`. Push/deploy (`./deploy-to-pa.sh`) only when AWH asks.

## RESUME HERE

Next id 15850. NEXT: NM queue DONE (p3-757..778). u-14 (8094) DONE. NEXT: NM lead 1, then 2..19, one agent each.

Batches applied:
- p3-757 (2026-12-01, first NM batch): 9 applied, 2 drops (7975 Dog Canyon no agency camping area; 8144 Angel Peak 'daily visitors as availability allows' at $50); 7976 riverfront->riverview; pins 8131 (760 m)/7996 (960 m)/8008; phones 8002/8008/7976/7996/7955; websites 8021/8139; lead 1 Golden Eagle RV.
- p3-758 (2026-12-01): 9 applied, 2 drops (7981 El Aguaje 'small RVs under 20ft'; 8142 Mountain Valley Lodge Google 3.9/55); 8005 riverfront->creekside; 8028 temporarily closed to 2027-06-16; 7978 renamed Lower Ridge Road Electric Area; phones 8028/8005/8011/8013; websites 8141/8143 (dead) /8005; leads 2-3.
- p3-759 (2026-12-01): 10 applied, 1 drop (8153 Pinon Hills permanently closed); 8027 riverfront->creekside + temporarily closed (FR 284 washout); 8019 creekside->not waterfront; 8020 pin to overflow lot; phones 8017/8162/8018/8027/8010/8020; 8017 website; leads 4-5.
- p3-760 (2026-12-01): 11 applied, 0 drops; pins 7999 (695 m) / 7936 / 7992; phones 7961/7999/7992; 8069 renamed Boot Hill RV Park; 8093 creekside candidate held for AWH.
- p3-761 (2026-12-01): 9 applied, 2 drops (8004 Cimarron Valle Vidal mixed horse sites; 8101 Caballo Lake RV Park long-stay test 2); 7931 lakefront->lakeview; 7965 closure lapsed -> open; 8115 pin; phones 7931/7932/7946/8115; websites 8115 (edan.io out) / 7948; leads 6-8 (6 = Caballo Riverside split).
- p3-762 (2026-12-01): 11 applied, 0 drops; 7963 pin off the marina lot (840 m); 8073 Good Sam discounts by hand; phones 7994/8003/7970; 8003 rec.gov POI out; Elephant Butte lakeview candidates 7937/7953 held for AWH.
- p3-763 (2026-12-01): 11 applied, 0 drops; pins 7989 (568 m) / 8056 / 8009; phones 7993/8009/8059/7973/7968/7989; 8054 https; leads 9-10.
- p3-764 (2026-12-01): 10 applied, 1 drop (8111 Moonflower Meadow - no live presence, Google temporarily closed); 7941 Leasburg Dam reservation-only; 7959 Manzano Mtns season Apr 1 - Nov 30; phones 8053/7941/8065/7959/8000; 8120 pin.
- p3-765 (2026-12-01): 11 applied, 0 drops; 7980 Mora temporarily closed to summer 2027 + riverfront->creekside; 7988 pin; phones 7934/7980/8001/7988/8072; 8151 potable water false.
- p3-766 (2026-12-01): 11 applied, 0 drops (adults-only 8125/8092 kept as note lines); 8114 -> pond; 8006 riverview -> not waterfront; phones 8006/8125/8105; websites 8083/8092; lead 11 (Soda Pocket split).
- p3-767 (2026-12-01): 11 applied, 0 drops; 7954 riverview -> not waterfront; 8121 season fixed; 8066 discounts false (operator); phones 8135/8051; 8135 Facebook URL.
- p3-768 (2026-12-01): 10 applied, drop 8104 Cielo Vista (Google 3.7); 8089 hijacked website cleared; 7942 phone; 8133 good_sam; Bluewater Northpoint lakefront lead held.
- p3-769 (2026-12-01): 9 applied, drops 8157 (Google 3.8) + 8159 (long-stay); 8127 kept mostly-long-term; pins 7962 (2.2 km) + 8086; 7998 now FCFS; phone 7987; websites 8110/7998.
- p3-770 (2026-12-01): 10 applied, drop 8077 Isleta (Google 3.8); 8124 -> not waterfront; 8096 pin 420 m; phone 8124; websites 8161/8149; leads 12-13 (Heron Lake split).
- p3-771 (2026-12-01): 9 applied, drops 8099 Monte Verde ($60, price gate) + 8152 Lester Jackson Park (no agency names camping); 8103 riverfront->creekside + renamed Little Creel RV Park; 8014 McGaffey kept on 'less than 22 ft' with caveat; phones 7991/8014/7958/7956; lead 14 Sims Mesa.
- p3-772 (2026-12-01): 11 applied, 0 drops; 7974 riverview->not waterfront; 8145 riverfront->riverview; 7967 Rob Jaggers kept under Wildcat (corrals in the loop); phones 7967/7984; pin 7971; lead 15 Pine RV Park.
- p3-773 (2026-12-01): 9 applied, drops 8138 Taylor RV (long-stay test 2) + 8090 Turquoise Trail (Campspot $51 + fee); 7943 Juniper FCFS; pins 7943/7939; phones 7943/7939/8067; websites 8102/8106 removed, 8067 deep link; 7943 season ask; lead 16 Sumner East Side split.
- p3-774 (2026-12-01): 10 applied, 0 drops; 8094 Valley View unread (site 403) - RETRY as u- at the end of NM (still in batches/p3-774.json, so queue.py skips it); 7945 lakefront->lakeview; 7990 Gallo temporarily_closed (north road); pins 7945/8098; phones 7945/7960/7990; leads 17-18.
- p3-775 (2026-12-01): 11 applied, 0 drops; 7982 season -> not year-round (EMNRD closure list) + pin; 8029 max_rig 45 (rec.gov); pins 7983/8029/7982; phones 8022/7983/8015/8024/7982; websites 8015/7983.
- p3-776 (2026-12-01): 8 applied, drops 8038 Calaveras + 8045 Grapevine (ruling 4) + 8043 El Caso V (horse camp); 8046 riverfront->not waterfront; phones 8040/8041/8044/8046; lead 19 El Caso I-IV.
- p3-777 (2026-12-01): 10 applied, drop 7985 Mesa de Cuba (ruling 4); 13260 Hopewell Lake temporarily closed to 2027-08-16; 8030 McCrystal kept with horse-site caveat; 7986 Terrero inclusion_evidence corrected; pins 8030/8032/7986; phones 13260/8030/8031/8032.
- p3-778 (2026-12-01, LAST NM QUEUE BATCH): 3 applied, 0 drops; pin 8035; phones 8035/8036. NM QUEUE DONE. Remaining: 8094 Valley View retry (u-), then NM leads 1-19 (nm_leads.txt).
- u-14 (2026-12-01, retry): 8094 Valley View read from the repo's 2026-10-17 operator capture, applied, kept (mixed MH/RV caveat).

**SESSION STOP 2026-12-01 (AWH: "stop after the current batch")** - p3-771 was the last batch run; everything committed, pushed and deployed. Pick up with p3-772 (queue.py --batch p3-772 --state NM --limit 11; the recipe above). NM queue remaining: 69 of 234 (queue.py --report --state NM). Then NM leads 1-14 (nm_leads.txt), one agent each. Open asks for AWH are in audit/verify/asks.md (p3-766..771 lines; nothing blocking).
- NM lead 1 (2026-12-01): golden-eagle-rv-eagle-nest SKIPPED (price gate: $52.95 + tax, only nightly rate; no GS Park, no gateway; website now parked). Next id 15831.
- NM lead 2 (2026-12-01): duran-canyon-campground SKIPPED (FS 'Trailer mobility - under 16'', campground-specific). Next id 15831.
- NM lead 3 (2026-12-01): upper-la-junta-campground SKIPPED (FS 'Trailer mobility - under 16'', campground-specific). Next id 15831.
- NM lead 4 (2026-12-01): silver-campground-lincoln ADDED 15831 (rec.gov 10212175, $34, 30 sites, 30 ft; separate_from 8020/8002). Next id 15832.
- NM lead 5 (2026-12-01): saddle-campground-lincoln ADDED 15832 (rec.gov 10212165, $34, 16 sites, 30 ft). Next id 15833.
- NM lead 6 (2026-12-01): caballo-riverside ADDED 15833 (state, RA loops 43-63, 21 sites, $30-40, not waterfront - reversible; 7938 renamed .../Palomino and note trimmed). Next id 15834.
- NM lead 7 (2026-12-01): bottomless-lakes-lower-lakes ADDED 15834 (state, 10 FCFS sites, $15-20, no hookups; fit unconfirmed - call caveat; 7931 note trimmed). Next id 15835.
- NM lead 8 (2026-12-01): cimarron-canyon-tolby ADDED 15835 (state, 19 sites to 33 ft, $15-20, creekside on 003/005/008/011, half closed + water off during construction - caveat). 7965 set temporarily_closed (EMNRD board: Maverick to 2027-03-01, Ponderosa until construction ends; p3-761 had missed it). Next id 15836.
- NM lead 9 (2026-12-01): lavaland-rv-grants SKIPPED (Google 3.6/240; GS Park, $45-50). Next id 15836.
- NM lead 10 (2026-12-01): blue-spruce-rv-grants SKIPPED (Google 3.9/218, RV Life 3/73; GS Park, $38.50-43.50). Next id 15836.
- NM lead 11 (2026-12-01): sugarite-soda-pocket ADDED 15836 (state, 21 dry sites to 70 ft, $15-20, season 04-16..09-30). 7950 renamed (Lake Alice Campground), sites 14/40 ft, fees $25-35, temporarily_closed (restroom construction, no date). Next id 15837.
- NM lead 12 (2026-12-02): heron-lake-south-shore ADDED 3 (Island View, Salmon Run, Brushy Point; state, $15-20, May-Sep, lakefront at full pool; 7947 sites 192->98, note trimmed; Island View + Salmon Run share an entrance - merge is a reversible call). Next id 15840.
- NM lead 13 (2026-12-02): heron-lake-west-end ADDED 15840 La Laja (lakeview; one site on the water - reversible), 15841 Ponderosa (lakefront, May-Sep), 15842 Ridge Rock (lakefront, year-round); Piedra Cove skipped (1 site, 15 ft). 7947 renamed (Willow Creek and Blanco Campgrounds), 57 sites, season year-round with Blanco's closure noted. Next id 15843.
- NM lead 14 (2026-12-02): sims-mesa ADDED 15843 (state, 32 sites 20-50 ft, 30 A on 14, $15-30, year-round via Sims Main; NM 539 closure is the Pine-side road, not Sims' NM 527). Next id 15844.
- NM lead 15 (2026-12-02): pine-rv-park ADDED 15844 (private, Artesia, 75 pull-throughs, $48 overnight on an unlinked operator page - call caveat; separate_from 8146). Next id 15845.
- NM lead 16 (2026-12-02): sumner-lake-east-side ADDED 15845 (state, 10 sites W / W+E to 50 A, $20-35, Apr 1-Sep 30, not waterfront - reversible). 7949 renamed (Pecos/Mesquite), 23 sites, electric 30. New unvetted lead 20 (Shady Side / Raccoon below the dam) appended to nm_leads.txt. Next id 15846.
- NM lead 17 (2026-12-02): ute-lake-logan-park ADDED 15846 Eagle Point (5 dry sites, $15-20, lakeview from the bluff - reversible) + 15847 Logan Park (23 W+E sites, $30-35, year-round). 7940 sites 155->127, note/fees trimmed. RA was down for maintenance; site data from the 2026-10-12 repo capture. Next id 15848.
- NM lead 18 (2026-12-02): main-gate-park-los-alamos ADDED 15848 (local, 10 stalls, $10, Rec1, tight-fit caveat). Next id 15849.
- NM lead 19 (2026-12-02): el-caso-i-iv ADDED 15849 (federal, free, FCFS, 22 sites per 2025 FS page, no rig length - fit caveat; FS 'Horse/Pack animals are allowed at this site' with no horse facilities = Wildcat keep, same as Armijo Springs 8039 - reversible). Next id 15850.
- NM lead 20 (2026-12-02): sumner-lake-below-dam SKIPPED (only a 2012 EMNRD map names Shady Side/Raccoon; reversible by one park call, in asks.md). NM LEADS DONE. **NM COMPLETE 2026-12-02** (queue p3-757..778 + u-14 + leads 1-20; adds 15831-15849). Next id 15850.
