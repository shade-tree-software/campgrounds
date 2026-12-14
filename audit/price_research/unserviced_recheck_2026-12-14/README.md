# Unserviced-site price re-check, 2026-12-14

AWH 2026-12-14 (Sleepy Hollow 12701): the private price gate tests the cheapest site a
23-ft motorhome can book, an unserviced one included - not the cheapest electric site.

- 434 price drops (Oct 2026 over-gate sweep + phase 7 removals.json) screened by
  `screen.py` for a cheaper figure or unserviced wording in the drop reason, evidence or
  the pre-drop note: 148 flagged (`screened_148.json`).
- Text triage of the 148 (`triage_148.json`): 135 no, 11 web_check, 2 restore_candidate.
- Live re-read of the 13 (`web_check_13.json`): restored 3419 Hickory Oaks (WI, $40
  no-hookup, Class C allowed) and 5805 Steel Wheel (SD, $50 dry RV sites 39/40);
  5 offered to AWH as calls - AWH: too borderline, stay dropped; 6 stay dropped.
- 10529 Wildwood RV Park (WA) stays dropped: its stored website and fee note belonged to
  Wildwood RV Park & Campground, Taylors Falls MN; the WA park has only an unclaimed
  RoverPass listing.
- The other 286 drops mention no cheaper class; not web-checked (offered to AWH).
