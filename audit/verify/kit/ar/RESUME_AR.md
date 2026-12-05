# Phase 7 Arkansas - resume

Queued 2026-12-05: 256 entries (116 federal, 88 private, 30 state, 22 local). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM, TX, OK (COMPLETE 2026-12-05, leads 1-25 done), AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop.

Kit (built 2026-12-05 from kit/ok/): ar_head.txt (state brief), mkpara_ar.py, agent_prompt_template.txt (no-UA / timeout / one-curl rules folded in), lessons.txt (TX + OK lessons + an AR-start line), build_batch.sh, commit_batch.sh, lead_build.sh / lead_template.txt / lead_apply.sh (leads go in audit/verify/leads/ar_leads.txt), apply_parent_edits.py.

## RESUME HERE

NEXT: p3-900. Next id 15929.
Per batch: `SCRATCH=$S audit/verify/kit/ar/build_batch.sh p3-NNN`, spawn ONE general-purpose agent with "Read and follow $S/p3-NNN_agent.txt exactly" (+ the extra paragraph from RESUME_OK.md), apply as in RESUME_OK.md (drops into criteria_drops.py under an `# Arkansas phase 7` block + --apply + mv results to applied/; apply.py <kept> --apply; post script via kit/post_head.py; append waterfront_leads.md / criteria_followups.md / ar_leads.txt), then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/ar/commit_batch.sh p3-NNN "<resume line>" "<commit subject>"`.

## Batches
- p3-892 (2026-12-05): 10 of 11 (14665 unread: cmausa.org 403, Wayback refused); drop 5256 Cherokee Lakes; 5201 lakefront->lakeview, 5133 riverfront->riverview; pins 5201/5240/5133; phones 5200/5201/5208.
- p3-893 (2026-12-05): 11 of 11; drop 5257 Harrington; 5130 lakefront->lakeview; 5179 lakefront on C07-C09; Jimos/Hickey Town kept with long-stay caveats; leads 1-2.
- p3-894 (2026-12-05): 11 of 11, no drops; 5131/5243/5153 lakefront->lakeview; Mount Nebo 24-ft climb caveat; pins 5243/5154/5151.
- p3-895 (2026-12-05): 11 of 11; drop 14667 Red Valley; Pettigrew kept (own ATV track, caveat); 5194 lakefront->lakeview, 5236 lakeview->lakefront on A3-A5; pins 5127/5322.
- p3-896 (2026-12-05): 11 of 11, no drops; 5231 riverfront->riverview, 5213 lakefront->lakeview, 5146 lakefront on Area A cove sites; pin 5162.
- p3-897 (2026-12-05): 11 of 11; drop 5274 (Mockingbird Mountain, long-term living); 5173/5181 lakefront->lakeview; pins 5252/5209/5187/51.
- p3-898 (2026-12-05): 11 of 11, no drops; 5164 riverview->not waterfront; Daisy/DeGray lakefront hold on named rows; pins 5128/5166/5175/5340/5144; lead 4.
- p3-899 (2026-12-05): 11 of 11, no drops; 5218/5174 lakefront->lakeview, 5350 riverfront->riverview; Devil's Den fees to the FHU sites; pins 5178/5276/5289.
