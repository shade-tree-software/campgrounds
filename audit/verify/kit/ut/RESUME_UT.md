# Phase 7 Utah - resume

Queued 2026-11-29: 340 entries (240 federal, 46 private, 45 state, 9 local); none stayed at; no --AWH notes; none temporarily_closed. Order and go-ahead (AWH 2026-11-29): after CA, UT, AZ, NM, TX, OK, AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop.

Kit (built 2026-11-29 from kit/ca/): ut_head.txt (state brief: ownership incl. NPS concessions = federal; state:UT row (ReserveAmerica, $8 fee, 14-in-30) not written per entry; stateparks.utah.gov needs a full Chrome UA; utahstateparks.reserveamerica.com campsiteSearch/Details answer curl with cookies; R4 forests + alerts; NPS length limits; Moab BLM; road-wording rule; St George 55+/snowbird parks; reservoir full-pool levels; Great Salt Lake recession; Green/Colorado/San Juan vs creekside streams), mkpara_ut.py, agent_prompt_template.txt (CA template with Utah links, no coastal values, gateways.py path fixed), lessons.txt (CA lessons carried + the UT kit-build line; keep current).

Standing rulings carried from CA (also in lessons.txt / memory): 22-ft limit passes, 21 and under drops; "RVs not recommended" / high-clearance-only / 4WD = drop; road warning without that wording = keep with caveat; OHV staging camp = drop, general campground with OHV access = flag + keep; indefinite closure ~18 months+ with no reopening = drop, dated closure order or announced reopening = temporarily_closed; trust rec.gov over FS pages; first-come booking = {reservable False, platform none, fcfs always, max_stay_nights 14}.

## RESUME HERE

STARTED 2026-11-29 (CA complete, pushed + deployed). Next id 15799. QUEUE COMPLETE 2026-11-30 (p3-697..727). LEADS STAGE: (CA lead 2 Big River added as 15797 2026-11-30), then UT leads 1-21 of audit/verify/leads/ut_leads.txt, one agent at a time (prompt = scratchpad ut_lead_template.txt with {NUM}/{SLUG}; apply with add_results.py --apply). Lead 21 Bear River: resolve against 10058 East Fork Bear River first. Then AZ.

To restart in a new session (repo root; S = the session scratchpad dir; ONE agent at a time; AWH says when to stop):

    N=p3-697; python3 -I audit/verify/queue.py --batch $N --state UT --limit 11 >/dev/null && python3 -I audit/verify/kit/ut/mkpara_ut.py $S $N >/dev/null && python3 -I audit/verify/kit/mkbrief_mo.py $S $N $S/${N}_para.txt >/dev/null && mkdir -p $S/$N && cp -r audit/verify/kit/il/tools $S/$N/tools
    IDS=$(python3 -I -c "import json;print(', '.join(str(x['entry']['id']) for x in json.load(open('audit/verify/batches/$N.json'))))")
    sed -e "s#SCRATCH#$S#g" -e "s/p3-NNN/$N/g" -e "s/: IDS\./: $IDS./" audit/verify/kit/ut/agent_prompt_template.txt > $S/${N}_agent.txt
    printf '\n' >> $S/${N}_agent.txt; cat audit/verify/kit/ut/lessons.txt >> $S/${N}_agent.txt; echo "$IDS"

Launch ONE background general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly. It is your complete task (phase-7 verification of eleven Utah campground entries: <ids>) and its hard rules override anything else you read. Working directory: /home/andrew/Dev/campgrounds."

