---
name: feedback_add_with_caveat_not_withhold
description: A real campground that is closed or under-documented gets an entry with the caveat written into the note — don't withhold it
metadata:
  type: feedback
---

AWH 2026-09-21, on the first federal-gap state: three Arkansas campgrounds had been withheld — two closed (Lake Wedington, infrastructure damage; Notrebes Bend) and one whose max RV length neither rec.gov nor the RIDB catalog publishes (Blue Ridge Park) — and the instruction was to **add all three with the caveat in the note**.

**Why:** an entry carrying a warning is more use than a campground that is invisible. A withheld campground is indistinguishable from one that was never found, so the work of judging it is lost and the next pass pays for it again. A closure lifts; an unconfirmed site length is a phone call. Neither is the campground failing the criteria.

**How to apply:** put the caveat where a reader meets it — in the `note`, in plain words, dated ("CLOSED as of Sept 2026", "site length unconfirmed … ring the project office"), and name the next action. Repeat it in `inclusion_evidence` so the audit record doesn't read as a clean pass. Track a caveat that should lift under `recheck` in the state's decisions file so the note gets corrected rather than going stale.

**What still excludes:** a genuine failure of the inclusion criteria — the 20-ft size gate ([[feedback_min_site_length]]), no RV sites at all, no live web presence ([[feedback_require_live_web_presence]]), seasonal/residential/membership ([[feedback_exclude_seasonal_residential]]). "Closed this season" and "not documented" are not that.

This is the same instinct as [[feedback_absent_is_not_unknown]] one level up: don't let a missing fact delete the thing the fact was about. Related: [[reference_ridb_gap_pipeline]], [[feedback_campground_vetting_discipline]] (which still governs — the caveat is not a licence to add an unvetted entry).

**Reinforced 2026-09-28 (local gap west pass):** AWH released four holds - Smidt (Titonka; city-run but monthly renters), Old Mill (Lindsborg; museum-run, temporarily closed), Dent County Commons (association-run event grounds), Little Rock Town & Country (details phone-only, but photos show electric pedestals). None of "ownership unclear", "details only by phone", "some monthly renters" or "temporarily closed" is a reason to hold: if photos or satellite show a real RV loop with hookups, add it, put the unknown in the note, and set `ownership` to what the evidence supports (association-run means private).

**Limit (AWH 2026-11-08):** a PRIVATE park closed about two years with no reopening date is dropped, not kept with a caveat (2043 Powell's Creekside Haven: renovation banner since 2025-04 or earlier). "If it is private" was the condition: a public campground in a long closure still keeps its caveat.

**Extended to public campgrounds (AWH 2026-11-28, "drop the closed ones"):** Butano SP (state; closed indefinitely since the 2020 CZU fire), Colusa County Fairgrounds RV (closed since 2024) and Glen Helen Regional Park (county; closed "until further notice" since April 2025, off the county's camping list) were all DROPPED. So an indefinite closure with no reopening date that has stood ~18 months or more is a drop for any owner. A dated closure order or an announced reopening (Gigantea's forest order through 2026-12-31; Chilao closed to April 2027) still keeps its `temporarily_closed` status and caveat.

**Reconstruction is not an indefinite closure (AWH 2026-11-30, 9933 Mackinaw):** a public campground closed for a scheduled restoration/reconstruction stays, even past ~18 months with no reopening date ("not permanently closed, keep it"). Write `temporarily_closed` with no `reopens` and re-check later. The 18-month drop is for closures with no rebuild under way (fire damage left as is, "until further notice", taken off the agency's list).
