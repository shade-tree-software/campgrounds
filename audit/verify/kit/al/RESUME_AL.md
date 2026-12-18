# Alabama phase 7 - resume notes

Started 2026-12-18 (AWH: "continue with phase 7", after Quebec was completed and paused 2026-12-17). Remaining order (median distance from home): AL, NB, MS, NS, PE, LA, NL, MB, ID, NV, WA, BC. Alabama: 147 queued (64 private, 30 local, 27 state, 26 federal).

NEXT: p3-1027.

Kit (built 2026-12-18 from kit/or/): al_head.txt (state brief: Alabama State Parks + reserve.alapark.com, historical-commission parks, USACE Mobile District, USFS National Forests in Alabama, TVA, county/city/authority parks, Gulf coast snowbird parks, TVA/Alabama Power/USACE reservoirs, coastal rules; reading list = kit/or/OR_NOTES_p3-*.md + kit/al/AL_NOTES_*), mkpara_al.py (per-entry hints), agent_prompt_template.txt, lessons.txt (OR lessons; line 3 = the AL round line carrying the ON/QC rulings), extra_rules.txt (the launch paragraph), build_batch.sh, commit_batch.sh, lead_build.sh / lead_template.txt / lead_apply.sh (leads in audit/verify/leads/al_leads.txt), apply_parent_edits.py.

Per batch: `SCRATCH=$S audit/verify/kit/al/build_batch.sh p3-NNN`, ONE general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly." + kit/al/extra_rules.txt + one or two batch sentences. Apply: drops -> criteria_drops.py `# Alabama phase 7` block + --apply + mv results to applied/; `python3 -I audit/verify/apply.py --apply <kept>`; post script via kit/post_head.py (pin/ph/web/wf/save); append waterfront_leads.md / criteria_followups.md / leads/al_leads.txt; then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/al/commit_batch.sh p3-NNN "<resume line>" "<commit subject>"`.

Next id 15984.

## Batches
- p3-1025 (2026-12-18): 11 verified, 3 drops: 14448 Camellia (9.6% nightly on its own engine, 55+ long-term), 4951 Autumn Lake (steel-mill workforce park at the $50 gate), 14455 Andalusia (no website, only a 2018 price). Amity lakefront confirmed vs the 635-ft summer pool (sites 66-70); Coleman Lake lakeview -> not waterfront and booking -> first-come (not on rec.gov); Brush Creek lakeview kept (Pickwick embayment); Azalea Acres adults-only line, $49.92 passes; Coastal Paradise posts no rate (call ask); 4 pins, 5 phones; leads 1-4 near Andalusia.
- p3-1026 (2026-12-18): 11 verified, 1 drop: 4938 General Lee Marina (year-lease lots, only a 2021 nightly rate, no engine - mostly long-term and iffy). Corinth lakefront -> not waterfront (canopy, pads ~50 m up a wooded slope from the 510-ft line) + pin 390 m; Forkland lakeview confirmed (7.5-m bank) + pin 460 m; Foscue Creek --AWH riverfront consistent (sites 49-52); Gulf State Park and South Sauty lakefront consistent; Down South $45, South Sauty $31-41 pre-fee, Mulberry Creek $35-45 (camper-reported) pass; Sand Mountain sells ordinary nights; 5 phones; Mulberry Creek website -> Facebook; 4964/4911 pins wait for newer imagery; lead 5 Lakeside Landing.
