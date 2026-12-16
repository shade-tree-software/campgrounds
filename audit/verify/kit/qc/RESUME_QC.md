# Quebec phase 7 - resume notes

Started 2026-12-16 (AWH: "Continue with phase 7", after Ontario was completed and paused 2026-12-15). Distance order of the unfinished provinces/states (median distance from home): QC, AL, NB, MS, NS, PE, LA, NL, MB, ID, NV, WA, BC. Quebec: 244 queued (161 private, 45 provincial, 33 local, 5 federal).

Kit (built 2026-12-16 from kit/on/): qc_head.txt (province brief: Sépaq, Parks Canada, towns/parcs régionaux/ZECs, part-seasonal private parks and their engines, French vocabulary, tax-included / 1.14975, St. Lawrence estuary/Gulf coastal rules), mkpara_qc.py (per-entry hints), agent_prompt_template.txt, lessons.txt (ON lessons + a Quebec line), extra_rules.txt, launch_extra.txt (the per-batch launch rules), build_batch.sh, commit_batch.sh, lead_build.sh / lead_template.txt / lead_apply.sh (leads in audit/verify/leads/qc_leads.txt), apply_parent_edits.py.

Per batch: `SCRATCH=$S audit/verify/kit/qc/build_batch.sh p3-NNN`, ONE general-purpose agent: "Read and follow $S/p3-NNN_agent.txt exactly." + launch_extra.txt + one or two batch sentences. Apply: drops -> criteria_drops.py `# Quebec phase 7` block + --apply + mv results to applied/; `python3 -I audit/verify/apply.py --apply <kept>`; post script via kit/post_head.py (pin/ph/web/wf/save); append waterfront_leads.md / criteria_followups.md / leads/qc_leads.txt; then `SCRATCH=$S CLAUDE_SESSION_URL=... audit/verify/kit/qc/commit_batch.sh p3-NNN "<resume line>" "<commit subject>"`.

Next id 15957.

NEXT: p3-1002.
