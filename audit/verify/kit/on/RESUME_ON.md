# Ontario phase 7 - resume notes

Started 2026-12-13 (AWH: "continue with phase 7, starting with the states that are closest to home and have uncompleted or unstarted phase 7 work"). Distance order of the unfinished provinces/states (median distance from home): ON, QC, AL, NB, MS, NS, PE, LA, NL, MB, ID, NV, WA, BC. Ontario: 305 queued (140 private, 100 provincial, 63 local, 2 federal).

Kit (built 2026-12-13 from kit/or/): on_head.txt (province brief), mkpara_on.py (per-entry hints), agent_prompt_template.txt, lessons.txt (OR lessons + an Ontario/Canada line), extra_rules.txt, build_batch.sh, commit_batch.sh, lead_build.sh / lead_template.txt / lead_apply.sh (leads in audit/verify/leads/on_leads.txt), apply_parent_edits.py.

Per batch: same recipe as kit/or/RESUME_OR.md with kit/on paths: `SCRATCH=$S audit/verify/kit/on/build_batch.sh p3-NNN` (fix the "(12 entries)" count in $S/p3-NNN_prompt.txt), ONE general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly." + extra_rules.txt + batch sentences. Apply: drops -> criteria_drops.py `# Ontario phase 7` block + --apply + mv results to applied/; `python3 -I audit/verify/apply.py --apply <kept>`; post script via kit/post_head.py; append waterfront_leads.md / criteria_followups.md / leads/on_leads.txt; then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/on/commit_batch.sh p3-NNN "<resume line>" "<commit subject>"`.

NEXT: p3-977.

## Batches
- p3-974 (2026-12-13): 11 of 11 (first Ontario batch); drop 12638 Bayview Lodge (test 4, ~5.8% nightly) and 8366 Deer Path Lodge (spam-hijacked site, no price/presence - reversible on a call); 8238 Kiosk lakeview->not, 8217 Bonnechere riverview->not (creek-width); pins Rock Lake 295 m, Big Bend 370 m; 2 phones, 2 booking links; Ontario Parks booking site/API now behind an Azure WAF captcha (use the 2026-10-12 caches).
- p3-975 (2026-12-13): 11 of 11; drop 8340 Fair Havens (C$75 with compulsory per-adult fee) and 12663 Grand Valley Daiva (~6% nightly); Agawa Bay coastal inland->coastal shore; McGowan lakefront->not, Family Paradise pond->not, Merrickville riverfront->creekside; Mille Roches closed 2026 (reopens 2027); Hattie Cove first-come + phone; SLPC policy-row follow-up.
- p3-976 (2026-12-13): 11 of 11; drop 8321 Prospect Hill (family-and-friends transient only) and 8332 Norm's (dead site, no rate, mostly permanent); River Place kept borderline at C$70.79; Point Farms + Port Burwell not->coastal inland; Mountain Lake lakeview->not, River Place riverfront->not; pin Point Farms.
