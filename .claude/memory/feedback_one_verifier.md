---
name: feedback_one_verifier
description: ONE phase-7 agent at a time (AWH 2026-11-11/11-29; the brief TX parallel exception ENDED 2026-12-02 at p3-805)
metadata:
  type: feedback
---

**ENDED (AWH 2026-12-02, after p3-805 was launched): "As each verifier completes, please drop down to one thread at a time for the remainder of Texas."** Let the running batches finish without replacing them; once none is running, one at a time. Before that, the exception (AWH 2026-12-02, at p3-791): "You may use multiple threads for the remainder of Texas" - ran 4 at once, p3-791..805. Same mechanics as the CA exception: build every batch with queue.py first, apply one at a time in the main thread, shared headless-browser flock. When TX is done, back to ONE at a time for OK onward unless AWH says otherwise.

**DEFAULT OUTSIDE TX (AWH 2026-11-29, CA leads): "one thread at a time, please"** — said when I started four lead vetters at once; I stopped three. The CA parallel exception below is OVER: leads and every later state run one agent at a time.

Ended exception (AWH 2026-11-29): "You may use as many threads as necessary to finish California."** Scoped to the rest of CA phase 7 (queue + leads). Ran 8 at once. Build every batch with queue.py first (batch files keep ids out of later ones), apply one at a time in the main thread, shared headless-browser flock. When CA is done, revert to one at a time for UT onward unless AWH says otherwise.

**DEFAULT (AWH 2026-11-11): "As batches complete, drop down to just one at a time"** — let the running batches finish and do not replace them; once none is running, keep exactly one verifier going, launching the next only after the previous one is applied.

Previous (AWH 2026-11-10, now superseded): "You may run four threads at a time until further notice" — up to four background agents at once (verifiers and lead vetters count alike). Build each batch with queue.py before launching the next (un-applied batch files keep their ids out of later batches), apply results one at a time in the main thread, and keep the shared headless-browser flock. Reverted to one on 2026-11-11.

History: AWH 2026-10-22: "Drop down to one thread only" — run a single phase-7 verifier agent at a time, launching the next batch only after the previous one is applied.

**Why:** AWH's call (no reason given); supersedes the earlier "TWO verifiers allowed" permission in [[project_phase7_verification]]. Same spirit as [[feedback_sequential_sweep_agents]] and [[feedback_limit_headless_browsers]].

**How to apply:** one background verifier; generate batch N+1 only after applying N. Don't go back to two unless AWH says so.

**Clarified (AWH 2026-10-22):** "one thread" is per session: each concurrent phase-7 session may run its own single verifier (e.g. the Montana cloud session beside the main run).
