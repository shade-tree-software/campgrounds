# Oregon phase 7 - resume notes

Queued 2026-12-07: 629 entries (380 federal, 114 local, 79 private, 56 state). Order and go-ahead (AWH 2026-11-29): after AR (COMPLETE 2026-12-07), every remaining state in succession, no per-state ask, ONE agent at a time, until AWH says stop. Oregon is first by queue size.

## PAUSED 2026-12-07 after p3-920 (AWH: "stop the phase 7 work after the current batch")
Resume at p3-921 with the per-batch recipe below (574 OR entries still queued, including 11033 River Bend, unread in p3-920). Then the OR leads in audit/verify/leads/or_leads.txt (fish-lake-rogue, howard-prairie-county, silver-fox-rv). Check on resume: 11100 Howard Prairie's new pin recorded 1424 m elevation vs a shore at ~1381 m (pin or elevation slightly off). Open calls for AWH: Corral Creek 10873 (Bly RD 541-353-2427), Caddo River 14664 (870-356-5336 / 870-828-4993). Unpushed since 8afeac8b: p3-919, p3-920.

Kit (built 2026-12-07 from kit/ar/): or_head.txt (state brief), mkpara_or.py, agent_prompt_template.txt, lessons.txt (TX/OK/AR lessons + an OR-start line), build_batch.sh, commit_batch.sh, lead_build.sh / lead_template.txt / lead_apply.sh (leads in audit/verify/leads/or_leads.txt), apply_parent_edits.py. Next id 15933.

Per batch: `SCRATCH=$S audit/verify/kit/or/build_batch.sh p3-NNN` (then sed '(12 entries)' -> '(11 entries)' in $S/p3-NNN_prompt.txt), spawn ONE general-purpose agent with "Read and follow $S/p3-NNN_agent.txt exactly" + the extra-rules paragraph (own result files only; one headless browser under flock + timeout 180; dry-run apply only; no git; no UA override; one URL per curl, one command per Bash call; report refusals; NED elevation for pin moves; new phone/operator; the 2026-12-07 height/borderline rules). Apply: drops -> criteria_drops.py `# Oregon phase 7` block + --apply + mv results to applied/; `python3 -I audit/verify/apply.py --apply <kept>`; post script via kit/post_head.py (pin/ph/web/wf/save; wf refuses --AWH entries); append waterfront_leads.md / criteria_followups.md / leads/or_leads.txt; then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/or/commit_batch.sh p3-NNN "<resume line>" "<commit subject>"`.

## Batches
- p3-916 (2026-12-07): 11 of 11; drop 11097 (duplicate of 14890 Cougar Lane); 10963 Blue Bay lakeview->lakefront (sites 005/008/020/021, repinned 608 m); 10702/11040/11055/10893 down to not waterfront; pins 11186/11126; phones 10893/10963/11055.
- p3-917 (2026-12-07): 11 of 11, no drops; 10605 fees fixed (E Loop $36-57); 11111 Crown Point kept borderline (parked website removed, Google phone); pin 11083 600 m; Corral Creek 10873 call pending (Bly RD).
- p3-918 (2026-12-07): 11 of 11, no drops; 10930 riverfront->not, 11093 coastal shore->inland (OHV caveat), 10620 riverfront->creekside; Harris Beach 148 sites $36-57; 4 phones; lead Fish Lake (Rogue).
- p3-919 (2026-12-07): 11 of 11, no drops; 11100 Howard Prairie not->lakefront (W3-W7, repinned 600 m); 10812/10609 riverfront->riverview (10609 repinned 1.8 km); 11085 riverfront->not; Stub Stewart fees $39-61; lead Howard Prairie county camps.
- p3-920 (2026-12-07): 10 of 11 (11033 unread, still queued), no drops; 10843/11123 riverview->not, 10868 not->riverview, 11089 riverfront->riverview; Oak Fork repinned 401 m. PAUSED here (AWH 2026-12-07): resume at p3-921.
