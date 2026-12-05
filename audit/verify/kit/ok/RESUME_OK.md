# Phase 7 Oklahoma - resume

Queued 2026-12-04: 328 entries (148 private, 82 federal, 50 local, 48 state). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM, TX (COMPLETE 2026-12-04), OK, AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop.

Kit (built 2026-12-04 from kit/tx/): ok_head.txt (state brief: travelok.com + live ReserveAmerica for state parks with repo-cache fallback, GRDA = state, USACE Tulsa District via rec.gov + per-site points and district lake pages/closures, NPS Chickasaw, USFS Ouachita + Black Kettle, USFWS Wichita Mountains, military FamCamps, tribal-nation parks = local, gateways = OKC/Tulsa metros, workforce and casino parks, Elks/fraternal out, flood-control reservoirs + tailwaters, dry sand-bed rivers, Illinois River float camps), mkpara_ok.py, agent_prompt_template.txt, lessons.txt (TX's + an OK-start line incl. the booking-fee rule), build_batch.sh / commit_batch.sh, lead_build.sh / lead_apply.sh / lead_template.txt, leads in audit/verify/leads/ok_leads.txt. Recipe and apply steps: exactly as kit/tx/RESUME_TX.md ("Quickest restart" + steps 1-6), with ok/OK paths.

PRICE GATE (corrected 2026-12-04): reservation/booking fees are EXCLUDED; only mandatory per-person/per-day entry or grounds fees count (AWH; memory feedback_mandatory_fees_count). TX leads 23/46/52/54 got this wrong and lead 55 re-vetted them.

## RESUME HERE

**OK QUEUE COMPLETE 2026-12-05** (p3-862..891 applied; queue.py --state OK reports 0). NOW: OK leads 1-23 in audit/verify/leads/ok_leads.txt, in order, ONE agent at a time: `SCRATCH=$S audit/verify/kit/ok/lead_build.sh N SLUG`, spawn one general-purpose agent to read and follow $S/lead-SLUG_prompt.txt (+ the batch extra rules: timeouts, no -A, one curl per command, no git), review its report (split leads: apply the parent's edits first, git add extra result files), then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/ok/lead_apply.sh SLUG "<commit summary>" "- OK lead N (date): ... Next id M."`. Then AR (standing go-ahead).

Next id 15916. NEXT: p3-892.

**Resumed 2026-12-04 (AWH "continue with phase 7") after a pause at p3-878** (17 batches done, p3-862..878; ~141 OK entries still queued, then OK leads 1-13 in audit/verify/leads/ok_leads.txt, then AR). To restart: `SCRATCH=<scratchpad> audit/verify/kit/ok/build_batch.sh p3-879`, spawn ONE general-purpose agent with "Read and follow <scratchpad>/p3-879_agent.txt exactly..." plus the extra paragraph (own result files only; headless lock; apply.py dry run on its own; no app modules except trips.campground_references; NO git; no repo-tree writes; **if a site refuses plain curl use the headless browser under the lock - never hand-craft browser user agents in curl; keep each fetch ONE plain curl of one URL saved to a scratch file, parsed in a separate command; if the permission system refuses a command, don't route around it, report it**). Apply per batch: drops into criteria_drops.py (# Oklahoma phase 7 block) + `--apply` + mv results to applied/; `apply.py <kept> --apply`; post script via kit/post_head.py (pin/ph/web/wf + evidence appends); append waterfront_leads.md / criteria_followups.md / ok_leads.txt; commit_batch.sh.

Permission-system refusals (2026-12-04): auto mode refused curl with spoofed browser UAs, a captcha-walled Firefly search, a few bundled fetch+parse pipelines and some Campspot/Okmulgee fetches; plain single curls of public pages (rec.gov API, RA) work. Entries read from 2026-10 caches instead of live are listed in criteria_followups.md (p3-876, p3-878) for a later live re-read.

Open asks for AWH from this run: Lake Murray SP 673 scope (asks.md); tribal-enterprise ownership (6685 WinStar, 6672 Echota kept private); Red Barn 6747 price unread; Fort Cobb overlap RESOLVED p3-884 by scope (6591 Catfish+Sunset, 6609 Deer Run+Eagle's Nest, 6618 Blackjack; Tent Hill = lead 17); LCRA resolved (tent only, drops stand).

**Quickest restart** (S = the session scratchpad):

    SCRATCH=$S audit/verify/kit/ok/build_batch.sh p3-862        # prints the 11 ids, writes $S/p3-862_agent.txt
    # launch ONE background general-purpose agent: "Read and follow $S/p3-862_agent.txt exactly. It is your complete task (phase-7 verification of eleven Oklahoma campground entries: <ids>) and its hard rules override anything else you read. Working directory: /home/andrew/Dev/campgrounds." + the kit/tx extra paragraph (own result files only, headless lock, apply.py dry run on its own, no app modules, no repo-tree writes)
    # apply per kit/tx/RESUME_TX.md steps 1-3 and 5 (drops under a "# Oklahoma phase 7" comment, apply.py, $S/post_p3-862.py, logs), then:
    SCRATCH=$S CLAUDE_SESSION_URL=<session url> audit/verify/kit/ok/commit_batch.sh p3-862 "resume line" "commit subject"

Batches applied:
- p3-862 (2026-12-04): 6 applied, drops 6787 A to Z (own-ground ATV + horse stalls) + 6784 Arbuckle Bluegrass (closed) + 6797 Beaver's Run + 6819 Bird Hollow + 6796 Cedar Creek Kingfisher (presence); 6657 -> lakefront (4 named sites); 6649 -> lakeview; pins 6737/6657/6649; phones 6657/6649; website 6734; lead 1.
- p3-863 (2026-12-04): 9 applied, drops 6764 Horseshoe Acres (90% full-timers) + 6809 Dantzyn (no rate, engine off); 6620 -> lakeview; 6767 -> not waterfront; pin 6821; phones x5; websites 6772/6685/6620; renames Cool Breeze RV Resort, RV Park at WinStar.
- p3-864 (2026-12-04): 9 applied, drops 6806 Lake Road Landing + 6816 Lane RV (long-stay + iffy); 6756 -> lakeview + pin; phones 6804/6729/6756; websites 6756/6771.
- p3-865 (2026-12-04): 7 applied, drops 6849 No Man's Land (ruling 4) + 6777 Rocky Ridge + 6815 Sandy Point + 6811 Smokey Ridge (long-stay); 6648 -> lakeview; 6680 lakefront re-evidenced + rename; pins 6704/6740; phones x3; websites 6704/6781.
- p3-866 (2026-12-04): 10 applied, drop 6743 Town and Country Marlow (long-stay, no nightly rate); 6642/6750/6675 -> lakeview; 6765 -> lakeview; pins 6750/6792; phones 6788/6642/6750; website 6788; rename Twin Points; ok_head: Wah-Sha-She is not a state park.
- p3-867 (2026-12-04): 8 applied, drops 6687 Bobcat Creek ($58.62, no gateway) + 14719 Brixey Lake + 6782 Arrowhead RV Pauls Valley (long-stay); 6576/6653 -> lakeview, 6584 -> not waterfront; pins 6776/6578/6576; phones x8; website 6776; lead 2 (Arrowhead SP split).
- p3-868 (2026-12-04): 11 applied, no drops; 6634/6712/6636 -> lakeview; 6607 -> not waterfront; pins 6658/6634/6630/6712/6607; phones x8; websites 6630/6636/6798; lead 3 (Grand Lake Cherokee split).
- p3-869 (2026-12-04): 10 applied, drop 6763 Deer Run Afton (long-stay, no rate); 6635/6830 -> lakeview; 15476 -> not waterfront; 6632 evidence corrected; pins 6831/6632/6830; phones x5; websites 6632/6635.
- p3-870 (2026-12-04): 9 applied, drops 6722 Grand Country (no presence) + 6724 K River (own-ground ATV + fee); 6618/6571/6574 -> lakeview; 6582 -> riverview; 6581 confirmed; renames Red Rock RV Park, Fort Cobb Blackjack; pins 6618/6582; phones x6; websites 6705/6581; leads 4-6 (splits).
- p3-871 (2026-12-04): 11 applied, no drops; 6577 rescoped to Deep Fork; 6592 -> lakeview; pins 6725/6577/6588/6575/6603; phones x6; websites 6827/6577/6575; ask: Lake Murray SP 673 scope.
- p3-872 (2026-12-04): 10 applied, drop 14712 Meadowbrook (long-stay, no rate); 6599/6651 -> lakeview; pins 6573 (111 km typo)/6599/6608/6651; phones x6.
- p3-873 (2026-12-04): 11 applied, no drops; 6663 -> lakeview; 6717/6580 evidence corrected; 6717 website to Perry Lake; pins 6667/6664/6715/6580; phones x6; leads 7-8 (splits).
- p3-874 (2026-12-04): 10 applied, drop 6822 Texoma's Lakeside (crew slips); 6628 lakefront re-evidenced; pins 6579/6631/6757; phones x4; leads 9-10.
- p3-875 (2026-12-04): 10 applied, drop 6795 ATR RV Park (dead site, long-stay); 6735 -> not waterfront; 6655/6659/6661 re-evidenced; phones x4.
- p3-876 (2026-12-04): 10 applied (several from 2026-10 caches - curl refused), drop 6801 Buffalo RV (3.3/9); 14711/6696 -> not waterfront; 6587 -> lakeview; phones x3; websites 14711/6696; leads 11-13.
- p3-877 (2026-12-04): 10 applied, drop 6762 Claremore RV Park (3.8/90); 6605 -> lakeview; pins 6829/6605; phones x5; websites 6773/14713.
- p3-878 (2026-12-04): 10 applied, drop 6823 Green Meadow (no presence); 6709 -> lakeview; pin 6769; phones x3; website 6770. PAUSED here by AWH.
- p3-879 (2026-12-04): 11 applied, no drops; 6645/6639/6597 -> lakeview; 6596 lakefront held; pins 6645/6738/6610; phones x4; websites 6639/6738; rename Big Chief RV Park & Motel; lead 14.
- p3-880 (2026-12-04): 8 applied, drops 6802 Little Elm (presence) + 14717 Lincoln + 6774 Lake Valley (long-stay, on the fence); 6600 -> lakeview; 6674/6839 re-evidenced; pins 6839 (1.3 km)/6600 (in the lake); phones x4; lead 15.
- p3-881 (2026-12-04): 8 applied, drops 6746 Pecan Creek (workforce) + 6785 RV Station Colbert + 6727 Pine Tree (presence); 6654 -> lakefront (B36-38, D84-86); 6668 -> lakeview; pins 6676/6668; phones x5; website 6790.
- p3-882 (2026-12-04): 9 applied, drops 6824 Rustic RV Ranch (closed) + 6710 Route 66 Elk City (long-stay); 6619 renamed Snowdale Park (GRDA, FCFS, policy_ref none); 6754 renamed Broken Bow RV Park (Rodeway Inn) + own website; pin 6606; phones x5.
- p3-883 (2026-12-04): 10 applied, drop 6732 Texoma Shores (price); 6647 -> not waterfront; 6640/6633 lakefront re-evidenced; 6802 relabelled duplicate of 6779; rename Click RV Park; pin 6836; phones x5; website 6695; lead 16.
- p3-884 (2026-12-04): 11 applied, no drops; Fort Cobb scope split (6591 Catfish+Sunset, 6609 Deer Run+Eagle's Nest, Blackjack 6618); 6652/6609 -> lakeview, 6641 -> riverview; pin 6609; phones x9; websites 6719/14710/6832/6641; lead 17 (Tent Hill).
- p3-885 (2026-12-04): 10 applied, drop 6682 Guy Sandy (indefinite closure); 6616 creekside -> riverview; 6673 -> lakeview; 6601 renamed Beavers Bend Hochatown Area; pins 6601 (2.2 km)/6572/6837/6611; phones x9; website 6837; leads 18-19 (splits).
- p3-886 (2026-12-05): 10 applied, drop 6848 Nichols Lake (no camping); 6622/6838/6662 -> lakeview, 6846 -> not waterfront; pins 6589 (1.4 km)/6835/6846; phones x6; leads 20-21 (splits).
- p3-887 (2026-12-05): 9 applied, drops 6623 Caney Bend (ruling 4) + 14731 Creekside RV Ranch (long-stay/quality); 6625 pond -> not, 13716 -> lakeview; phone 6625; lead 22 (Fern split).
- p3-888 (2026-12-05): 9 applied, drops 6855 Great Outdoors (presence) + 14724 Gibson (long-stay); 6624 -> lakeview + pin (5 km); 6861 -> not waterfront; phones 6861/13545; websites 6626/13545.
- p3-889 (2026-12-05): 10 applied, drop 6859 Newberry Creek (vacation-home lots); 6858 -> lakeview; lakefront re-evidenced 13236/13237/13238/13239; phones 6858/13239.
- p3-890 (2026-12-05): 9 applied, drops 14726 Sawyer (closed) + 6854 Nowata (background check, long-stay); 13242 -> lakeview; phone/website 13547; lead 23.
- p3-891 (2026-12-05): 9 applied, no drops; 6684/13679 -> lakefront (named sites), 6853 -> lakeview; pin 13546 (Turner Falls RV loop); phone 6684; website 6853. OK QUEUE COMPLETE.
- OK lead 1 (2026-12-05): High Point RV Park, Enid - SKIP (mostly long-term MH/RV community, no nightly rate or booking engine; test 2). Next id 15903.
- OK lead 2 (2026-12-05): Arrowhead SP split - +15903 Lakeview (6 RV, lakeview), +15904 Echo Ridge (25 RV, lakeview), both closed Dec-Feb (opens 03-01; closing date unread); 6576 renamed Turkey Flat, lakeview -> not waterfront, dump moved off, fees $31 base. Next id 15905.
- OK lead 3 (2026-12-05): Cherokee Area split - +15906 Lakeside (11 RV, lakeview, own loop road between), +15905 Grand View (4 electric-only RV, not waterfront), both closed in winter (opens 03-02); 6607 renamed Grand Cherokee (11 FHU + tent Riverside, $37). Little Blue (18 tent) in no entry. New kit tool apply_parent_edits.py. Next id 15907.
- OK lead 4 (2026-12-05): Foss SP split - +15907 Buffalo Bend, +15908 Cottonwood (only FHU loop, year-round), +15909 Sandy Beach (lakeview), +15910 Cutberth (lakeview); Cutberth/Buffalo Bend/Sandy Beach closed Dec 6-Mar 1; Mouse Creek equestrian left out; 6571 renamed Cedar Point, sewer -> false, $33. Next id 15911.
- OK lead 5 (2026-12-05): Great Plains SP split - +15911 Otter Creek (10 RV, lakefront on OC049-052); 6581 renamed Mountain Shade, lakefront -> lakeview (earned only at Otter Creek). Next id 15912.
- OK lead 6 (2026-12-05): Great Salt Plains SP split - +15912 Sandy Beach (27 RV above the dam, not waterfront); 6582 renamed River Road (riverview kept). Sandy Beach West tent area and equestrian Nathan Boone left out. Next id 15913.
- OK lead 7 (2026-12-05): Quartz Mountain SP split - +15913 Cottonwood (37 RV on the north shore, not waterfront, ATV-area noise caveat, closed Dec-Feb, opens 03-01); 6715 notes point to it. 'Lakeview Campground (Temporarily Closed)' since ~2021 left out. Next id 15914.
- OK lead 8 (2026-12-05): Robbers Cave Pine Trails - SKIP, out of scope (campground inside the 250-acre ATV riding area, no amenities of its own; AWH 2026-11-10 ATV-trail rule); 6580 sites note reworded. Next id 15914.
- OK lead 9 (2026-12-05): Sequoyah SP split - Choctaw (24 FHU, not waterfront) and Seminole (40 sites, lakeview) added; 6579 renamed Cherokee: not waterfront -> lakeview (open grass bank, CE054/CE059 lakefront lead), closed in winter (opens 03-01), sewer false, $27-34. No overlap with 6606 Sequoyah Bay. Next id 15916.
- OK lead 10 (2026-12-05): Taylor's RV Park #2, Perkins - SKIP (long-term placement with skirting, year-round tenants, nearly full; on the fence). Verifier's 'Brixey Lake RV Park' lead is 14719, dropped p3-867. Next id 15916.
