# AZ p3-753 working notes (2026-12-01)
- All 11 results written; apply.py dry run: 11 ready, no "!!".
- FS r03 pages fetch fine with plain curl; ASNF flood order 03-01-26-004 (to 2027-12-31) closes FSR 276 + East Fork campgrounds (Buffalo Crossing, Deer Creek, Diamond Rock, Aspen, Racoon, Horse Springs, West Fork) and FSR 504 MM18-20 (Mormon Crossing, just N of Chevelon Crossing).
- FS GPS for Buffalo Crossing is 2.7 km off (meadow); FS GPS for Cunningham sits on the highway.
- East Fork Black River ~5-10 m wide -> creekside not riverfront.
- Crabtree Wash: bare wash-mouth sand flat at/below Apache Lake full pool (~583 m; 3DEP 581-586 m) -> sand-rule drop candidate like Bartlett Flat. Tonto passes page still lists it though the site page says no fee.
- Dairy Springs: rec.gov $32 vs FS $30; catalog 21 reservable + 6 FCFS + 3 tent-only.
- BaseCamp RV: Campspot park 5083; site charges Dec 2026 dry 30 / 30A W/E 35 / 30A full 50 / 50A full 55, +3% card fee + Campspot $3; 2027 not loaded. Google 4.3/58.
- Colossal Cave: colossalcave.com Cloudflare-blocks curl; headless Chrome textContent reads the popup and hidden rate tab. Camping 'Y' at ~32.0581,-110.6328. Overpass mirrors timed out.
- Tools added: tools/cs1.py cs2.py bw.py (X11 UA copies of helpers_wv/p3-55), tools/bwtc.py (textContent), ep.py (EPQS).
