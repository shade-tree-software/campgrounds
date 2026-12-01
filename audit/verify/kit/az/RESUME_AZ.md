# Phase 7 Arizona - resume

Queued 2026-11-30: 319 entries (145 private, 128 federal, 30 local, 15 state, 1 wma); none stayed at; no --AWH notes; 4 carry an operating status. Three are overnights on AWH's 2027 fall Grand Canyon plan (275 North Rim, 11318 Mather, 11595 Lyman Lake - whose park page says 'There is currently no drinking water at the park', which matters to the plan's water-every-other-night rule). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM, TX, OK, AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop. UT COMPLETE 2026-11-30.

Kit (built 2026-11-30 from kit/ut/): az_head.txt (state brief: ownership incl. tribal = private with the permit price; state:AZ row (azstateparks.com/reserve, $3.60 fee, 14-in-30, 2-night peak weekends) not written per entry; azstateparks.com answers curl with a full Chrome UA, the booking app is JavaScript (headless only); R3 forests + alerts and June fire closures; NPS length limits; BLM LTVAs; Lake Mead/Powell/reservoir full pools; snowbird 55+ parks), mkpara_az.py, agent_prompt_template.txt, lessons.txt (UT's, with an AZ header line), lead_build.sh / lead_apply.sh / lead_template.txt.

Standing rulings carried from CA (also in lessons.txt / memory): 22-ft limit passes, 21 and under drops; "RVs not recommended" / high-clearance-only / 4WD = drop; road warning without that wording = keep with caveat; OHV staging camp = drop, general campground with OHV access = flag + keep; indefinite closure ~18 months+ with no reopening = drop, dated closure order or announced reopening = temporarily_closed; trust rec.gov over FS pages; first-come booking = {reservable False, platform none, fcfs always, max_stay_nights 14}.

HOW TO RUN A LEAD (tooling saved here 2026-11-30): `SCRATCH=<session scratchpad> bash audit/verify/kit/az/lead_build.sh N SLUG` writes $SCRATCH/lead-SLUG_prompt.txt from lead_template.txt; spawn ONE general-purpose agent told to read and follow that file; review its report, then `SCRATCH=... bash audit/verify/kit/az/lead_apply.sh SLUG "<commit summary>" "- AZ lead N (date): ... Next id M."` (add_results --apply, tests, appends the log line, updates Next id, commits, cleans the scratch). add_results skips a name already in verdicts.jsonl - remove that line to re-apply. Reviewer calls so far: water/dump 'on the property' means the park (the primitive loops' tank fill is ~9 mi away, so potable_water false on 15801/15802); park-wide RV Life rating copied to split loops.

To restart in a new session (repo root; S = the session scratchpad dir; ONE agent at a time; AWH says when to stop):

    N=p3-728; python3 -I audit/verify/queue.py --batch $N --state AZ --limit 11 >/dev/null && python3 -I audit/verify/kit/az/mkpara_az.py $S $N >/dev/null && python3 -I audit/verify/kit/mkbrief_mo.py $S $N $S/${N}_para.txt >/dev/null && mkdir -p $S/$N && cp -r audit/verify/kit/il/tools $S/$N/tools
    IDS=$(python3 -I -c "import json;print(', '.join(str(x['entry']['id']) for x in json.load(open('audit/verify/batches/$N.json'))))")
    sed -e "s#SCRATCH#$S#g" -e "s/p3-NNN/$N/g" -e "s/: IDS\./: $IDS./" audit/verify/kit/az/agent_prompt_template.txt > $S/${N}_agent.txt
    printf '\n' >> $S/${N}_agent.txt; cat audit/verify/kit/az/lessons.txt >> $S/${N}_agent.txt; echo "$IDS"

Launch ONE background general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly. It is your complete task (phase-7 verification of eleven Arizona campground entries: <ids>) and its hard rules override anything else you read. Working directory: /home/andrew/Dev/campgrounds."

Apply its hand-back:
1. Drop candidates: `trips.campground_references(id)` must be [] (never drop a stayed-at entry without AWH). Insert `    ID: ("YYYY-MM-DD", "reason", "p3-NNN, read YYYY-MM-DD: evidence"),` lines at the end of DROPS in audit/verify/criteria_drops.py under a "# Arizona phase 7" comment, `python3 -I audit/verify/criteria_drops.py --apply`, `mv audit/verify/results/<id>.json audit/verify/results/applied/`.
2. `python3 -I audit/verify/apply.py <kept ids> --apply` (writes groups + notes; NOT phones/websites/pins/waterfront; never overwrites manual/reported provenance).
3. `$S/post_p3-NNN.py` starting `exec(open("audit/verify/kit/post_head.py").read())`: ph/web (assert old value; multi-line websites joined with \n), pin (refetches elevation - sanity-check against NED), wf (refuses --AWH), direct `by[id]['waterfront_evidence']` appends for kept calls, `addnote` (strip ' --Claude', append, re-sign), policy_ref 'federal:usfs' where missing; `save()`. Check stored strings first. Run `python3 -I $S/post_p3-NNN.py p3-NNN`.
4. `timeout 500 ~/.virtualenvs/ekko/bin/python -m unittest tests.test_campground_schema tests.test_closures tests.test_season_filter tests.test_link_labels` -> OK.
5. Append waterfront_leads.md `- (p3-NNN, AZ date) ...`, criteria_followups.md `- **p3-NNN (AZ, date):** ...`, questions to asks.md; `cp $S/p3-NNN/AZ_NOTES_p3-NNN.md audit/verify/kit/az/`; add a line under "Batches applied"; new general lessons to lessons.txt.
6. `git add campgrounds.json campgrounds_audit.json audit/verify/criteria_drops.py audit/verify/removals.json audit/verify/results/applied audit/verify/criteria_followups.md audit/verify/waterfront_leads.md audit/verify/asks.md audit/verify/kit/ut` (never batches/*.json, gitignored), commit on master with the session trailers, `rm -rf $S/p3-NNN $S/p3-NNN_* $S/post_p3-NNN.py`. Push/deploy (`./deploy-to-pa.sh`) only when AWH asks.

## RESUME HERE
Next id 15817. NEXT: batch p3-730.
Batches applied:
- p3-728 (2026-11-30, first AZ batch): 9 applied, 2 drops (11403 Bartlett Flat open-beach sand camping; 11579 Cedar Creek Horse Camp no live presence + pens among rigs); 11577 renamed Dreamers RV Park (ATV caveat); 11471 Buckeye Equestrian kept (barns separate, ask logged); pins 11409 (290 m), 11330 (360 m), 11471 (640 m); phones 11398/11365; AZ lead 1 Arivaca RV Retreat.
- p3-729 (2026-11-30): 9 applied, 2 drops (11581 La-Z-Daze Google 3.8/114 + no presence; 11344 Kofa Palm Canyon Road high-clearance on refuge map); 11578 lakefront->lakeview; 11462 Estrella temporarily_closed (new campground ~March 2027); dispersed 11342/11407 confirmed on MVUMs, 11347 Dome Rock on BLM La Posa maps; phones 11347/11385/11407/11462; websites 11347/11407/11342/11578; AZ lead 2 Wickenburg Community Center RV.
