# Ontario notes, p3-976 (2026-12-13)

- gm.py prints no rating for Canadian panels (regex wants '(count)'); add a snippet of the first 8 lines of div[role=main]:
  'Name / 4.7 / Campground' gives the rating and any 'Temporarily closed' status (Red Bay showed it off-season - the operator
  site had 2027 rates; read as winter, not a closure). Run without `python3 -I` (it drops PYTHONPATH -> no playwright).
- HBook (WordPress booking plugin, mountainlakecamp.ca): /wp-json/wp/v2/hb_accommodation lists the accommodation types;
  POST admin-ajax.php action=hb_get_available_accom check_in=YYYY-MM-DD check_out=... adults=2 children=0 is the public search
  ('season is not defined' = next season not loaded yet).
- Staylist (booking.staylist.app/<slug>/v3): JS app; /<slug>/llms.txt lists the site types in plain text; prices only after a
  date search (not run). River Place's own site answers curl with '403 Access Forbidden / Malware detected' but loads in
  headless Chromium (default UA); images/PDFs fetch through ctx.request with a Referer (pwget.py).
- Camping In Ontario listing slugs redirect to the legal name (river-place-campground-ltd, rock-island-camp-seniors-resort-inc).
  Count precedes label: 'N x / Full Season / M x / Overnight Tenting / ...'; services 'N / ELECTRICAL + WATER + SEWER', then
  'N / MAX AMPERAGE', 'Nft / RV MAX LENGTH'.
- Ontario Parks /fees/camping/2026 lists the fee LEVELS only (park list there is just the nav menu); match a park's level from
  the GTC cache amounts (47.50/42.00 = A regular; 52.50 = AA electrical / premium).
- Ontario Parks park maps (park_map.pdf) give beach-stair walking times ('8 mins') - handy for coastal inland.
- Operator site maps with a legend (Roth Park 2027: seasonal yellow, 30 A purple, 50 A orange, tent teal) give the nightly
  share directly; crop and upscale the PNG to read the site numbers.
- Explore Manitoulin's old per-business URLs (/norms-tent-trailer-park/, ?p=562) are gone; /stay/<community> lists them now.
