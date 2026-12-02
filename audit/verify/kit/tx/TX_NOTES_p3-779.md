# p3-779 TX notes
p3-779 (TX batch 1, 2026-12-02) - all 11 result files written; apply.py dry run 0 "!!".
- Tools: python3 -I blocks PYTHONPATH -> run playwright helpers WITHOUT -I (own scripts). Google Maps via tools/gm.py + rev3.py (limited view: no newest sort).
- RV Life Algolia lookup: rvl.py (price_level/avg_rate). Good Sam cache: trip_data/goodsam_parks.json ['parks'].
- EPQS flaky (timeouts) - Open-Meteo elevation (om.py) as coarse fallback; EPQS answered later in the session.
- Esri export 500s on small extents (<~120 m half-width) intermittently.
- ParkWithUs engine (parkwith.us/camps/<slug>): page JSON carries sites/amps/lengths; quote needs browser (pwu.py: click dates, Next, Next).
- koa.py: drv_server started+killed inside one foreground flock'd bash -c.
- Wayback CDX was 'Temporarily Offline'; the availability API + id_ captures worked.
Results: 7345 keep borderline (dead site, Google 25); 7346 $50 keep; 7349 DROP (monthly-only); 7358 keep long-stay caveat, phone ''->903-836-4444; 7097 NPS API, max_rig cleared; 7362 ResNexus, discounts; 7363 $50 keep; 7366 website dead -> parkwith.us, $35; 7201 pin move 415 m; 7369 pond -> not waterfront lead; 15502 $83-104 gateway Austin 13 km.