Apply its hand-back:
1. Drop candidates: `trips.campground_references(id)` must be [] (never drop a stayed-at entry without AWH). Insert `    ID: ("YYYY-MM-DD", "reason", "p3-NNN, read YYYY-MM-DD: evidence"),` lines at the end of DROPS in audit/verify/criteria_drops.py under a "# Utah phase 7" comment, `python3 -I audit/verify/criteria_drops.py --apply`, `mv audit/verify/results/<id>.json audit/verify/results/applied/`.
2. `python3 -I audit/verify/apply.py <kept ids> --apply` (writes groups + notes; NOT phones/websites/pins/waterfront; never overwrites manual/reported provenance).
3. `$S/post_p3-NNN.py` starting `exec(open("audit/verify/kit/post_head.py").read())`: ph/web (assert old value; multi-line websites joined with \n), pin (refetches elevation - sanity-check against NED), wf (refuses --AWH), direct `by[id]['waterfront_evidence']` appends for kept calls, `addnote` (strip ' --Claude', append, re-sign), policy_ref 'federal:usfs' where missing; `save()`. Check stored strings first. Run `python3 -I $S/post_p3-NNN.py p3-NNN`.
4. `timeout 500 python3 -m unittest tests.test_campground_schema tests.test_closures tests.test_season_filter tests.test_link_labels` -> OK.
5. Append waterfront_leads.md `- (p3-NNN, UT date) ...`, criteria_followups.md `- **p3-NNN (UT, date):** ...`, questions to asks.md; `cp $S/p3-NNN/UT_NOTES_p3-NNN.md audit/verify/kit/ut/`; add a line under "Batches applied"; new general lessons to lessons.txt.
6. `git add campgrounds.json campgrounds_audit.json audit/verify/criteria_drops.py audit/verify/removals.json audit/verify/results/applied audit/verify/criteria_followups.md audit/verify/waterfront_leads.md audit/verify/asks.md audit/verify/kit/ut` (never batches/*.json, gitignored), commit on master with the session trailers, `rm -rf $S/p3-NNN $S/p3-NNN_* $S/post_p3-NNN.py`. Push/deploy (`./deploy-to-pa.sh`) only when AWH asks.

Batches applied:
- p3-697 (2026-11-29, first UT batch): 10 applied, 1 drop (10187 Cloudy Owl Farm, Harvest Hosts membership only, no public rate); 9904 Calf Creek creekside->not; 10134 Bear Lake South Eden lakefront kept, low $25; 10103 Wingate low $50, fcfs after_cutoff; 9949 Devils Garden fcfs cleared (seasonal reservable/FCFS in booking.note); pins 9949 (480 m), 10103 (530 m), 9904 (250 m); phones 9923/9904/9929; websites 9949 (camping.htm), 9923 (BLM decision), 9946 (discovermoab removed). Kit corrected: stateparks.utah.gov = Wayback only, RA campsitePaging.do, host units, BLM timeouts, FS off-season banner.
- p3-698 (2026-11-29): 10 applied, 1 drop (10175 Monroe Canyon RV Park, private ATV base); 10189 lakefront->lakeview, 10186 riverview->creekside + renamed Over The Hill RV Park; phones 10186/10010/9890/10031; 9890 Kings Creek booking -> rec.gov (22 of 36 sold); lead 1 Kodachrome Arch (split from 10100) in leads/ut_leads.txt.
- p3-699 (2026-11-29): 11 applied, 0 drops; 9882 Pine Valley temporarily_closed (Forsyth Fire); 10078 riverview->not, 9879 creekside->not; 10183 renamed Strawberry Pinnacles Resort (site+phone); 9911 Needles website camp-need.htm + phone; phones 9882/9879; 9891 Pyramid Ridge count 14->24.
- p3-700 (2026-11-29): 9 applied, 2 drops (9873 Stateline 4WD/AWD recommended; 10084 Spring tent-only on rec.gov); waterfront 10028 + 10184 -> lakeview, 274 riverfront -> creekside; phones 9982/10148/10016/9924/9897; 9897 website.
- p3-701 (2026-11-30): 11 applied, 0 drops; 10127 horse-site caveat added by me; 9926 renamed; 10133 pin 590 m; phones 10128/10127/9881/9914/10163; Bear Lake/Antelope Island fees corrected; asks.md ATV consistency (Monroe Canyon dropped vs Ballard kept). Agent ran one read-only git status (rule breach, harmless).
- p3-702 (2026-11-30): 9 applied, 2 drops (9872 Black Rock Road, 14685 Beaver Canyon); 9944 renamed + riverview; phones 10082/10118/10161; UT lead 2 Upper Big Bend.
- p3-703 (2026-11-30): 11 applied, 0 drops; 9898 reopened; 10116 -> lakeview; 10101 pin 330 m; phones 10126/10159; 10159 FS website + policy_ref; UT leads 3-5 (Starvation Beach/Indian Bay/Rabbit Gulch West).
- p3-704 (2026-11-30): 11 applied, 0 drops; 9997 -> riverview; pins 9993 (350 m), 10070 (380 m); phones 9952/10041/10001; 10149 long-stay caveat added by me.
- p3-705 (2026-11-30): 10 applied, 1 drop (10160 Red Ledge); 10110 + 10155 raised to views; pin 10138 (2.3 km); phones 10138/10034/9894/9895/10124; websites 10155 (rec.gov individual listing), 10138 (Rec1); UT leads 6-11 (Sand Hollow x2, Rockport splits x4).
- p3-706 (2026-11-30): 10 applied, 1 drop (10173 South Forty, ATV base); 9990 -> lakeview, 10139 -> not; pins 9877/10139/10107; phones 9912/9945/10120/9893/10107; 9945 renamed + websites; UT lead 12 Fossil Flats.
- p3-707 (2026-11-30): 10 applied, 1 drop (10180 Carter's, full-timers/no price); pins 10165 (1.68 km), 9985 (~300 m); phones 9880/10121/9947; no waterfront changes; UT lead 13 Soldier Hollow; lessons line p3-705..707 added.
- p3-708 (2026-11-30): 8 applied, 3 drops (9942 Drinks Canyon 18 ft, 10151 East Zion RV Park, 9896 Haycock Ranch Road); 3 Moab BLM river camps -> riverview; phones 10125/9915; website 9940; UT lead 14 Big Rock; ask: Crazy Horse children wording.
- p3-709 (2026-11-30): 11 applied, 0 drops; 10064 -> lakeview, 9999 -> creekside; pins 10132/9958/10064; phones 9876/9958/10154; website 10154.
- p3-710 (2026-11-30): 10 applied, 1 drop (10172 Rocky Ridge, ATV base); pin 9900; phones 9900/9874/9936; website 9936 (county page); no waterfront changes; UT lead 15 Sand Flats Echo/Juniper.
- p3-711 (2026-11-30): 9 applied, 2 drops (15514 KOA Google 3.7, 9878 Twin Hollows Ivanpah); pin 10026; phone 10164; websites 10170 (county page), 10192 (RoverPass booking); no waterfront changes.
- p3-712 (2026-11-30): 10 applied, 1 drop (9979 Sheep Creek, Ivanpah); 9934 -> riverview + pin; pin 10130; phones 10131/10130/10122; website 10142 (ActivityReg).
- p3-713 (2026-11-30): 11 applied, 0 drops; 9970 -> lakefront; pin 10123 (~180 m); phones 9975/9935/10143/9970/10123.
- p3-714 (2026-11-30): 10 applied, 1 drop (9875 Mexican Hat Rock); 10137 renamed Kolob Campground + website/phone; 9959/10085 -> not waterfront; phones 10017/9959/10085; websites 9972/9887; UT lead 16 Kolob Reservoir (WCWCD).
- p3-715 (2026-11-30): 11 applied, 0 drops (9991 Balsam kept on site 001 with caveat); 9916 closed to fall 2028 (SR-153); 4 waterfront downgrades; pin 10076; 6 phones.
- p3-716 (2026-11-30): 9 applied, 2 drops (10071 Bountiful Peak tent-only, 10009 Bridge 15 ft); 9976 Blackhawk closed to 2027-07-15 (ask: group/equestrian only); 10035 lakefront + pin; 10075/10086 creekside; websites 9976/13703/9956; phones 9956/10047/10035; 13703 policy_ref.
- p3-717 (2026-11-30): 11 applied, 0 drops; 10066 pond, 10058 creekside, 10043 not; 5 phones, 1 website. 10071 Bountiful Peak restored per AWH (tent-only = boilerplate when the agency gives a trailer length; keep with a fit caveat).
- 9976 Blackhawk dropped per AWH 2026-11-30 (group + equestrian only).
- Default rulings 2026-11-30: restored 10175/10173/10172 (ATV caveat); caveats + call lines on 9991/10058/10071 and CA 15782/15780/15781/11614; 10147 Crazy Horse. Big River lead pending.
- p3-718 (2026-11-30): 10 applied, 1 drop (9974 Fish Creek, horses on every site); 10088 temporarily closed (reconstruction); pins 9966/10050/9950; phones 9955/9966/9950/9968/9939; 9937 group-site link removed.
- p3-719 (2026-11-30): 10 applied, 1 drop (9943 Hal Canyon, BLM: not RV accessible); 9918 Kents Lake temporarily closed (SR-153); 13224 -> creekside, 9917 -> lakeview; pin 9965; phones 10006/13224/9918/9917/9965/9884; 10055 website; 9992 renamed (Kyhv Peak Road); UT leads 17-18 (Bridge Hollow, Rock Cliff).
- p3-720 (2026-11-30): 10 applied, 1 drop (10004 Lower Narrows, tent-only); 9919/9920 closed to fall 2028 (SR-153); 9933 Mackinaw closed, no date (ask); 9919 -> riverview, 9920 -> pond, 9910/10077/13291 -> not; pin 10000; phones 10036/9919/9920/9910/9933.
- p3-721 (2026-11-30): 11 applied, 0 drops; 9921 closed to fall 2028 (SR-153); 10002 -> not waterfront; booking fixes 9957/10002/13225; phones 9930/9957/14689/10002; 14689 website; 13225 policy_ref; UT lead 19 (Lakeview, Fish Lake).
- p3-722 (2026-11-30): 11 applied, 0 drops; 13227 kept on rec.gov 35-ft spurs vs FS 20-ft line (caveat); 10033 -> lakefront, 10037 -> not, 9960 -> riverview; pins 10033/10037; phones 10033/9960/10037/9964/9941; 13227 policy_ref.
- p3-723 (2026-11-30): 11 applied, 0 drops; 13707 Red Banks kept (uniform rec.gov 20-ft read as placeholder; ask); 9961 -> pond, 10089/14692 -> creekside, 10083 -> not; pins 9909/9961; 7 phones; websites 14707/14692/13707.
- p3-724 (2026-11-30): 10 applied, drop 14690 Starlight (no motorhomes); 10014 closed to 2027-12-30 + not waterfront; 9953 4WD caveat North/Equestrian only; 5 phones.
- p3-725 (2026-11-30): 11 applied, 0 drops; 10049 Stillwater -> creekside; phones 10049/10040/10013/13702/10020/9888; 9977 Tinney Flat kept with a Santaquin Canyon road caveat; UT leads 20-21 (Hayden Fork, Bear River) + 10058 possible mis-pin.
- p3-726 (2026-11-30): 11 applied, 0 drops; 10144 Weber Memorial -> creekside; phones 10032/9954; kept with caveats 10024 Uinta Canyon (archived FS 22-ft max, gone from the current page) and 10003 Upper Narrows (South Willow trailer wording; now first-come only).
- p3-727 (2026-11-30): 10 applied, 0 drops; 10008 Yellowstone -> riverview, 13598 Willow Park -> riverview + renamed (Lehi); 10025 Yellow Pine first-come only; phones 13598/9901/10007/10008; 13231 FS website + policy_ref. UT QUEUE COMPLETE.
- UT lead 1 (2026-11-30): kodachrome-arch ADDED as 15798 (13 water/electric RA sites A40-A52, $45, split from 10100 under ruling 3; season conflict caveated, call the park); Bryce View loop (20 ft) not added. Next id 15799.
