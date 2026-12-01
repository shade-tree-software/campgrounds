---
name: feedback-age-restricted-note-line
description: AWH 2026-12-01 - 55+/adults-only parks are never dropped for age; they stay with an AGE-RESTRICTED / ADULTS ONLY line leading the note
metadata:
  type: feedback
---

55+, 40+ and adults-only parks stay in the database with the cutoff leading the note ("AGE-RESTRICTED: 55+." / "ADULTS ONLY ..."). They drop only when they fail another test: price gate, long-stay tests 1-5, Google under 4.0, approval of the rig.

**Why:** two rules conflicted. The kit reviewer rule of 2026-11-11 called age-restricted parks "drop candidates". The curation doc's caveat bands of 2026-11-12 say "55+ and adults-only stay a note line". Arizona phase 7 followed the first and dropped about 30 parks. AWH settled it on 2026-12-01: note line. 22 AZ parks were restored.

**How to apply:**
- Never list age as a drop ground. The note leads with the cutoff.
- Every kit's agent_prompt_template.txt now says so; keep it that way when building a new state's kit.
- Related: [[feedback_exclude_seasonal_residential]], [[feedback-default-borderline-rulings]].
