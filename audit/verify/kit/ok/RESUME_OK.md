# Phase 7 Oklahoma - resume

Queued 2026-12-04: 328 entries (148 private, 82 federal, 50 local, 48 state). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM, TX (COMPLETE 2026-12-04), OK, AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop.

Kit (built 2026-12-04 from kit/tx/): ok_head.txt (state brief: travelok.com + live ReserveAmerica for state parks with repo-cache fallback, GRDA = state, USACE Tulsa District via rec.gov + per-site points and district lake pages/closures, NPS Chickasaw, USFS Ouachita + Black Kettle, USFWS Wichita Mountains, military FamCamps, tribal-nation parks = local, gateways = OKC/Tulsa metros, workforce and casino parks, Elks/fraternal out, flood-control reservoirs + tailwaters, dry sand-bed rivers, Illinois River float camps), mkpara_ok.py, agent_prompt_template.txt, lessons.txt (TX's + an OK-start line incl. the booking-fee rule), build_batch.sh / commit_batch.sh, lead_build.sh / lead_apply.sh / lead_template.txt, leads in audit/verify/leads/ok_leads.txt. Recipe and apply steps: exactly as kit/tx/RESUME_TX.md ("Quickest restart" + steps 1-6), with ok/OK paths.

PRICE GATE (corrected 2026-12-04): reservation/booking fees are EXCLUDED; only mandatory per-person/per-day entry or grounds fees count (AWH; memory feedback_mandatory_fees_count). TX leads 23/46/52/54 got this wrong and lead 55 re-vetted them.

## RESUME HERE

Next id 15903. NEXT: p3-862.

**Quickest restart** (S = the session scratchpad):

    SCRATCH=$S audit/verify/kit/ok/build_batch.sh p3-862        # prints the 11 ids, writes $S/p3-862_agent.txt
    # launch ONE background general-purpose agent: "Read and follow $S/p3-862_agent.txt exactly. It is your complete task (phase-7 verification of eleven Oklahoma campground entries: <ids>) and its hard rules override anything else you read. Working directory: /home/andrew/Dev/campgrounds." + the kit/tx extra paragraph (own result files only, headless lock, apply.py dry run on its own, no app modules, no repo-tree writes)
    # apply per kit/tx/RESUME_TX.md steps 1-3 and 5 (drops under a "# Oklahoma phase 7" comment, apply.py, $S/post_p3-862.py, logs), then:
    SCRATCH=$S CLAUDE_SESSION_URL=<session url> audit/verify/kit/ok/commit_batch.sh p3-862 "resume line" "commit subject"

Batches applied:
