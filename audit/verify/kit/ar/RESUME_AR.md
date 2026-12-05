# Phase 7 Arkansas - resume

Queued 2026-12-05: 256 entries (116 federal, 88 private, 30 state, 22 local). Order and go-ahead (AWH 2026-11-29): after UT, AZ, NM, TX, OK (COMPLETE 2026-12-05, leads 1-25 done), AR, then every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop.

Kit (built 2026-12-05 from kit/ok/): ar_head.txt (state brief), mkpara_ar.py, agent_prompt_template.txt (no-UA / timeout / one-curl rules folded in), lessons.txt (TX + OK lessons + an AR-start line), build_batch.sh, commit_batch.sh, lead_build.sh / lead_template.txt / lead_apply.sh (leads go in audit/verify/leads/ar_leads.txt), apply_parent_edits.py.

## RESUME HERE

NEXT: p3-892. Next id 15929.
Per batch: `SCRATCH=$S audit/verify/kit/ar/build_batch.sh p3-NNN`, spawn ONE general-purpose agent with "Read and follow $S/p3-NNN_agent.txt exactly" (+ the extra paragraph from RESUME_OK.md), apply as in RESUME_OK.md (drops into criteria_drops.py under an `# Arkansas phase 7` block + --apply + mv results to applied/; apply.py <kept> --apply; post script via kit/post_head.py; append waterfront_leads.md / criteria_followups.md / ar_leads.txt), then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/ar/commit_batch.sh p3-NNN "<resume line>" "<commit subject>"`.

## Batches
