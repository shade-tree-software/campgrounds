# AZ u-13 working notes (2026-12-01) - retry of 14840 Happy Trails (Meadview)
- Live HTML pages still bot-walled (not retried). The operator's own WordPress REST API answered plain curl (UA Mozilla/5.0):
  /wp-json/wp/v2/pages?slug=booking (modified 2026-05-18), rv-trailer-camping (2026-04-27), primitivecamping (2021), horse-camping... (2021), about-us (2019).
- Booking page hands off to Campspot: campspot.com/book/happytrails-campground (route 3). Read via the driver (one browser, flock):
  - 2026-12-08 1 night: 30A W/E/S $45 + Campground Fees $5 + tax $2.60 + Campspot booking fee $3 = $55.60; 30A W/E (26/27, back-in, max 25 ft, Motorhome allowed) $35 + 5 + 2.02 + 3
  - 2-night 2026-12-08..10: $90 + $5 fee (per stay) + $3 booking fee
  - 2027-01-12: every hookup type $39 + $5 + $2.25 + $3
  - avg $47 on 2027-01-12, 2027-03-13 (Sat), 2027-06-08 for all hookup types
  - listed RV inventory: Dec 2026 2 W/E + 5 30A FHU + 2 50A FHU; Jun 2027 2 + 8 + 6; tent/water-only 8 (no trailers or motorhomes)
  - park record 36.008459,-114.072873 (stored pin ~50 m off - fine); legal name Waypoints RV LLC d/b/a Happy Trails Campground; no closed dates
- Google: Happy Trails Campground & Mini Motel 4.5 / 159, +1 928-564-2241.
- gateways.py: none within 40 km (not needed; $45 base).
- Terms: 'Snow Birds are Welcome for the winter season'; 'We are NOT for those looking to live. This is a campground for vacation purposes.' No 55+ wording.
- Horses: $11/day per horse add-on, kept on the guest's own site (no separate horse area).
- OHV: off-road marketing, trails 'a couple miles from site', 1 UTV or 2 ATVs per site -> ruling 6 keep with noise caveat.
