# Phase 7 Texas - resume

Queued 2026-12-02: 906 entries (549 private, 160 local, 104 federal, 93 state). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM (COMPLETE 2026-12-02), TX, OK, AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop.

Kit (built 2026-12-02 from kit/nm/): tx_head.txt (state brief: TPWD park pages by curl, the reservation system's maintenance page with Wayback / repo-cache fallback, USACE via rec.gov + per-site points, NPS length limits, LCRA/river authorities = state (TX sweep rule; water/navigation districts = local), military FamCamps, gateways = DFW/Houston/San Antonio/Austin metros + Big Bend/Guadalupe Mtns, Winter Texan and workforce parks, Gulf coastal values + open-beach-sand drop, fluctuating reservoirs, Hill Country rivers mostly creekside), mkpara_tx.py, agent_prompt_template.txt, lessons.txt (NM's + an NM-rulings line), lead_build.sh / lead_apply.sh / lead_template.txt, leads in audit/verify/leads/tx_leads.txt. lead_apply.sh adds a Claude-Session trailer when CLAUDE_SESSION_URL is set. Split leads: the agent writes one result file per campground (SLUG.json + SLUG-<name>.json; git add the extras yourself) and reports the parent's exact edits; apply those before lead_apply.

To restart in a new session (repo root; S = the session scratchpad dir; ONE agent at a time; AWH says when to stop):

    N=p3-779; python3 -I audit/verify/queue.py --batch $N --state TX --limit 11 >/dev/null && python3 -I audit/verify/kit/tx/mkpara_tx.py $S $N >/dev/null && python3 -I audit/verify/kit/mkbrief_mo.py $S $N $S/${N}_para.txt >/dev/null && mkdir -p $S/$N && cp -r audit/verify/kit/il/tools $S/$N/tools
    IDS=$(python3 -I -c "import json;print(', '.join(str(x['entry']['id']) for x in json.load(open('audit/verify/batches/$N.json'))))")
    sed -e "s#SCRATCH#$S#g" -e "s/p3-NNN/$N/g" -e "s/: IDS\./: $IDS./" audit/verify/kit/tx/agent_prompt_template.txt > $S/${N}_agent.txt
    printf '\n' >> $S/${N}_agent.txt; cat audit/verify/kit/tx/lessons.txt >> $S/${N}_agent.txt; echo "$IDS"

Launch ONE background general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly. It is your complete task (phase-7 verification of eleven Texas campground entries: <ids>) and its hard rules override anything else you read. Working directory: /home/andrew/Dev/campgrounds."

