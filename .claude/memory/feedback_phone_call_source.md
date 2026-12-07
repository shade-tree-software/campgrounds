---
name: feedback-phone-call-source
description: "AWH 2026-11-11 - a phone answer from the operator is a valid curation source; since 2026-12-07 AWH places calls (remind with number + questions at office hours), no dialmcp"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d4b55933-c695-4ba4-bcb2-b8423ed39732
  modified: 2026-11-12T01:22:18.131Z
---

AWH 2026-11-11: "a phone answer [is] a valid source." A call to the operator's published number
counts as operator-sourced for rate, season, site length, nightly-guest policy etc. Record it as a
dated phone call (e.g. `p3-N (YYYY-MM-DD): phone call to <number>: ... --Claude`) in
`curation_note`; field values go in with that as their source.

**Why:** several MN city campgrounds (Karlstad, Sherin, Warroad, Wildcat, J.F. Jacobson Park) refuse
web fetches, so the [[project-phase7-verification]] unread sweep can't otherwise read them.

**How to apply:** calls go through the dialmcp `place_call` tool, which dials FROM AWH's own number
with an AI agent that discloses itself and the recording; US/CA only, 08:00-21:00 destination local
time. AWH said 2026-11-11 to wait until they say when to try the FIRST call (planned: Karlstad,
5649), and confirm each call with AWH before dialling. Offer AWH the listen_url.

**Phone menus (2026-11-12):** the first call (J.F. Jacobson 13342, Madison City Hall 320-598-7373) failed twice: dialmcp's answering-machine detection reads an automated menu ("press 2 for a clerk") as voicemail and hangs up. An objective spelling out menu navigation and "not voicemail" was REFUSED by its screen as a possible bypass of a government office's channels. Don't keep rewording past a refusal. AWH then called Madison and Renville County Public Works (Lake Allie 5651) directly: both went to voicemail even via the clerk option, so the detection was right - small offices just don't always answer. Retry another day; a voicemail answer from dialmcp is not a service failure.

**AWH 2026-12-07: AWH places the calls now.** "Cancel the call about Wah-Sha-She. When it is a reasonable time to call, remind me with the phone number and all the details and I will place the call." Same for Booneville and El Dorado. So don't dial: during the office's hours give AWH the number, who answers, and the exact questions, then record the answers AWH reports (dated, in curation_note).
