# AZ p3-749 working notes (2026-12-01)

All 11 results written; apply.py dry run: 11 results ready, 10 note rewrites, 0 '!!'.

   11349 AZ Windy Hill Campground: booking, facilities, fees, hookups, sites, status + note
      FLAG WATERFRONT: lakeview kept (not upgraded). Roosevelt Lake full pool 2,151 ft (655.6 m). The closest pads - west lobe of the north-west loop complex, ramadas ~33.6674,-111.0955 at 659.6 m - are ~35-40 m from the full-pool contour (655.9 m 27 m W of the loop road; 652.5 m DEM water 47 m W), but the loop road and a thin shrub/rock bank lie between, and no site numbers can be tied to those pads (FS map has none; rec.gov catalog has no coordinates). Coyote peninsula spur pads ~33.6693,-111.0931 sit ~50 m from full pool. Defaulted down to the open view the whole NW complex has. Candidate for lakefront only with a per-site map naming those pads. Today's water ~150 m out (drawdown).
      FLAG DUMP CONFLICT: FS page (updated 2026-01-12) 'Sewage dump facilities are located across from Cholla Campground 8 miles north on Hwy. 188 (no fee)' vs recreation.gov notice 'Sewage dump facilities are located within the campground area.' Stored facilities.dump true (derived) not rewritten; AWH to choose (rec.gov normally outranks agency pages).
      FLAG SITES: rec.gov description '147 camp units' vs catalog 137 (Coyote 69, Coati 49, Chipmunk 19) - stored count 147 left. The stored note's 'three loops' is rec.gov's grouping; the FS map names nine loops.
      FLAG STATUS: all 49 Coati-loop sites show 'Closed' on rec.gov for December 2026 and March 2027 (no reason posted); FS says 'Site Open'. Written as open with a loop-closure note.
      FLAG PHONE: '' -> '602-225-5395' (Tonto Basin Ranger Station, FS page and rec.gov). Websites OK. Season (manual year_round) untouched. Pin 33.65800,-111.08050 is in the east loops of a >1.5 km campground - OK.
      FLAG Policy row federal:usfs consistent.
   11354 AZ Tonto National Forest, Tortilla Campground: booking, facilities, fees, hookups, season, sites, status + note
      FLAG STATUS: still temporarily closed. FS banner 'Campground closed until further notice due to maintenance issue.'; rec.gov availability Dec 2026-Feb 2027 every site-night 'Closed'. No reopening date posted. Keep with caveat (closure, add-with-caveat rule).
      FLAG PIN MOVE (>250 m): stored 33.52610,-111.39020 is on the Tortilla Flat buildings; the campground loops centre ~33.5299,-111.3982 (rec.gov 33.52987,-111.39844; FS 33.5290515,-111.3962403) - about 850 m WNW. Suggest 33.5299,-111.3982.
      FLAG RIG LENGTH: 'Maximum trailer length is 30 feet.' (FS + rec.gov notice) -> max_rig_ft 30 (catalog's 32 is per-site vehicle length). Applies to a motorhome too; a 23-ft rig fits.
      FLAG SEASON: FS 'October 1 - March 31' -> closes 03-31 (stored 04-30 from rec.gov's 'October through April' prose; rec.gov rate seasons also end 03-31).
      FLAG SITES: 77 -> 76 (rec.gov catalog). Water/sewer at every site confirmed from catalog -> manual.
      FLAG PHONE: '' -> '480-610-3300' (Mesa Ranger Station, FS page and rec.gov). Websites OK.
      FLAG WATERFRONT: not waterfront confirmed - Canyon Lake is ~2 mi west (FS: 'the campground is two miles past Canyon Lake'); Tortilla Creek beside the loops is a dry wash.
      FLAG Policy row federal:usfs consistent (6-month window = 180).
   11375 AZ Timber Camp Recreation Area: booking, facilities, fees, hookups, season, sites + note
      FLAG SITES: count 12 -> 13 (FS + rec.gov: '13 individual campsites (12 single occupancy, 1 double occupancy)'); max_rig_ft 45 (the group/equestrian trailer limit) -> 50 from the Brundrett 1 catalog (site 005). Site 001 is capped at 20 ft and 002/010 at 25 ft; 10 sites take 30 ft or more.
      FLAG EQUESTRIAN: the equestrian site is a separate fenced, gated group site 'reservable for equestrian use only' - explicitly separated from the Brundrett 1 individual loop, so no horse-camp issue.
      FLAG FACILITIES: potable_water false ('Potable water is not available at this site.'); pack in, pack out.
      FLAG PIN: stored 33.6890,-110.5730 is in woodland ~150-200 m W of the campground; FS lists 33.6882399,-110.5713697 and rec.gov 33.6881333,-110.5718528 (~150 m) - under 250 m, optional re-pin.
      FLAG Policy row federal:usfs consistent ($8 rec.gov reservation fee applies only to the reservable group sites). Phone/websites OK. Not waterfront (no water nearby).
   11405 AZ Temple Bar Campground: booking, facilities, fees, hookups, season, sites + note
      FLAG RV LENGTH: no RV/combined length limit is posted for Temple Bar on rec.gov, the NPS place page or the Lake Mead campgrounds page (and no per-site Max Vehicle Length in the catalog); 57 of 69 sites permit RV/Trailer, paved, asphalt pads. The NPS campgrounds API was rate-limited (unread).
      FLAG SITES: stored 71 (note prose) -> 69 from the rec.gov catalog; 12 are Car/Tent only.
      FLAG WATERFRONT: not waterfront confirmed. Lake Mead full pool 1,229 ft (374.6 m): the nearest loop (north tip 36.0313,-114.3250, 395.7 m) is ~400-500 m from the full-pool line (36.0352,-114.3218 is 370.4 m), with the concession RV park and marina between. Today's water is ~1 km off.
      FLAG PIN: stored 36.03170,-114.32525 sits at the north tip/entrance of the loops; campground centroid ~36.0294,-114.3248 (~260 m S) - optional re-pin.
      FLAG PHONE: '' -> '702-293-8906' (recreation.gov facility phone, 'For facility specific information, please call (702) 293-8906'). Websites OK (rec.gov 10085626 + nps.gov/places/temple-bar.htm).
   11449 AZ The RV Park at the Pima County Fairgrounds: booking, facilities, fees, hookups + note
      FLAG FAIRGROUNDS TEST: passes - the RV park posts ordinary daily and weekly rates and an online booking engine, and RV Life camper reports show plain overnight stays in Feb, Mar and Aug 2026 outside the fair. The engine itself was unavailable to the headless browser ('This page is not available right now!'), so no availability was read.
      FLAG HOOKUPS: stored sewer false (derived from the old note 'no sewer at site') -> true: the operator says 'Full 30/50 amp' and 'Full hookups are available'; camper reports list sewer yes.
      FLAG BOOKING: stored reservable false / fcfs always (derived) -> reservable true, platform operator (pima.bookmysites.com, 'Book online now!'); fcfs cleared (not stated).
      FLAG FEES: stored $52/$52 -> low $30 (dry-camp RV site, tents not allowed) / high $52 (full hookup). Local - no price gate.
      FLAG OWNERSHIP: county fairgrounds run by the Southwestern Fair Commission, Inc. (the management named on the site) - kept local per the fair-association and county-concession precedents.
      FLAG PHONE: '' -> '520-762-8579' (operator site and Google). Website OK. Pin OK (Google 32.04575,-110.78294, ~140 m). Not waterfront confirmed.
   11479 AZ Tombstone Territories RV Resort: fees, sites
      FLAG DROP CANDIDATE (automatic): Google Maps 'Tombstone Territories RV Park', 2111 AZ-82 - 3.8 stars from 132 reviews (read 2026-12-01). Private park, under 4.0 with 25+ reviews. 2026 RV Life camper reports agree: 10/2026 'Park in Disrepair ... very unkempt', 10/2026 'Gone downhill, the pits ... weeds 2 ft high', 7/2026 'Advertised swimming pool but found out its is no longer available for campers to use'.
      FLAG PRICE: $50 premium plus tax is at the gate; $40 standard sites are under it. The operator offers 10% off daily rates to Good Sam, military, AAA and first-timers. Stored discounts.good_sam false (Good Sam directory, not a GS Park) left - the 10% here is the operator's own member discount, not the Good Sam Park designation.
      FLAG OHV: the stored note's 'ATV-trail access' is not on the operator's rates page; no on-grounds riding or riding fee seen. Not an OHV staging camp on what was read.
      FLAG If kept: hookups (50 A full) and count 102 remain derived from the old note - the operator pages read here do not restate them. Phone and website match. Not waterfront (adjoins San Pedro Riparian conservation land, no water at the sites).
   11493 AZ Sunrise RV Park: booking, facilities, hookups, season, sites + note
      FLAG PRICE: no rate on the operator site; three RV Life camper reports (4, 5 and 6/2026) paid $50 a night for a full-hookup pull-through - at the US$50 line, not over it. RV Life 4*/$$ (avg $37 in the directory). No gateway within 40 km. Not written to fees (operator has a page; camper rates are not used). Reviewer may treat it as borderline on price; reviews are good (Google 4.2/232).
      FLAG PRESENCE/LONG-STAY: operator website + phone, Google 4.2 (232). Ordinary overnight transient park (reviews: 'Great one night stop'); no monthly/seasonal marketing, no age rule found - long-stay tests not triggered.
      FLAG SITES: the page gives both 'Max RV Length 45′' and 'accommodate RV’s up to 40ft' - wrote 40. Stored pull_through true (derived) left: the page says 'back-ins' but camper reports name site 42 as a pull-through.
      FLAG Pin OK (Google 35.21647,-114.01377, ~80 m). Phone and website match. Not waterfront confirmed.
   11532 AZ Thunderbird Mobile Home & RV Park: booking, facilities, fees, hookups + note
      FLAG LONG STAY / MOBILE-HOME PARK: nightly rates posted ($37/$42) with a separate online 'Shorter Term' booking path; camper reports 2022-2025 are all 1-2 night stops. No age restriction. Nightly share not measured (RMS dated search did not render a site list). Mobile-home lots ($500/month) are a separate section.
      FLAG FACILITIES: 'Sorry, we currently have no showers' -> showers false. The stored note's 'pool' is on none of the operator's pages - dropped from the note.
      FLAG SITES: stored max_rig_ft 50 (derived from note '~50 ft') left unsourced - no length on the operator's pages; a 1/2025 camper calls the site 'very small and narrow'. Fits a 23-ft rig.
      FLAG RV AGE: 'If your RV is older than a 2010 model, please contact our manager for approval' - a 2023 rig passes.
      FLAG PIN: stored 31.55350,-110.26495 is on a commercial building north of the park; RV lot ~31.5525,-110.2652 (~110 m S, Google 31.55275,-110.26499) - under 250 m, optional re-pin.
      FLAG Name on site/booking: 'Thunderbird Mobile Home & RV Resort' / 'Thunderbird R.V. & Mobile Home Park' - stored name fine. Phone/website match. Not waterfront confirmed.
   11534 AZ Wheel Inn RV Park: booking, facilities, fees, hookups, sites + note
      FLAG NOTE: the stored note's 'pool, playground, laundry, clubhouse' appear on none of the operator's pages read (home, park-details) - dropped from the note; stored facilities.laundry (derived from that note) left unsourced. Camper reports call it a 'Basic Parking Lot'.
      FLAG BOOKING PLATFORM: the 'BOOK NOW' engine was not identified (button target not captured in the rendered text) - written as operator; confirm if needed.
      FLAG LONG STAY: daily/weekly/monthly rates; long-term agreements are a separate 'Alternative Sites' option (six-month minimum). Camper reports 2023-2025 are overnight stops. Ordinary transient park; not age-restricted on what was read.
      FLAG Name/phone/website match. Pin OK (~90 m from Google). Not waterfront confirmed (in-town lot).
   11565 AZ Sunrise Park Campground and RV Park: booking, fees, hookups + note
      FLAG STATUS/SEASON: page banner 'Sunrise Camp Grounds is CLOSED DUE TO ELK HUNT' (page modified 2026-09-18) - a seasonal hunt closure, not written as status; no season dates posted anywhere on sunrise.ski (Wayback 2026-05-13 already says 'now open'). Season left unset.
      FLAG TRIBAL: owned and operated by the White Mountain Apache Tribe (Sunrise Park Resort). The $35 Sunrise RV permit is the whole site fee; 'Tribal Camping permits are not valid on Sunrise Park property', so no separate tribal permit is needed on top. Ownership private (tribal) is consistent with the AZ brief.
      FLAG PRICE/PRESENCE: $35 posted (2026) - under the gate. Operator site with phone; RV Life 4*/$. Google 'Sunrise Park Resort Campground' 4.0 from 1 review (under 25 - no bearing). Not a long-stay park (dry permit camping only).
      FLAG PHONE: '855-735-7669' -> '928-735-7669' (sunrise.ski/contact-us '(928) 735-7669'; the 855 number appears nowhere on the site). Website OK.
      FLAG UNSOURCED DERIVED VALUES: sites.count 16 and facilities (vault_toilets true, potable_water true) came from the old note; no current or archived operator page I read states a count, toilets or water. The old note said 'port-a-johns', which are portable toilets, not vault toilets - vault_toilets true looks like a mis-derivation; reviewer may clear it. Left unchanged (pages silent).
      FLAG Pin OK (stored 33.99856,-109.55350 sits on the cleared camp ground off Hwy 273; Google's pin is Greer village 9 km east - do not use it). Not waterfront confirmed (Sunrise Lake not in a 1 km frame).
   14817 AZ The Scenic Road RV Park: booking, facilities, fees, hookups, sites + note
      FLAG PRICE: $40 standard daily, $50 January peak (2026-27 operator rates) - under the gate in every season. Good Sam/military flags (derived) left; camper reports show a military and a Passport America rate.
      FLAG LONG STAY: markets overnight, weekly, monthly and seasonal stays equally ('Whether you're visiting for a night, a week, a month, or the season'); seasonal 3-month+ guests get site priority. Test 2 passes (posted nightly rate); nightly share unmeasured (no engine), but 2025-26 camper reports are all overnight stops. No age rule. Read as an ordinary Quartzsite winter park, not mostly seasonal.
      FLAG RV AGE RULE: 'RVs 15 years old or older require management approval' - a 2023 rig passes until 2038. 'homemade bus or van conversions' barred; 'Professionally manufactured Class B motorhomes are permitted'.
      FLAG WEBSITE: 'http://www.thescenicroad.com/' -> 'https://thescenicroad.com/' (redirect target). Phone matches. Pin OK. Not waterfront confirmed (a dry wash beside the park).
11 results ready, 10 note rewrites