Apply its hand-back:
1. Drop candidates: `trips.campground_references(id)` must be [] (never drop a stayed-at entry without AWH). Insert `    ID: ("YYYY-MM-DD", "reason", "p3-NNN, read YYYY-MM-DD: evidence"),` lines at the end of DROPS in audit/verify/criteria_drops.py under a "# Texas phase 7" comment, `python3 -I audit/verify/criteria_drops.py --apply`, `mv audit/verify/results/<id>.json audit/verify/results/applied/`.
2. `python3 -I audit/verify/apply.py <kept ids> --apply` (writes groups + notes; NOT phones/websites/pins/waterfront; never overwrites manual/reported provenance).
3. `$S/post_p3-NNN.py` starting `exec(open("audit/verify/kit/post_head.py").read())`: ph/web (assert old value; multi-line websites joined with \n), pin (refetches elevation - sanity-check against NED), wf (refuses --AWH), direct `by[id]['waterfront_evidence']` appends for kept calls, `addnote` (strip ' --Claude', append, re-sign), policy_ref 'federal:usfs' where missing; `save()`. Check stored strings first. Run `python3 -I $S/post_p3-NNN.py p3-NNN`.
4. `timeout 500 ~/.virtualenvs/ekko/bin/python -m unittest tests.test_campground_schema tests.test_closures tests.test_season_filter tests.test_link_labels` -> OK.
5. Append waterfront_leads.md `- (p3-NNN, TX date) ...`, criteria_followups.md `- **p3-NNN (TX, date):** ...`, questions to asks.md; `cp $S/p3-NNN/TX_NOTES_p3-NNN.md audit/verify/kit/tx/`; add a line under "Batches applied"; new general lessons to lessons.txt.
6. `git add campgrounds.json campgrounds_audit.json audit/verify/criteria_drops.py audit/verify/removals.json audit/verify/results/applied audit/verify/criteria_followups.md audit/verify/waterfront_leads.md audit/verify/asks.md audit/verify/kit/nm` (never batches/*.json, gitignored), commit on master with the session trailers, `rm -rf $S/p3-NNN $S/p3-NNN_* $S/post_p3-NNN.py`. Push/deploy (`./deploy-to-pa.sh`) only when AWH asks.

## RESUME HERE

Next id 15886. NEXT: TX lead 1.

**TX QUEUE COMPLETE 2026-12-03** (p3-779..p3-861 applied; queue.py --state TX reports 0). NOW: TX leads 1-41 in audit/verify/leads/tx_leads.txt, in order, ONE agent at a time: `SCRATCH=$S audit/verify/kit/tx/lead_build.sh N SLUG`, spawn one general-purpose agent to read and follow $S/lead-SLUG_prompt.txt, review its report (split leads: apply the parent's edits first, git add extra result files), then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/tx/lead_apply.sh SLUG "<commit summary>" "- TX lead N (date): ... Next id M."`. Leads done are logged at the bottom of this file. Then OK, AR, then every remaining state (standing go-ahead). Open ask for AWH in asks.md: the five LCRA tent-only drops.

**Quickest restart** (the two scripts wrap the recipe below; S = the new session's scratchpad):

    SCRATCH=$S audit/verify/kit/tx/build_batch.sh p3-838        # prints the 11 ids, writes $S/p3-838_agent.txt
    # launch ONE background general-purpose agent with the prompt in "Launch ONE" below, plus:
    #   "Touch only your own entries' result files, and use the headless-browser lock as your brief says. Run the apply.py dry run
    #    as a command on its own (not chained with other commands). Don't run trips.py or other app modules except the
    #    trips.campground_references check your brief names. Don't import repo modules from the repo tree in a way that writes
    #    files there (copy helpers to your scratch folder first)."
    # apply per steps 1-3 and 5 below (drops, apply.py, $S/post_p3-838.py, logs), then:
    SCRATCH=$S CLAUDE_SESSION_URL=<session url> audit/verify/kit/tx/commit_batch.sh p3-838 "resume line" "commit subject"

commit_batch.sh runs the tests, copies the verifier's TX_NOTES, appends the line below, bumps NEXT, commits explicit paths and cleans scratch. Post-script gotcha: pin()/ph()/web() assert the exact stored string (e.g. '34.54580,-101.45510', not '34.5458,...'), so print stored values first.

Rulings used this stretch (all in memory / the curation doc): Mountain View test-4 exception (marketed overnight stop + ~4.3+ on a few hundred reviews keeps a park under 1 in 10 nightly, with the caveat); on-the-fence mostly-long-term = drop; Google under 4.0 with 25+ reviews = automatic private drop; borderline price/quality = drop unless Google ~4.7+; a pond needs named sites; an operator-posted Good Sam member discount passes the price gate but does NOT set discounts.good_sam (that is the directory's Good Sam Park flag).
Open for AWH (in criteria_followups.md, not asks): 7520 Fort Clark Springs ($50 + its own 3% booking fee), 7543 Great Escapes El Paso (thin Mountain View exception), 7617 Lakepoint (full-timer community, nights on RoverPass), 7452 Coastal Oaks (AWH's 10-14 keep re-flagged), 7864 Trails at Lavender Road ($25 per-stay cleaning fee). Closures to set when they start: 7076 Pedernales Falls (2027-03-01), 7083 Seminole Canyon (2027-04-01), 7085 South Llano River (Apr-May 2027).

Batches applied:
- p3-779 (2026-12-02): 10 applied, drop 7349 920 RV Park (monthly only); 7369 pond->not waterfront; pin 7201; phone 7358; websites 7366/7345.
- p3-780 (2026-12-02): 8 applied, drops 7372 Azle (Google 3.8) + 7388 Be Blessed (borderline + 3.6) + 7406 Bluff Creek (bike-ranch passes $70); 7013 riverview; 7099 coastal shore; phones 7099/7013; websites 7013/14783.
- p3-781 (2026-12-02): 8 applied, drops 14743 Breeze Lake (55+ home community) + 7420 Buffalo Grass + 7443 Cedar Bliss (presence); 7428 pond->not waterfront; renames 7440 Fox Hollow, 7206 Coke County RV Park; phones 7421/7206; website 7440.
- p3-782 (2026-12-02): 7 applied, drops 7216 Claiborne West (ruling 4) + 7449 West Fork + 7453 Coastal Palms (monthly) + 7477 Crimson Oaks; 7716 coastal shore; pin 7456; template coastal line fixed.
- p3-783 (2026-12-02): 8 applied, drops 7487 Dee's (presence) + 7227 Faunt Le Roy (flood closure) + 7524 Fork in the Road (long-stay); pins 7494/7496; phones 7121/7225; websites 7494/7496/7125; rename Florey Park.
- p3-784 (2026-12-02): 8 applied, drops 7232 Goliad golf-club RV + 7544 Guinea Run (presence) + 7568 Hillside RV (long-stay); 14755 pond confirmed; phone 7533; website 7241; leads 1-2.
- p3-785 (2026-12-02): 7 applied, drops 7594 July's (presence) + 7595 Juniper Ridge (test 4) + 7598 Kenedy (monthly) + 7600 Kountry Ranch (Google 3.9); Kickapoo $25 base + pin; phone 7049; website 7592.
- p3-786 (2026-12-02): 9 applied, drops 7602 L&J (presence) + 7608 Lake Falling Star (price); 7631 pond->not; 7610 ->lakeview; pin 7051; phones 7258/7265/7137; websites 7265/7607.
- p3-787 (2026-12-02): 10 applied, drop 7622 Lazy Bottom (presence); 7623 bayfront->pond; 7274 lakeview->not; 7141 lakefront re-evidenced + pin; pin 7274; phones x5; websites 7663/7628; rename 7270; lead 3.
- p3-788 (2026-12-02): 6 applied, drops 14749 Mesquite RV + 7679 Oakridge (long-stay) + 7282 Muleshoe Bend (tent-only) + 7680 Oasis + 7688 Outback (Google 3.9); 7664 lakefront->lakeview; pin 7071.
- p3-789 (2026-12-02): 10 applied, drop 7722 Quail Crossing (monthly); 7157 lakeview->lakefront; pins 7157/7080; phones 7157/7080; website 7692; lead 4 (Isle du Bois split).
- p3-790 (2026-12-02): 8 applied, drops 7751 Rockport Oaks + 7775 Sandy Pines (long-stay) + 7762 Rusty Armadillo (presence); 7299/7752 ->not waterfront; 7776 ->bayview; pin 7298; phone 7299; website 7752; leads 5-6.
- p3-791 (2026-12-02): 8 applied, drops 7789 Shady Oaks + 7805 Serenity Hills + 7818 Spanish Dagger; rename 7798 Silver Oaks RV Park; phones 7798/7314; websites 7792/7314.
- p3-793 (2026-12-02): 6 applied, drops 7883 Turtle Creek + 7894 Vibe + 14748 Val's (long-stay) + 7865 The Two (price/iffy) + 7890 Unk's Lake (no camping); 7896 ->lakeview + rename; pin 7321; phones 7321/7896.
- p3-792 (2026-12-02): 10 applied, drop 7858 Oak Mott (presence); pins 7851/7857 + evidence re-read; phones 7825/7316/7857; website 7857; leads 7-8.
- p3-794 (2026-12-02): 10 applied, drop 7337 Winkler County Park (ruling 4); 7189 ->lakeview; pins 7903/7922; phones x4; website 7904; 7343 ownership ->local; lead 9.
- p3-796 (2026-12-02): 11 applied, no drops; 7364 pond->not; pins 7093/7010; websites 7093/7096/7377; 7199 ->private; lead 10 (Atlanta SP split).
- p3-795 (2026-12-02): 10 applied, drop 7352 ABC RV (presence); pins 7092/7091; phones x6; websites 7197/7357.
- p3-797 (2026-12-02): 9 applied, drops 7015 Bolivar Flats (beach sand) + 7393 Bennett's (price); 7400 ->lakeview; pin 7016; phones x3; websites 7400/7409; rename Shiner Boggy Creek; river-authority ownership fix (7343 back to state).
- p3-798 (2026-12-02): 11 applied, no drops; 7104 ->lakeview, 15503 pond->not, 7107 ->lakeview; pins 7017/7104/7019; phones 7104/7105; website 7022.
- p3-800 (2026-12-02): 9 applied, drops 7454 Coffee Creek (price) + 7457 Columbus RV (long-stay/no restrooms); pins x4; phones x4; websites 7451/7217; Cooper State Park renames.
- p3-801 (2026-12-02): 9 applied, drops 7481 Cut N Shoot (Google 3.8) + 7220 Cross S (long-term/iffy); pin 7498 (6.2 km); websites 7476/7479; rename 7478.
- p3-799 (2026-12-02): 11 applied, no drops; 7109/7112/7116 lakefront->lakeview; pins x4; phones 7109/7211; websites 7111/7116/7025.
- p3-802 (2026-12-02): 10 applied, drop 7501 Eagle Nest Hidden Lake (long-term, no rate); pins 7032/7224/7504; phone 7224; websites 7493/7222; rename 7504. Parallel exception ended (AWH): finishing p3-803..805, then one at a time.
- p3-804 (2026-12-02): 10 applied, drop 7532 Frontier RV (no presence); pins 7042/7039/7040; phone 7526; RA root links trimmed 7040-7042; rename 7041; split leads 11-12 (Galveston Island, Goose Island).
- p3-805 (2026-12-02): 9 applied, drops 7551 Harlowe's (Google 3.9) + 7555 Hawleywood (workforce, no rate); pins 7044/7235/7237; phones x3; websites x5; lead 13.
- p3-803 (2026-12-02): 3 applied, 8 drops: six 55+ Encore RGV resorts over the gate even with GS (14733-14739), 7513 Encino Grande (no presence), 7515 End Of The Road (hijacked domain, resident park); phone 7034; 7516 unsourced sites cleared. Parallel run over; one verifier at a time from p3-806.
- p3-806 (2026-12-02): 9 applied, drops 7569 Hilltop ($75) + 7572 Holiday RV (long-term/iffy); 7127 lakeview->lakefront (087-089); pins 7046/7129/7127; phones 7127/7246.
- p3-807 (2026-12-02): 10 applied, drop 7599 Knights of Columbus (9/178 overnight); 7132/7133 lakeview->lakefront on named sites; 7591 riverfront->not; pin 7133; phones x4; Inks Lake RA link fixed.
- p3-808 (2026-12-02): 11 applied, no drops; 7050 lakefront->lakeview; pins 7053/7261/7262/7055; phones x3; LCRA booking links.
- p3-809 (2026-12-02): 9 applied, drops 7626 Lazy L&L ($64.80) + 7618 Lakeridge (long-term, broken sewer); 7139 -> lakeview on named sites; phones 7139/7619; rename 7619; links trimmed; lead 14.
- p3-810 (2026-12-02): 10 applied, drop 7645 Loop 289 (long-stay, no rate); 7140 lakefront->lakeview; 7640 pond->not (no site names); pins 7062/7140; phones 7638/7646; websites 7638/7643/7062.
- p3-811 (2026-12-02): 10 applied, drop 7647 Lost Creek (no presence, long-stay); pins 7063/7276/7144; phones x4; LCRA/Loyd links; lead 15.
- p3-812 (2026-12-02): 8 applied, drops 7662 Mesa Verde (Google 3.9), 7674 New Life (suspended, MH community), 7670 Mountain View (~8% nightly); pins x4; RA parkIds fixed 7069/7070; websites; kit lessons (TPWD GIS layer; no lifted API keys).
- p3-813 (2026-12-02): 11 applied, no drops; 7288 coastal shore->coastal inland; pins 7152/7074/7073; phones 7284/7687; websites 7677 (hijacked)/7689/7678; lead 16 Palo Duro split.
- p3-814 (2026-12-02): 9 applied, drops 7706 Piney Ridge (Google 3.9) + 7701 Pecan Springs (rental application); 7713 bayfront->bayview; 7707 pond->not; rename 14756 (55+ gone); pins x4; phones 7705/7159.
- p3-815 (2026-12-02): 10 applied, drop 7731 Ransom Road ($57+); 7294 coastal shore->coastal inland; pin 7078; phones x4; Quintana link fixed.
- p3-816 (2026-12-02): 9 applied, drops 7737 Republic + 7746 Riverway (long-stay, no rate); 7173 lakefront->lakeview; pins x5; phones x4; renames 7745/7749; lead 17.
- p3-817 (2026-12-02): 9 applied, drops 7770 Salina Bay + 7772 San Gabriel River (long-stay, no rate); 7175 -> lakeview on A005-A006; pins 7081/7176; phones 7175/7306; websites 7306/7178; leads 18-19.
- p3-818 (2026-12-02): 7 applied, drops 7780 Seagrass ($70, lots), 7795 Shilo (monthly), 7800 Sky Camp (closed), 7784 Serendipity Bay (dead site, 2024 $50); pin 7083; phones; websites; rename 7791.
- p3-819 (2026-12-02): 6 applied, 5 drops: 7812 Southbound, 14745 Split Rail, 7823 Stars over Texas, 7829 Stockman Ranch, 14801 Take-It-Easy; pin 7086; phones x4; websites 7828/7086.
- p3-820 (2026-12-02): 7 applied, drops 7863 RV Roundup, 7860 The Palms, 7844 Texas Log Cabin, 14750 Texas Gulf; 7318 pond->not; pins 7087/7854; phones; Texas Star links; lead 20.
- p3-821 (2026-12-02): 8 applied, drops 7869 Tin Cup, 14744 Twin Palms, 7877 Triangle; 7187 -> lakefront (05-11), 7186 -> lakeview (27, 29); pins 7089/7187; phones; Triple Creek spam domain removed.
- p3-822 (2026-12-02): 10 applied, drop 14740 Victoria Palms ($64+); pin 7323; phones x3; Riverbend city page.
- p3-823 (2026-12-02): 9 applied, drops 7359 American RV (2.8% nightly) + 7930 York Creek (call to check); 7195 -> lakefront (44-45), 7336 -> lakeview; pins 7195/7196; phone 7342.
- p3-824 (2026-12-02): 9 applied, drops 7387 BC Ranch (Google 3.6) + 7383 Bay Vista (lease on every booking); 7200 temporarily closed; 7370 pond->not; rename 7367; phones x3; websites; leads 21-22.
- p3-825 (2026-12-02): 7 applied, drops 7392 Belton, 7395 Berry Springs, 7385 Bayou Bend, 7310 Baylor County; pin 7408; phone 7397; websites 7384/7103; lead 17 updated.
- p3-826 (2026-12-02): 8 applied, drops 7413 Bridge City, 7426 Cameron, 7424 Cactus Rose; 7410 pond->not; pins 7018/7417; rename 7415; lead 23.
- p3-827 (2026-12-02): 7 applied, drops 7214 Navasota (closed 2018), 7460 Coronado's Camp, 7455 Colonia del Rey, 7437 Cappy's Cove; 7023/7115 lakefront->lakeview; pins 7023/7115; phones; leads 24-25.
- p3-828 (2026-12-02): 8 applied, drops 7474 Cowtown (Google 3.9), 7468 Country View (no nightly rate), 7471 Coushatte (lots/land); 7480 bayfront->coastal shore; phones; lead 26.
- p3-829 (2026-12-02): 10 applied, drop 7500 Eagle Mountain (no rate); 7123 lakefront->lakeview + pin; phones x4; Eagle Resorts domain replaced (old one spam).
- p3-830 (2026-12-02): 7 applied, drops 7507, 14737, 7519, 7514; 7527 pond->not; pins 7036/7038; phone 7518.
- p3-831 (2026-12-02): 7 applied, drops 7531 Front Porch, 7550 Harbour, 7239 Haskell, 7538 Getaway; pins 7126/7543; phone 7126.
- p3-832 (2026-12-02): 6 applied, drops 7581, 7573, 7560, 7576, 7245; pin 7567; phones x3; rename 7584; lead 27.
- p3-833 (2026-12-02): 8 applied, drops 7586 ICW, 7603 Lafon's, 7604 Lagoons; 7131 -> lakeview, 7601 pond->not; phones; lead 28.
- p3-834 (2026-12-02): 10 applied, drop 7621 Lamco; 7609 -> lakefront (12/14/16), 7054/7059 -> lakeview, 7614 -> lakeview, 7605 pond->not; pins 7059/7264/7259; rename 14804; links.
- p3-835 (2026-12-02): 10 applied, drop 7624 Lazy G; 7634 temporarily closed; 7269/7142 -> lakeview, 7633 pond->not; pin 7142; phones; Log Cabin spam domain removed; lead 29.
- p3-836 (2026-12-02): 9 applied, drops 7657 Magnolia Blossom, 7659 Magnolia on the Trinity; 7648 pond->not, 7064 -> lakeview; pins 7064/7656; phones; rename 7665; lead 30.
- p3-837 (2026-12-03): 10 applied, drop 7693 Padre Palms (monthly only); 7150 -> lakeview, 7669 -> riverview, 7675 -> not; pin 7068; phones; links. SESSION STOP (AWH: pause, save, push, deploy).
- p3-838 (2026-12-03): 8 applied, drops 7699 Parkside (Google 3.8) + 7711 Pomarosa (Google 3.9) + 7700 Peanut's (presence); 7160 lakefront->lakeview, 7709 pond->coastal shore; pins 7158/7160; phones 7156/7158; website 7710.
- p3-839 (2026-12-03): 7 applied, drops 7723 Quail Ridge (weekly/monthly) + 7767 RV Ranch of Keene + 7730 Ramblin Fever (mostly long-term) + 7735 Redfish Bay (borderline $50 + 4.1); 7164 lakefront confirmed; pins 7164/7166; phones x4; 7290 now Campspot.
- p3-840 (2026-12-03): 6 applied, drops 7736 Redland + 7748 Roadrunner + 7753 RockSprings 380 (long-stay) + 7740 Rising Star (closed) + 7754 Rocky Hill (per-person fees over gate); 7739 riverfront confirmed; 7171 policy_ref none (Aramark); phones 7296/7171; Campspot links 7739/7296.
- p3-841 (2026-12-03): 8 applied, drops 7177 Sandy Creek (not found) + 7782 Seguin Hilltop (Google 3.9) + 7759 Route 6 (mostly long-term); 7174 lakefront + 7082 coastal shore confirmed; pin 7174; phones 7174/7785; websites 7758/7771.
- p3-842 (2026-12-03): 9 applied, drops 7790 Shady Oaks (Google 3.6) + 7808 South Bell (7-night min); 7796 bayfront->bayview, 7806 pond->not; 7179 lakeview confirmed; phones x3; website 7804; rename 14775.
- p3-843 (2026-12-03): 10 applied, drop 7315 Stephenville City Park (decommissioned); 7312/7180 lakefront confirmed; 7313 evidence corrected (riverview lead); phones x3; websites 7312/7814; lead 31.
- p3-844 (2026-12-03): 9 applied, drops 7834 Sunset + 7838 Terrell (mostly long-term, no rate); 7841 pond->not + rename; 7840 wrong-park website removed; phones x3; Campspot links 7832/7833; lead 32.
- p3-845 (2026-12-03): 9 applied, drops 7889 Unhitched Dickinson ($60) + 7882 Tumbleweed Ranch (no rate, paused); 7880/7887 pond->not; renames 14780/7873; phones 7862/7874; websites x4.
- p3-846 (2026-12-03): 8 applied, drops 7905 Waterview (closed) + 7901 Walnut ($62) + 7909 Western Edition (30-night min); 7329 lakefront->lakeview; pins 7330/7329; 7911 good_sam false; phones x4; websites 7911/7329.
- p3-847 (2026-12-03): 9 applied, drops 7335 Whites Park (ruling 4) + 7926 Woody Acres (long-term); 7919 lakeview->not; 7919/7920 kept on the Mountain View exception; 7191 season Mar-Oct; websites 7914/7917.
- p3-848 (2026-12-03): 11 applied, no drops; 7098 lakeview->lakefront (26-30), 7128 lakefront->lakeview; 7205/7124 lakefront confirmed; pins 7098/7124/7020; phones x4; website 7215; rename 7128; lead 33.
- p3-849 (2026-12-03): 11 applied, no drops; 7248 bayfront->coastal shore, 7138/7286 lakefront->lakeview, 7256 riverfront->riverview; pins 7138/7278; borrowed fees cleared 7266/7273; phones x3; websites 7266/7256; lead 34.
- p3-850 (2026-12-03): 9 applied, drops 7326 Washington County Fairgrounds (exhibitors only) + 7340 Winters RV Park (no presence); 7163 lakefront->lakeview; 7155 lakefront confirmed; phones x5; websites 7106/7297; rename 7106; lead 35.
- p3-851 (2026-12-03): 9 applied, drops 7272 Linden (closed since 2022) + 14767 12 Oaks ($50 + 4.2, long-stay lean); 7281 temporarily closed + lakefront->lakeview; 14768 lakeview->riverview; pins 14806/7289; phones 7255/14806; websites x4; rename 14796.
- p3-852 (2026-12-03): 6 applied, drops 14816 Madera (18 ft) + 14809 Boomtown ($53) + 14787 Brothers + 14790 C&C (long-stay) + 7021 Camp Creek (tent-only); pins 7100/13559; phone 13559; Buffalo Springs lakefront lead.
- 2026-12-03: + 15850 Encore Fort Myers Beach RV Resort (FL) at AWH's request (family-home proximity), overriding the Google under-4.0 floor (3.7/303); lead result audit/verify/leads/results/fmb.json. Next id 15851.
- p3-853 (2026-12-03): 8 applied, drops 7207 Camp Mohawk (tent/hike-in) + 7208 Cass County (removed) + 7024 Cedar Point (tent-only); 13560 not->lakefront (premium sites), 7209 lakeview->not, 7113 lakefront->lakeview; pin 7113; rename 7209.
- p3-854 (2026-12-03): 7 applied, drops 14793 Hook and Ladder ($55) + 7231 Goldsmith (no presence) + 7243 Hobart Street (ruling 4) + 7043 Grelle (LCRA tent-only); 7226 riverview->not; 7045 -> local + rename; 7229 rename + pin + evidence; pin 14807; phones x3; websites x3.
- p3-855 (2026-12-03): 10 applied, drop 13562 Kindley Park (day use); 7130 lakefront->lakeview, 7252 bayfront->bayview; pins 7250 (4 km)/13561 (7.4 km)/7260; rename 13561; phones x4; websites x3; leads 36-37.
- p3-856 (2026-12-03): 8 applied, drops 14795 Magnolia Springs ($54) + 7267 Lake Trammell + 7268 Lake Winnsboro (ruling 4); 14811 -> local; 7280 lakefront + 13564 coastal shore confirmed; phones 13564/7280; https x3.
- p3-857 (2026-12-03): 8 applied, drops 14800 Pine Ridge (home community) + 14789 Pair of Dice + 14764 Peace Of Country (borderline $50); 7287 lakefront->lakeview; pin 7161; websites x2; leads 38-39.
- p3-858 (2026-12-03): 8 applied, drops 7303 Rough Creek (day use) + 7302 Rosie Jones + 7300 Robert Lee (ruling 4); 14771 not->riverview; pin 13566; phones x3; websites x2; leads 40-41.
- p3-859 (2026-12-03): 8 applied, drops 14751 San Ygnacio (workforce) + 7084 Shaffer Bend (LCRA tent-only) + 7311 Silverton (ruling 4); pin 7308; phone 7307; websites x4.
- p3-860 (2026-12-03): 6 applied, drops 14803 Oasis + 14815 Scuba Ranch + 7319 Tinkle + 14760 Town and Country + 7088 Turkey Bend (LCRA tent-only); 7320 -> state; phones x3; websites x2.
- p3-861 (2026-12-03): 3 applied, drop 14808 Yellow Rose ($50, Google 4.0); 7334 lakefront->lakeview; phone 7339.
- TX lead 1 (2026-12-03): jeter-rv-park SKIP - stale Good Sam/RV Life/Dyrt listings only (pre-1999 phone, one 2014 review), no Google place, empty gravel loop on 2018 + 2022 imagery; the city's live park is 7241 Heritage Trails. Next id 15851.
- TX lead 2 (2026-12-03): hill-side-rv-hillsboro ADD 15851 - $45 all included, 30/50 A, Google 4.9/38; mostly-long-term caveat (one pad row full of residents on 2025 imagery, nightly share unmeasured); not waterfront; separate_from 14537 (KS name twin). Next id 15852.
- TX lead 3 (2026-12-03): levelland-rv-park-private SKIP - site now opdykewest.com, a manufactured home and RV park posting only monthly rates ($400 RV, home lots $250); tests 2 + 5 fail. Next id 15852.
- TX lead 4 (2026-12-03): ray-roberts-isle-du-bois-split ADD 15852 Quail Run (sites 132-170, 39, own spur road, own TPWD GIS point and RA loop; lakeview - pads 3-4 m above pool on revetment); parent 7080 renamed (Deer Ridge), sites 115 -> 76, not waterfront -> lakeview (56-57). Next id 15853.
- TX lead 5 (2026-12-03): rockport-pond-park SKIP - JJ's Coastal Retreat / JJ's RV Resort, 1421 W Corpus Christi St: Facebook only, Google 5.0/7 no phone, no nightly rate; MLS sale listing 'home to long-term tenants'. Lead 42 Shelly's RV Park added. Next id 15853.
- TX lead 6 (2026-12-03): lakeside-rv-staylist SKIP (reviewer call, reversible) - LakeSide RV Park Forney (Rusted Rail), $45, Google 4.2/174 but RV Life 1.5*/7 with 2026 upkeep complaints and 'mostly permanent residents', 16-20% open nightly; verifier had it as an add on a pond. Lead 43 Rusted Rail Ennis. Next id 15853.
- TX lead 7 (2026-12-03): walling-bend-whitney ADD 15853 - USACE, 10 free first-come camp/picnic sites, open; lakeview (north shelter spur 33 m / 4 m above pool may be lakefront if it is a camp site); fit call line. Lead 44 Cedar Creek Park. Next id 15854.
- TX lead 8 (2026-12-03): soldiers-bluff-whitney ADD 15854 - USACE, 14 free first-come sites (4-5 take an RV, low limbs - fit caveat, call); not waterfront (RV spurs ~260 m from the lake; lakeside lawn is tent-only). Next id 15855.
- TX lead 9 (2026-12-03): westwood-too-weatherford SKIP (reviewer call, reversible) - shared operator page's $45 daily rate not tied to this park, full on imagery, residents' reviews; sister 7912 kept. Next id 15855.
- TX lead 10 (2026-12-03): atlanta-sp-split ADD 15855 Wilkins Creek + White Oak Ridge (36 sites, one entry - reversible to two; lakeview on White Oak site 53; WOR back-ins 24-26 ft); parent 7010 renamed (Knights Bluff), sites 58 -> 22, dump removed (it is at Wilkins Creek). Next id 15856.
- TX lead 11 (2026-12-03): galveston-island-sp-split ADD 15856 Bay Side (own entrance ~2.5 km; 20 W/E 45-ft + 10 water-only <=18 ft; $20; coastal shore - West Bay 70-95 m over marsh); parent 7039 renamed (Beachside), sites 102 -> 68 (premium was 8 sites, not 12), dump added. Next id 15857.
- TX lead 12 (2026-12-03): goose-island-sp-split ADD 15857 Wooded Area (57 sites incl. 7 full-hookup, $20-30, coastal inland; split borderline on distance 0.7-1.5 km, reversible); parent 7042 renamed (Bayfront), sites 123 -> 40, sewer removed, fees 25, fcfs dropped, dump added (park road). Next id 15858.
- TX lead 13 (2026-12-03): hamlin-downtown-city-rv ADD 15858 - City of Hamlin's downtown lot, 6 sites 30 A W/S, $15 (2024, may be stale - call City Hall), 7-night max; presence by Google listing with City Hall phone (as sibling 7236); aggregator website left out. Next id 15859.
- TX lead 14 (2026-12-03): lake-whitney-sp-split ADD 15859 Lakeshore Loops (86 sites: 31 W/E + 55 water-only, $14-20, lakeview); parent 7061 renamed (Horseshoe Loop), pin to TPWD GIS point (118 m), sites 137 -> 51, fees 14-24, dump added, lakeview -> not waterfront (Horseshoe 140-180 m behind woods). Split reversible. Next id 15860.
- TX lead 15 (2026-12-03): martin-dies-jr-sp-split ADD 15860 Walnut Ridge Unit (72 sites, $14-20, lakefront on south-shore row 503-505/516-529 - reversible to lakeview); parent 7065 renamed (Hen House Ridge Unit), pin moved 384 m, sites 169 -> 97, dump added; 100/200 loops closed for construction through Feb 2027. Next id 15861.
- TX lead 16 (2026-12-03): palo-duro-sp-split ADD 15861-15863 Mesquite (19), Sagebrush (26, near the amphitheater), Hackberry (32, 30 A, max 30 ft; creekside possible) - loops on separate spurs along ~6 km of Park Road 5 (Sagebrush/Hackberry 0.86-1.1 km, split on separate TPWD site types - reversible); parent 7074 renamed (Juniper), sites 115 -> 18, max rig 60 -> 50; Fortress Cliff tent-only, no entry. Next id 15864.
- TX lead 17 (2026-12-03): seymour-municipal-rv ADD 15864 - city lot on E Morris St, $25 (ordinance 2022-10; one 2026 report of free), 50 A full hookups, FCFS cash drop box, 3-night max; not waterfront. Next id 15865.
- TX lead 18 (2026-12-03): san-angelo-north-unit-bald-eagle ADD 15865 Bald Eagle (North Unit, own gate 8 km away; 11 W/E 50 A + 5 primitive, $20; horse overflow allowed at sites - Wildcat caveat, reversible; not waterfront); parent 7081 sites 124 -> 108, fees/note/inclusion rescoped. Next id 15866.
- TX lead 19 (2026-12-03): riviera-beach-pier-sites ADD 15866 - 4 county RV sites at the Riviera Beach pier sold by SeaWind (7309), $20 W/E, book 24 h ahead; bayfront (pads 11-25 m from Baffin Bay over open lawn, 1.5-1.85 m up; fallback coastal shore if the lawn counts as day use); fit call line. Next id 15867.
- TX lead 20 (2026-12-03): triple-b-rv-magnolia SKIP - operator daily rate $65 (2023 and 2026), no gateway/GS; application + background check for every stay. Sister Triple-B Lakeside (Montgomery) not logged - same operator rules. Next id 15867.
- TX lead 21 (2026-12-03): terry-county-rv-brownfield ADD 15867 - private, Firefly nightly booking, RV Life $$, Google 4.7/46, 50 A full hookups; ~15-25% nightly (mostly long-term caveat); fees unwritten (camper $40 in note - operator has a placeholder page); separate_from 7367. Lead 45 Coleman RV Park (city). Next id 15868.
- TX lead 22 (2026-12-03): ballinger-municipal-lake-rv ADD 15868 - city park, $20 W/E (FY2026 schedule), 22 numbered sites (3 out of order), FCFS, Mar 1-Nov 30; verifier's lakefront on sites 12/14/16/18 lowered to lakeview (water at 50-60 m). Next id 15869.
- TX lead 23 (2026-12-03): brazos-trail-riesel SKIP (reviewer call, reversible) - the Riesel park is now Patriot RV Park - Waco SE: operator $60, Campspot $50 + $7 booking fee = $58.75 a night, mostly monthly. Lead 46 Patriot chain. Next id 15869.
- TX lead 24 (2026-12-04): airport-landing-navasota SKIP - Campspot $69 a night flat on off-season dates, no gateway/GS. Next id 15869.
- TX lead 25 (2026-12-04): western-rv-navasota SKIP (reviewer call, reversible) - $50/$55 undated, Google 4.0/16, 'man camp' reviews. Next id 15869.
- TX lead 26 (2026-12-04): crystal-beach-trio - ADD 15869 Bolivar Breeze (5 sites, $30-45 by month, holiday weekends $55 / 3-night, no permanent residents; not waterfront); SKIP A Shore Venture (Facebook only, campers $60-65) and Sandollar (from $65). Next id 15870.
- TX lead 27 (2026-12-04): homeplace-rv-sisters - ADD 15870-15871 Lake Mexia (lakefront, outer row 10-30 m over open bank, Google 4.2/25) and Teague/Fairfield (Google 4.0/33 at the line); SKIP Mart (mostly long-term) and Groesbeck (pin inferred, no reviews) - both reversible; all $35, phone booking. Next id 15872.
- TX lead 28 (2026-12-04): kerrville-schreiner-split ADD 15872 Hillside (44 sites, $35-50 + $3, own gated entrance across SH-173, ~0.96-1.06 km - reversible); parent 7253 renamed (Riverside), re-pinned 347 m onto the loops, sites 65 -> 21, low $35 -> $45, showers + year_round added. Next id 15873.
- TX lead 29 (2026-12-04): lenas-neighbour-lot SKIP - unnamed ~12-pad lot poured 2023-25, nothing on Google/RV Life/Good Sam/engines. Next id 15873.
- TX lead 30 (2026-12-04): magnolia-beach-west-lot SKIP - the lot is Nuestro Ranchito RV park & dump: no website, 5 Google reviews, one 2024 camper rate ($25 / $450 month), lived-in on imagery. Lead 47 Magnolia Beach parks. Next id 15873.
- TX lead 31 (2026-12-04): rockin-r-covington ADD 15873 - $45 by phone (RoverPass adds its own $5.10 channel fees - not counted since the park books by phone), 50 A full hookups, Google 5.0/13; worker-leaning, call-to-confirm caveat; not waterfront. Next id 15874.
- TX lead 32 (2026-12-04): texarkana-rv-park SKIP - it is the Texarkana KOA Journey (koa.com booking), Google 3.8/546, RV Life 3.5*/205; otherwise $50 and ~41% nightly. Next id 15874.
- TX lead 33 (2026-12-04): calaveras-neighbour ADD 15874 Water View RV Park - $60-75 on Campspot, San Antonio gateway 24 km; 64 sites 30/50 A, 47+ open for a night; lakeview (operator 'Premium Lake View' sites, lake 190-250 m, no lake access - reversible). Next id 15875.
- TX lead 34 (2026-12-04): sweetwater-pappys-spots SKIP - Pappy's Bait & Grill and its successor general store both permanently closed on Google; the spots rest on a 2010 fan page. Next id 15875.
- TX lead 35 (2026-12-04): lake-mcclellan-other-fs-camps ADD 15875-15876 McDowell ($10-15, electric per campers) and East Bluff #1 ($10, borderline - a 2019 report said no camping; FS 2026 page names camping; fit call line); both lakeview on the high-water rule though the lake is dry now (reversible). Next id 15877.
- TX lead 36 (2026-12-04): lake-limestone-pua3 ADD 15877 - Limestone County, free primitive camping, 14 days, no hookups/water (BRA page); lakefront on the shoreline table row (15-25 m, 1.3-2.3 m above pool), as 7263. Next id 15878.
- TX lead 37 (2026-12-04): lake-limestone-pua5 ADD 15878 - BRA free primitive camping, 10 days, no hookups/water; reservoir side of the dam; lakeview (where RVs park unposted, shore strip is a seawalled day-use walk). Next id 15879.
- TX lead 38 (2026-12-04): plum-creek-split ADD 15879 Upper Plum Creek (own dirt road, 3.1-3.9 km from Lower per NPS POIs; Windmill folded in; free, primitive; road caveat); parent 7161 renamed Lower Plum Creek (covers Middle), note/evidence re-measured. Lead 49 Lake Meredith camps (Fritch Fortress etc.). Next id 15880.
- TX lead 39 (2026-12-04): oh-ivie-crmwd-parks ADD 15880 Kennedy Park (CRMWD primitive camping named in the Lake Rules, $5 pass, 7 nights; lakeview); SKIP Elm Creek Village = the concession inside Kennedy (9 hookup spots, no posted RV rate). Next id 15881.
- TX lead 40 (2026-12-04): lake-granbury-bra-parks ADD 15881-15883 Thorp Spring (borderline: 7-space ramp lot, agency-named camping), Hunter, DeCordova Bend - BRA free overnight camping, RVs allowed, no hookups, 10 days in 30; all lakeview. Next id 15884.
- TX lead 41 (2026-12-04): wildcat-rv-ev-spence SKIP - ~30 manufactured homes vs ~13 RV units, no website/booking (unclaimed RoverPass $50/$300 month); long-stay tests 5 + 2. Lead 50 CRMWD Wildcat Creek primitive camping. Next id 15884.
- TX lead 42 (2026-12-04): shellys-rv-rockport SKIP all 7 - Shelly's ($50 at the gate, winter-season stays, nightly share unknown: on-the-fence long-stay, reversible), Bark & Park (long-term, no price), Blue Heron 3.8/42, Lazy Goose (no presence), Mac's Landing $60, Vallarta's 3.7/27, Sunny Acres 3.6/38. Next id 15884.
- TX lead 43 (2026-12-04): rusted-rail-ennis SKIP - Staylist sells one 'Long Term' category with 1-2 of ~21 sites open by the night (test 4), Google 4.7/10 tagged 'Long termers'; $45 (+3% = $46.35) passed. Reversible. Next id 15884.
- TX lead 44 (2026-12-04): cedar-creek-whitney ADD 15884 - USACE free first-come, 20 sites, no electric, faucets; sites 7-21 loop gated in winter; RVs to 34-37 ft reported; lakeview (rocky bank 5 m up). Next id 15885.
- TX lead 45 (2026-12-04): coleman-rv-brownfield ADD 15885 - city lot, free (donations), 5 nights, ~12 stalls 30 A + dump; details 2018 chamber page, open per camper reports to May 2026 (call caveat). Next id 15886.
