# Phase 7 verification: questions for AWH

Flags from the verifiers that need someone who has been there (or a call to the operator).
Answered items move to the bottom with the answer.

## Open

## Answered (AWH 2026-10-26)

1. **2640 Campo City Park (CO, local, free) — keep?** (p3-158, 2026-10-26) No official source mentions overnight RV use: neither the Town of Campo nor Baca County has a page for it, and the stored website is only a town contact page. Google Maps shows only "Campo Community Center" (4.6/31), ~60 m from the pin. The free, ~3-site, water, year-round, first-come facts come from RV Life and AllStays alone, so they were cleared and the note now calls them directory-reported. No site length is published, and the note warns of low trees. The presence rule is written for private parks. Keep with that caveat, or drop until the town (719-787-2416) confirms?
   **AWH: keep it with a caveat.** Note now says no town or county page confirms overnight RV use as of 2026-10-26.

## Answered (AWH 2026-10-21)

12. **129 Green Ridge State Forest (MD)** — DNR: "Roads leading to campsites are gravel or dirt.
    Four-wheel drive may be required depending on conditions." It names no site reachable
    without 4WD and gives no RV length guidance. Conditional, so neither a plain requirement nor
    a recommendation. Drop under the 4WD rule, or keep with a caution line like Flagpole?

    **Answer (AWH 2026-10-21):** "Keep #12." Kept with a caution line quoting DNR.

10. **Dam screen: four downgrades** (audit/dam_screen/decisions_pending.json; your rule of 10-21)
    - **1900 River Road Park (MO)** lakeview -> **riverview**: below Clearwater Dam on the Black
      River (rec.gov: "lies below the dam on the Black River"); the lake is behind the embankment
      9-13 m above the loops; nearest pads ~50 m from the river across a sand bank and ramp lot.
    - **4444 Pickwick Dam Campground (TN)** lakeview -> **riverview**: below Pickwick Landing Dam
      on the Tennessee River tailwater, 8 m under Pickwick Lake's pool.
    - **2530 Mix Lake Campground (CO)** lakeview -> **not waterfront**: loops are 11 m below
      Platoro Reservoir's pool, downstream of Platoro Dam; Mix Lake is 500 m W and 37 m higher,
      behind a ridge that reaches ~3100 m.
    - **14928 Lake McCumber (CA, PG&E)** lakeview -> **not waterfront**: PG&E's sites are south of
      (below) the dam; the crest stands ~6 m above the lake and the ground falls away behind it.
    OK to apply all four?

11. **3494 James N. McNally Campground (WI)**: the RV rows sit just downstream of the low
    Hickerson Roller Mill dam that makes Memory Lake. But there's no berm to speak of: the DEM puts
    the camp and the lake surface at the same ~270 m, and the eastern rows look across ~60 m of open
    lawn to the lake. Your rule as written (downstream of the dam = no lake value) would drop the
    lakeview. I'd keep it, since nothing blocks the view. Keep, or drop to the Wood River
    channel along its north edge (creek-sized, so `creekside` only if a site is on it, else not
    waterfront)?

   **Answer (AWH 2026-10-21):** "Drop #10 keep #11" - the four downgrades applied; McNally keeps lakeview.

8. **DWR's 300-ft rule vs. your WMA entries** — DWR's statewide camping rule
   (https://dwr.virginia.gov/camping-on-wmas/): "It is unlawful to camp within 300 feet of any lake
   or facility (building, boat ramp, etc.)". That collides with four entries:
   - **123 C.F. Phelps (Kelly's Ford Bridge)** and **124 C.F. Phelps (Rogers Ford)**, both
     riverfront: DWR's map shows each parking area as the boat-ramp lot, so camping in the lot
     itself looks unlawful, and a legal spot 300 ft from the ramp is unlikely to be on the river.
   - **254 Briery Creek** (lakefront: "camping/parking areas at the lakeshore") and **236 Amelia**
     (lakefront: "one on the lake"): no legal camp spot can be within 300 ft of the lake.
   - **482 Hidden Valley** (lakefront: "Two parking/camping areas right on the lakefront"): the
     only parking DWR's page names is the boat-ramp lot on the north side of the lake.
   Did DWR tell you camping is allowed in those lots when you confirmed the permits on 10-09?
   If not: 123/124 drop (no legal place to camp at the named spot), and 254/236 come down to
   lakeview at best (or not waterfront); 482 the same, or a drop if its two areas are the ramp lot.


   **Answer (AWH 2026-10-21):** "You may drop the VA WMA sites where the parking areas are
   waterfront or near a boat ramp." Dropped 123, 124, 247, 248, 254, 482; Amelia 236 kept (its
   other lots are inland, pin on inland fields) and downgraded lakefront -> not waterfront.
9. **Flagpole Knob 403 / 404 / 405 vs the 4WD rule** — DWR's own Flagpole Knob page
   (https://dwr.virginia.gov/vbwt/sites/flagpole-knob/): "Forest Service Road 85 towards the
   Flagpole Knob summit is remote, narrow, very steep, deeply rutted, and rocky. Only experienced
   overlanding/off-roading drivers should attempt this road." Not "4WD" in words, but an agency
   telling ordinary drivers to stay off it. 404/405 sit at the summit end; 403 is 0.9 mi up the
   Briery Branch end, the roughest part. The notes already say this, and the longer Switzer
   Lake/Union Springs approach from US 33 is described (by reviewers, not an agency) as easier.
   Drop all three under the Rapidan rule, or keep them because you added them knowing the road?
   **55 Hone Quarry Ridge** is on the same road (~0.5 mi up from Briery Branch Gap) and goes with them.

   **Answer (AWH 2026-10-21):** AWH drove to the three westernmost sites (55, 402, 403) in 2WD:
   kept with a caution line (road not always maintained or promptly repaired after washouts, may
   have deteriorated). The rest (406, 404, 405) appear to need 4WD: dropped. Long Run Road: from a
   video, #4-#6 (56, 57, 58) are 2WD-accessible via Little Dry River Rd: restored with the same
   caution; #1-#3 and 521 stay dropped (unconfirmed).


7. (AWH 2026-10-21: drop both; dropped via criteria_drops.py.) **Rapidan WMA, 438 (1253 Taylor Mountain Rd) and 440 (300 Cobblestone Row)** — DWR's Rapidan page:
   roads beyond the state-maintained part "are narrow and not maintained to VDOT standards and can
   be rough. A four-wheel drive vehicle recommended" (for 438: "Continue up the dirt road to the
   management area"). A recommendation, not the requirement that excluded RI East Beach. Keep both,
   or drop them for EKKO? (The page doesn't say which tract Cobblestone Row serves.)

6. (AWH 2026-10-21: has not stayed; the older A18 description was the source, and DCR now lists A18 at a 20-ft pad / 20-ft max vehicle - not suitable for EKKO. Downgraded to not waterfront, A18 sentence replaced.) **Bear Creek Lake SP (252, VA)** — your note: "There is one waterfront RV site (A18)" (stored
   lakefront). DCR's park page now says site 18 "is a tent only water and electrical site"; the
   seven Acorn E/W sites (1, 2, 3, 15-18) take equipment "up to 20 feet long" and "offer no view of
   the water"; "The only RV sites are RV 21, 24, 25, 28, 29, 30, 32, 34, 42, 44, and 45" (Black Oak
   and Chestnut loops), and Acorn is "the only campground by the lake". Did EKKO fit A18 when you
   stayed? If DCR has since made it tent-only, the entry comes down to not waterfront and the A18
   sentence goes (your 2026 closure dates are past too).

5. (AWH 2026-10-21: the site is gone; downgraded to not waterfront, note updated.) **Black Pearl Farms (757, SC Hipcamp)** — your note: "Waterfront RV site w/canoe $45+fees"
   (stored riverfront). Hipcamp's current listing sells three RV sites named "Farm View" and
   "Blue View" (the river "a short, easy walk away"); its riverside sites are tent-only. Is the
   waterfront RV site you booked still sold? If not, riverfront comes down to not waterfront.

4. (AWH 2026-10-21: been there, EKKO fits; kept, note says so.) **Manny Gordon Recreation Area (134, Pinchot SF)** — your note describes it without a size
   caveat. ReserveAmerica lists all three sites at "Max Vehicle Length: 16 ... suitable for
   tents and pop-up trailers" (20-25 ft driveways); DCNR's page says each has "parking for one
   vehicle with travel trailer". Did EKKO fit (or would it)? If not, it's a drop under the
   trailer-length rule.


## Answered (AWH 2026-10-20)

1. **Wolf Gap WV (492)**: go with recreation.gov. Fees written as $10 (a $20 Scan & Pay
   option too); AWH's no-fee note kept verbatim with a dated --Claude line.
2. **Little Fort VA (449)**: keep, as a general campground with an OHV side.

- **3. Red Haw (AWH 2026-10-20):** rewrite it. Standing rule: clearly published information on
  the campground's or agency's own site that contradicts older --AWH text may replace it in the
  note. Done: site count 76/61 -> 51/41, cutoff 2-days-prior -> 10 pm day of arrival, FCFS cash
  option removed (DNR: 'a reservation is required'; fcfs -> never). Weekend minimums kept (not contradicted).

## 14409 Ridge Manor Campground (FL, p3-31) — keep or drop?
55+ RV and mobile-home park; "units for sale", a resident application for stays of 6+ months,
seasonal/yearly lots. Nights ARE sold (claimed RoverPass, $50-55 for June 2027 — at the gate line),
but no daily rates on sale for January 2027. Kept for now and marked mostly long-stay: test 5
(sells homes) depends on whether the park itself sells the units or residents do.
- **AWH 2026-10-21: drop.** Done.

## 4774 Kelly's RV Park (FL, p3-35) — keep or drop?
"Kelly's RV/MH Park" under Fla. Stat. 513 and 723: 72 RV sites and 20 mobile homes, monthly RV rent
with eviction rules, and "Owner reserves the right of approval or disapproval of all renters"; "a
personal vehicle is mandatory". But it posts a $40 daily rate "perfect for those passing through"
and books by phone/form with a card. Kept: the approval clause reads as a blanket park rule, not an
application for a night (test 2). Say drop if you read it the other way.
- **AWH 2026-10-21: keep.**

## 556 Periwinkle Park (Sanibel, p3-38) — keep or drop?
$65-70 a night (no gateway; nearest Everglades NP 93 km) — passes the price gate only on your
--AWH note. But it also sells ~10 lots ($45k-100k) and permanent residences ($9-10k/yr), which is
long-stay test 5 ("sells homes or lots"). Nightly camping is still sold to travellers. Kept pending you.
- **AWH 2026-10-21: keep, for its proximity to a family home** (named price-gate exception, like Fort Myers / Pine Island KOA 14882).

## 4814 Williams Landing Campground (Leon Co., Lake Talquin, p3-40) — still a campground?
Leon County's Park Index lists only a boat ramp, grill, picnic area, restroom and fountain there; its
WebTrac reservations list campgrounds at Coe Landing and Hall Landing only, and a Williams Landing
campsite search returned nothing (Coe Landing returned 20). The campsite page still mentions a
Williams Landing map and bed tax. Kept for now (website now the Park Index); drop if it's gone.
- **AWH 2026-10-21: drop.** Done.

## 4731 Big Scrub Campground (USFS Ocala NF) — off-road rule
A 46-site Forest Service campground (pull-throughs, drinking water) that rec.gov calls "perennially
popular with off-road vehicle enthusiasts", with a trailhead inside giving "riders campsite-to-trail
access" to the 47-mile Ocala Centennial Trail; most of its notices are ORV regulations. I read it as
a general campground with an OHV side (like Mack Lake ORV) and kept it. Say drop if it's a riders' camp.
- **AWH 2026-10-21: keep.**

## Fort Myers exception parks closed to short winter stays (14869 Lakes RV, 14877 Sanctuary, 14868 Orange Grove)
- **AWH 2026-10-21 rule: a peak-season long-stay minimum is OK if it applies only in peak season, lasts no more than 3 months, and the note says so.** Lakes RV (Jan-Mar) kept with a note line; Sanctuary (90-night minimum Nov through at least mid-April) and Orange Grove (sells homes; no Dec-Mar nights) dropped.

### 14869 Lakes RV — 90-night winter minimum
Online, every RV rate for a January-March arrival needs 90 nights (four winter dates checked);
single nights sell April-December ($65-120), and lakesrv.com posts winter daily prices anyway.
It calls itself an extended-stay community and sells annual sites. It's in your Fort Myers
family-proximity exception, which is a price exception; the standing-minimum rule would drop a
park whose winter is closed to short stays, but winter is when you'd be visiting. Kept; minimum
recorded in booking.min_stay. Say drop if winter-only-long-stay should exclude it.
- **Settled 2026-10-21 (AWH, peak-season minimum rule, feedback_minimum_stay): kept** - Jan-Mar is within 3 months; PEAK-SEASON MINIMUM line and booking.min_stay are on the entry.

### 14877 Sanctuary RV Resort — 90-night in-season minimum (you confirmed it 2026-10-10)
November and January arrivals sell only 90-180-night terms ("90 Night min"); single "Summer Daily"
nights ($55-63, summer/early autumn) only. Kept; minimum recorded.

### 14868 Orange Grove RV Park — sells homes, no winter nights online
Titled "55+ RV & Manufactured Homes", featured homes at $34,900 and $14,900; Campspot sells
November and April nights at $74-84 but offers no December-March nights at all (1, 7 and 31-night
queries). Outside the exception this is the Ridge Manor rule (drop). Kept pending you.

### 4822 Neals Landing (Jackson County, on Lake Seminole)
No official page says there is camping: the county lists it only as a boat ramp/landing, USACE's
Lake Seminole camping list omits it, and aggregators disagree (one review: "closed for a while").
It was added on satellite evidence. Kept; drop if you'd rather not carry it unconfirmed.
- **AWH 2026-10-21: drop.** Done.

## 809 Sullivan's Camp Cacapon (WV, private) — is RV camping an afterthought?
One full-hookup RV site ($85, over the gate; no gateway within 40 km, Shenandoah 74 km) plus a $40
self-contained "boondocking" spot in an unlevel upper parking lot with no amenities ("We do not
charge per rig"), beside glamping, tent sites, a wedding/event venue and 65-guest whole-campground
rentals. No pets; every reservation non-refundable. The $40 lot keeps it under the price gate on
paper. Kept for now; I'd lean drop.
**Answered AWH 2026-10-21: drop.** Done.

## 869 North Bend State Park vs 50 River Run (WV) — overlap — ANSWERED 2026-10-21: narrow 869 to Cokeley (done)
869 "North Bend State Park" describes both campgrounds (77 sites = River Run 49 + Cokeley 28), while 50 is River Run itself (2.6 km from 869's pin). Narrow 869 to Cokeley Campground (re-pin it there), or keep both as they are? No trips reference either.

## 509 Beckys Creek WMA (WV) — designated sites, or a parking lot? — ANSWERED 2026-10-21: wma (done)
Set to `state` on 2026-10-01 ("designated sites"), from the --AWH note "Camp in designated sites only". Phase 7 (p3-58) found nothing new. WVDNR's District 3 page says only "Camping in designated areas only", and its map shows two Hunter Access Parking lots and no campsites; stream fords can cut off the inner lot. Under the wildlife-agency rule that reads as parking-lot camping. Should it become `wma` (hidden by default), be dropped, or stay `state`?

## 515 / 516 / 499 Dolly Sods boondocking sites #1-#3 (WV) — inside the 300-ft roadside camping ban? — ANSWERED 2026-10-21: KEEP (AWH has driven past them: unpaved driveways lead to clearings away from the road)
Monongahela Forest Order 21-94 prohibits "Camping within 300 feet of Forest Road 19 and/or Forest Road 75, excluding the Red Creek Campground" in the Dolly Sods Wilderness and Scenic Area. OpenStreetMap puts all three pins on those roads (515 and 516 on FR 75, near Bear Rocks; 499 on FR 19 from the Jordan Run side), and 516's --AWH note says "roadside wooded sites". The verifier couldn't see the order's boundary map, so it's unconfirmed whether the pins fall inside the covered area, and no FS page designates these sites. Keep them, move the pins to sites you know are 300+ ft off the road, or drop them?

## 815 Harpers Ferry Campground (WV, River Riders) — 11-ft tunnel on Bakerton Rd — ANSWERED 2026-10-21: EKKO is under 10.5 ft, so it fits; keep
River Riders' booking notes warn of a "1 way narrow tunnel with 11' max height in Bakerton Rd". Is EKKO over 11 ft, and if so, is there another way in? Everything else passes: four RV site classes with 30/50A full hookups, $39.99-49.99, River View sites rated 20-25 ft.

## 1220 Sunny Glen Farms / 1223 Triple L (WV, Salem) — no posted nightly rate — ANSWERED 2026-10-21: drop both (done)
Both have a working site with a phone, Google 4.4-4.5 over 22/46 reviews, and RV Life 4*/$$, but no posted nightly rate. Sunny Glen has only a "Get a Quote" form with "City Utilities Included"; Triple L says "Daily, Weekly, and Monthly rates available!" and leads with "Nurses welcome!" / "Oil & Gas Workers Welcome". Both lean workforce. Keep, or drop on long-stay test 2 (nights not visibly for sale)?

## 517 Squirrel Gap Road Parking (WV, GW NF) — camping in a developed parking lot? — ANSWERED 2026-10-21: drop (done)
Your entry: "large paved parking lot just off of US-48". The George Washington & Jefferson NF's general-prohibitions order 08-08-00-23-3 (in force to 2028-08-30) prohibits "Camping in or within 300 feet of any developed parking area or boat ramp", and the forest's dispersed page says no camping "in the vicinity of ... trailheads". No FS page designates the lot; only Campendium/The Dyrt list it. Squirrel Gap campsite #1 (401) is ~190 m up FR 344, outside the 300-ft buffer, and the five FR 344 sites stay. Drop 517? (I'd drop it.)

## 1454 McCann Campground (Village of Greenport, NY) — mostly seasonal?
The village sells a $4,850 season and $800-865 months beside a $63 daily rate, and its 2026 map (https://villageofgreenport.gov/wp-content/uploads/2026/06/Campground_Rules_Fees_and_Map-v7-6-25-2026.pdf) labels only site 31 "TRANSIENT" among the 35 RV-field sites; nightly stays are by a request form. The map is also headed "TENTS • RVS • DRY CAMPING ONLY" (hookups now recorded as none). The long-stay five tests are written for private parks; on test 4 (1 site in 10 nightly) this one would fail if the map's labels are the count. Keep it (municipal, North Fork, rare spot) or drop? I'd lean keep with a "mostly seasonal" note line, since no page says the other 34 sites never sell nights.
**ANSWERED 2026-10-24 (AWH): drop** — one nightly site reads as a trial spot for prospective seasonal renters, not a campground for travellers (long-stay test 4). Done.

## 1473 Cayuga Wine Trail Campground (Ovid, NY, Campspot) — does EKKO book as a "Van"?
Its Campspot site types: $45 "Tent or Small RV Site" (max 25 ft, shared water, no electric; RV types Pop-Up/Van/Truck Camper/Tent - no Motorhome), $60 Water/Electric (also no Motorhome), and the first type that lists Motorhome is the 30A full hookup at $65 ($68 list). No gateway within 40 km (Rochester 86 km), never stayed. If EKKO (Transit-chassis) books as a Van, the $45 site makes it pass the gate; if it must book as a Motorhome, $65 is over and it drops. Which?
  - Same question at **1518 Rancho Pines** (Chestertown, NY): Campspot's only RV type ($49) accepts Fifth-Wheel/Pop-Up/Travel Trailer/Truck Camper/Van, no Motorhome; no other type lists Motorhome at all, so it may not be bookable online in a motorhome. Kept at $49 for now.
**ANSWERED 2026-10-24 (AWH): EKKO books as a MOTORHOME** wherever a park offers both (AWH was turned away from a "van" site at Fort DeSoto that EKKO fit). Cayuga dropped ($65 over the gate, no gateway). Rancho Pines 1518: re-asked below (Campspot offers no motorhome type at all).

## 497 Mower Tract Dispersed Camping (WV, Monongahela NF) — pin on a high-clearance road?
The Forest Service road layer puts the stored pin on FR 227C "Reigle Overlook", maintenance level 2 "HIGH CLEARANCE VEHICLES / Road, Not Maintained for Passenger Car"; the main road FR 227 is level 4 (passenger car). Your note says reviews report no problems for 22-25 ft trailers. Re-pin to a site on FR 227, keep as is, or drop under the high-clearance rule? (I'd re-pin if you know which sites sit on FR 227.)
- **Narrowed by the 2026-10-22 rig-length rule:** the Forest Service's own road layer calls FR 227C a high-clearance road, so "keep as is" on the strength of reviews is out. That leaves re-pin to a site on FR 227, or drop.
- **AWH 2026-10-22: re-pin to FR 227 near the FR 227C junction.** Done: 38.5705,-79.9331 (on 227C, 7 m from the junction) -> 38.56995,-79.93386, on FR 227 (level 4, passenger car) 49 m south-west of the junction, per the USFS EDW road layer.

## 258 Falls Lake State Recreation Area (NC) — narrow to one campground?
The entry is the whole SRA and its pin sits on no campground (0.8 km from the Hwy 50 boat ramp; Rolling View 3.1 km, Holly Point 4.0 km). Your note ("Wooded campground with multiple lakefront RV sites") fits either. Rolling View: 115 sites, 80 electric, Loop A year-round. Holly Point: 158 sites, 89 electric, closed for wastewater work until 2026-11-16. B.W. Wells and Shinleaf are hike-in/group only. Narrow this entry to Rolling View (or Holly Point) and re-pin, and add the other as its own entry? Which one did you mean?
- **AWH 2026-10-22: split** (rule: split a park into its campgrounds that sit at separate places, ~1 km+ apart with their own entrance; only when phase 7 runs into one). Queued as a split job after p3-125.

## 146 Jordan Lake State Recreation Area (NC) — split into its campgrounds?
Same shape as 258 Falls Lake: the entry is the whole SRA and the pin (near the Visitor Center) is at none of its three family campgrounds - Crosswinds (182 sites, year-round, 50A in Areas B/C, 1.7 km), Parkers Creek (250, 2.2 km) and Poplar Point (579, the largest, 1.2 km). Your note ("Many lakefront campsites") fits all three. Split into Crosswinds + Poplar Point (+ Parkers Creek), each pinned at its own campground? I'd do all three.
- **AWH 2026-10-22: split** (rule: split a park into its campgrounds that sit at separate places, ~1 km+ apart with their own entrance; only when phase 7 runs into one). Queued as a split job after p3-125.

## 4256 Pride RV Resort (Maggie Valley, NC) — membership resort that also sells nights
Park rules: "new sites and amenities are funded through new membership sales" (no soliciting memberships); rate sheet has member/affiliate rates (Coast to Coast, AOR/RPI/Enjoy America) and "Pride Members" discounts. It also sells public nightly sites ("Open To The Public", $65, phone booking; 3-night holiday/October minimum). The 10-14 rule excludes membership/sales-pitch parks; you kept it earlier as a GSMNP-gateway park (28 km) for price. Keep or drop? (I'd drop it as a membership park, since nightly guests are what the membership sales are pitched at.)
**ANSWERED 2026-10-24 (AWH): drop as a membership park.** Done.

## 4298 Bannister RV Park (Clayton, NC) — background question on the booking form
Posts $60 nightly (Raleigh gateway 17 km) alongside weekly/monthly ("Long Term Stays", $825/month incl. electric). The only booking path is a reservation REQUEST form asking "Have you ever been convicted of a felony?" and the camper's model year. Long-stay test 2 forbids a background check, but only for a park that is long-stay in character, and the share of nightly sites isn't published. Keep (nights posted with a phone) or drop (the form is a resident screen)? I lean keep with a note line.
**ANSWERED 2026-10-24 (AWH): keep with a note if it passes everything else.** It does (Raleigh gateway 17 km, site + phone, test 4 passes by default); SCREENING note line added.

## 4314 Whippoorwill Campground (Beulaville, NC) — horse camp?
Its Facebook page: "Whippoorwill Campground is your horse trail destination!"; Onslow County tourism: "the Equestrians' home away from home". Only directories call it a general campground (~100 sites with water/sewer). Google 4.6/51, phone 910-915-9854; no website or rate; RV Life $$. Keep as a general campground, or drop as horse-oriented? (I'd keep it unless someone confirms non-horse campers are turned away, since horse-only is the exclusion.)
**ANSWERED 2026-10-24 (AWH): keep only with clear wording that horses are not co-located near the non-horse camping.** None found (its website is now a parked domain; a Google review: 'Lots of horse activities mixed in nearby'). Dropped.

## 4229 Yates Place Camp and 4225 Sunburst Campground (NC Forest Service) — tent-only now?
- **4229 Yates Place (Uwharrie NF):** the Forest Service page calls it "an attractive destination for tent camping" and never mentions RVs; only TheDyrt/Hipcamp reviews describe parking an RV at the drive-up sites. Free, primitive, vault toilet, no water.
- **4225 Sunburst (Pisgah NF, NC-215):** FS "nine primitive campsites" with "tent pads"; rec.gov "Tents must be on the gravel"; the site catalog lists no equipment or length.
Neither page says "tents only", and both have drive-up gravel sites. Keep both (my lean: keep Sunburst, drop Yates Place unless you know RVs use it), or drop as tent campgrounds?
- **Settled by the 2026-10-22 rig-length rule (docs/campground-curation.md): keep both.** Neither agency gives a length or says tents only, so the agency is silent. A dated review caveat goes in each note if a review from the last 3 years reports the reviewer's own 23-ft+ rig fitting.

## 3852 Hillside Campground (Evart, MI; was "Kit's Hillside Camp & Cabins") — seasonal and for sale?
Its domain is dead and Google's website link is an unrelated spam domain; Google lists "Hillside Campground", 4.9 stars / 55 reviews, phone 231-734-2643 (presence passes, RV Life $$). But Crexi/BizQuest sale listings (undated, $1.4M) describe a 20-acre SEASONAL park with 45 sites and 5 cabins, operating about four months a year, and there is no posted nightly rate or booking engine (RV Life reviews 2019/2024 paid ~$35-40/night). If it is seasonal in character it fails long-stay test 2. Keep, or drop? (My lean: keep on the nightly-paying reviews, unless you'd rather call 231-734-2643.)
**ANSWERED 2026-10-22 (AWH): keep** — multiple Google reviews describe stays of one night or a weekend, so it sells nights (not long-stay in character).

## 3984 Mason County Fairgrounds Campground (Ludington, MI) — still sold to the public?
The operator's only camping page now offers just the 2026 Western Michigan Fair week registration ($150/week, exhibitor rules); nothing on masoncountyfairgrounds.com (read 2026-10-22) says public nightly camping is sold outside fair week, though an earlier read said it was open year-round except fair week and a big horse show. RV Life 5*/$$. Run by the fair association, so now `private`. Keep pending a call (231-843-8563), or drop as fair-only?
**ANSWERED 2026-10-22 (AWH): drop.** Done.

## 3826 Gilmore Car Museum Campground (Hickory Corners, MI) — per-person museum admission each night
General nightly camping open to the public Apr 1 - Oct 31 with online booking (not event-only). Sites $20 (no electric) to $50 (50 A). But every guest must buy museum admission for EACH night camped: $20 per adult, $25 on car-show days (gilmorecarmuseum.org, read 2026-10-22). One adult on the cheapest site pays $40/night; two adults $60. No gateway within 40 km (Grand Rapids 62 km), no stays. Mandatory per-night fees count toward the US$50 line, so for two adults it is over. Keep, or drop? (My lean: drop — it's over for any family of two, though you do get the museum.)
**ANSWERED 2026-10-22 (AWH): drop.** Done.

## 3924 Upper Peninsula State Fair Campground (Escanaba, MI; Delta County) — every stay by application
The fairgrounds sell general nightly camping outside the fair ($40 "General Non-Fair"; 470 sites, 120 full hookup; fair week Aug 15-23 is weekly only at $300), so it is not fair-week-only like the dropped 3984 Mason County. But every reservation goes through a "Non-Fair Special Event Camping Application" that asks which event you're attending ("Other – please specify" allowed) and is confirmed by invoice "upon acceptance" — no instant booking, and no camping season stated (upstatefair.net, read 2026-10-22). Keep, or drop as event camping? (My lean: keep — public nights are sold at a posted rate.)
**ANSWERED 2026-10-22 (AWH): keep**, with a note that the application process is probably too slow for a last-minute stay. Done.

## 3858 Bird Creek RV Resort (Port Austin, MI) — "Campers must be less than 10 years old"
Huron County's listing says Bird Creek requires campers under 10 years old (no pop-ups or tents). Is EKKO under 10 years old? Otherwise it passes as an ordinary private park: Google Maps open, 4.4 / 31 reviews, phone 989-370-2366, RV Life $ tier (Facebook only, no posted rate or engine). Its long-stay character is unclear: a county EDC page calls it a "new seasonal RV resort", while a 2023 trade article says most sites are for daily camping. (My lean: keep if EKKO qualifies, drop if not.)
**ANSWERED 2026-10-22 (AWH): EKKO is a 2023 model year**, so it qualifies: keep, with the rule in the note.

## 420 Culhane Lake State Forest Campground (Luce County, MI) — "tent and small trailer use"
- **AWH 2026-10-22 (after the rig-length rule): agency boilerplate is silent, not vague** - 99 of 115 MI DNR state forest pages carry the same phrase. Kept; no qualifying review was found anyway (ParkAdvisor's 30-ft TT review is from 2020).
The DNR describes the 15 sites as "for tent and small trailer use", posts no length limit, and says nothing about County Road 500's surface (29 mi from Newberry via M-123 and CR-500). Your note ("Several sites right on the lake") is kept; no stays recorded. Does EKKO fit, or did you note it without seeing it? (My lean: keep — "small trailer" with no stated limit isn't a cap under 23 ft — unless you know the sites are short.)
**ANSWERED 2026-10-22 (AWH): keep while it has a phone (DNR 906-492-3415), with a note to call about fit.** Done.

## 1518 Rancho Pines Campground (Chestertown, NY) — no motorhome site type on Campspot
Campspot's only RV type ($49, full hookup) accepts Fifth-Wheel/Pop-Up/Travel Trailer/Truck Camper/Van and not Motorhome; no type lists Motorhome. The operator's page (still headed "2023 Season") says nothing about rig types, and lists dry ($30) and water/electric ($38) sites that aren't on Campspot. Booking online would mean booking as a Van, the Fort DeSoto risk. Keep with a "book by phone (518-494-3645) and say it's a motorhome" note, or drop? (My lean: keep with that note — nothing says motorhomes are refused, and the phone settles it.)
**ANSWERED 2026-10-24 (AWH): keep with a note.** BOOK BY PHONE note line added.

## 3931 Angel Cove Park (Branch County, MI) — mostly seasonal? (p3-127, 2026-10-25)
**ANSWERED 2026-10-25: drop** (applied via criteria_drops.py).
The county page: "The park has a continual waiting list for waterfront sites with many of the park residents returning annually to well-maintained and highly personalized lots." It posts no nightly rate, no season and no booking method (phone 517-278-8541 only); a directory reports $40/night (June 2025). Long-stay test 2 fails if the park counts as long-stay in character, but it's a county park and the count of nightly sites is unknown (the 60 pull-throughs may be the transient side). Same shape as 1454 McCann, which you dropped. Keep or drop?

## 3756 Mack Lake ORV Campground (Huron-Manistee NF, MI) — ORV staging camp or general campground? (p3-141, 2026-10-25)
**ANSWERED 2026-10-25: keep** (a lakeside family campground with ORVs barred inside it; the trailhead is a separate area).
Toward staging camp: the name; FS "The campground is primarily used by ORV trail riders", activities "OHV Camping / OHV Trail Riding"; rec.gov "With an ORV trailhead located within the campground... a popular location for ORV trail riders". Toward general campground: 41 designated lakeside family sites (24 reservable), a day-use area with buoyed swim area, picnic tables and grills, carry-in boat access; the FS lists the Mack Lake ORV Trailhead as a separate recreation area; rec.gov "ORVs may not be used within campgrounds." Your rule: OHV staging camps out, a general campground with an OHV side stays. Keep or drop?

## 4018 St. James Township Campground (Beaver Island, MI) — keep a campground reached only by car ferry? (p3-149, 2026-10-25) — ANSWERED 2026-10-26: KEEP, ferry details in the note (done)
Drive-in once on the island (17 sites, $20/$30, Firefly online booking, 8 sites take 25-28 ft). The Beaver Island Boat Co. car ferry from Charlevoix (Emerald Isle only: 13'6" height, 46-ft length, 50 tons GVW, vehicle reservation by phone required) would take EKKO. 2026 vehicle fare "over 7'6" tall, 10' long & above" $110.41+ one way ($220.82+ round trip; call with dimensions for an exact price) plus $33.50 per adult each way. Keep or drop?

## 587 Cypress Glen Campground (Withlacoochee SF, FL) — lakeview for its one lake-view site? (wf-fl-1, 2026-10-26) — ANSWERED 2026-10-26: lakeview, note says only site 47 qualifies (done)
Your note: "in a forested setting, not directly on a lake or river" (entry: not waterfront). The Florida Forest Service's ReserveAmerica page marks one of 34 sites, RV site 47, "Type of View: Lake" (the rest "Woods"); it sits ~35-45 m from Silver Lake, high above it on a bluff, under canopy. That would make the entry lakeview (still not "on the water"). I kept your not waterfront. Change to lakeview?

## 266 Big Bend (Monongahela NF, WV) and 490 Watoga SP - Riverside (WV) — keep your riverfront? (wf-wv-1, 2026-10-26) — ANSWERED 2026-10-26: riverview for both (done)
Your notes: Big Bend "sites adjacent to the water"; Watoga Riverside "several sites back up to the river". Both are riverfront on your word, and both stay riverfront unless you say otherwise. The re-audit found nothing on the record to back either one up:
- Big Bend: recreation.gov tags no site as near water, the river-loop site photos show only woods, and the Forest Service says the river is "200 feet from campground". Under the trees, the pads plot ~25-35 m from a side channel and 60-100 m from the main river.
- Watoga Riverside: the state parks' booking system tags ~24 sites "Riverview" and none "Riverfront" (the same system does use Riverfront at North Bend). A wooded bank strip ~35-45 m wide separates the south loop from the Greenbrier.
Do you remember RV pads right on the bank (keep riverfront), or should either drop to riverview?

- **2628 Trailing Edge Park, Limon CO (p3-163, 2026-10-27):** passes your five long-stay tests ($45/night quoted for a Class C, nights booked online with a 1-night minimum, 5 of 37 sites open for a November night), but the operator's own rules are written for monthly tenants (rent due on the 1st, winter skirting), and it is a gravel lot with no office, restrooms or showers. Kept. **ANSWERED AWH 2026-10-27: keep; the note says only what the park states ("nightly and monthly stays").**

- **2596 Four Seasons River Inn & RV Park, Delta CO (p3-165, 2026-10-27):** advertises "short term and seasonal lodging", but its booking engine sells only motel rooms and tent sites, no RV rate is posted (price rests on RV Life $$), and recent Google reviews (3.2/105) describe month-long stays and long-term renters. Kept for now; drop under long-stay test 2 (nights not visibly for sale), as 2595 / 3931? **ANSWERED AWH 2026-10-27: drop.**

- **2521 Coffee Pot Spring (CO, p3-174, 2026-10-28):** missing from the White River NF's campground list and 2026 operating-dates sheet; Campendium lists it as dispersed. Kept with a dated caveat. Drop it as no longer a campground, or keep until the district confirms? **ANSWERED 2026-10-28: keep with the caveat (AWH).**

- **2486 Golden Horn Designated Camping Area, Silverton CO (p3-177, 2026-10-28):** no FS page of its own. The FS says FR 585 dispersed camping is "allowed only in designated camping areas which include Anvil, Bear and Sultan" (Golden Horn not named); the San Juan Mountains Association (an FS partner) lists "Golden Horn on the left at 2.6 miles" among "4 camping areas with outhouses". One open dirt area with vault toilets, no numbered sites; FR 585 is 2WD to here. Kept for now. Keep as an agency-designated area (the outhouse and the partner listing), or drop as not named by the FS? **ANSWERED AWH 2026-10-28: keep with a caveat.** Status line added to the note.

- **13172 Lake Fork Campground (Conejos River), CO (p3-180, 2026-10-28):** the Rio Grande NF conditions page (Oct 2026 storm) says "FSR 250 between Stunner to Highway 17 has damage - 4WD is recommended" - that is the only access road. Kept with a dated caveat because it is storm damage, not the road's normal state. Drop under the 4WD rule, or keep with the caveat until the repair? **ANSWERED AWH 2026-10-28: keep with the caveat** (all four). (p3-182: the same applies to 2530 Mix Lake, also on FSR 250 below Stunner - same caveat.) (p3-188: and to 2532 Spectacle Lake and 2534 Stunner - Stunner's other approach, FR 250 between the Alamosa Guard Station and the Science Camp, is called impassable - same caveat.)

- **2487 Little Molas Lake Campground, CO (p3-180, 2026-10-28):** no FS campground page exists (not among San Juan NF's 30 listed campgrounds or its SW Colorado Campground Guide); the agency mentions only FR 584's season ("Little Molas Lake 6/1 11/30") and a trailhead parking area. Campendium (2025-09-09) describes 10 sites with gravel pads, a 43-ft fifth wheel fitting. Designated sites can't be shown from an agency source. Keep (you may know it), or drop as an undesignated dispersed area? **ANSWERED AWH 2026-10-28: drop.** Done.

- **13174 North Fruita Desert (18 Road) split? (p3-183, 2026-10-28):** the BLM campground has an Upper unit (host, loops A-D) and a Lower unit (loops E-M, ~39.308,-108.704) ~2.9 km apart on 18 Road, each with its own loops; recreation.gov sells them as one facility (274413). Under the split rule (separate places ~1 km+, own entrance) it qualifies on distance; split into Upper/Lower entries, or keep one entry pinned on the Upper unit? **ANSWERED AWH 2026-10-28: keep one entry.**

- **2343 Sleeping Elephant (CO, p3-187, 2026-10-28):** the campground page gives parking lengths of 15-30 ft and says it "will not accommodate larger RVs"; the Arapaho-Roosevelt status table lists Max Spur 20'. Kept on the 30 with a caveat in the note. Drop it if you read the table as the current figure. **RESOLVED (AWH 2026-10-28): keep** - photos show at least a few sites fit EKKO; reviews say sites are short and unlevel, so the note says to have a backup plan.

- **2574 Swinging Bridge (CO, p3-188, 2026-10-28):** the campground sits beside Browns Park's historic Swinging Bridge over the Green River - single lane, 20-ton limit, 8 ft 6 in at its narrowest. What is EKKO's width (mirror to mirror)? Kept meanwhile, with the bridge figures in the note. **RESOLVED (AWH 2026-10-28): keep** - fits with the mirrors folded (EKKO body ~7 ft 3 in, ~8 ft 1 in with mirrors out).
- **2292 / 2293 Sylvan Lake SP, Elk Run and Fisherman's Paradise (CO, p3-188, 2026-10-28):** two loops of one park; nearest sites ~70 m apart, one shared park entrance, centroids ~230 m apart. Under the split rule they would be one entry. Merge them (one id retired), or leave as two? Both pins were ~7 km off and are now fixed. **RESOLVED (AWH 2026-10-28): merged** into 2292 "Sylvan Lake State Park" (42 sites, lakefront from Fisherman's Paradise, pinned at Elk Run); 2293 retired in removals.json.

- **2572 Tom Bennett (CO, p3-189, 2026-10-28):** same shape as Sleeping Elephant but tighter: the campground page says "parking length ranges from 15 to 25 feet" and the older facility "will not accommodate larger RVs"; the ARP status table lists Max Spur 20'. Kept with the backup-plan caveat. Drop it if 25 ft at best is too tight. **ANSWERED AWH 2026-10-28: keep with the caveat.**

- **2483 Ute (CO, p3-190, 2026-10-28):** recreation.gov notice says the gravel spurs fit "an extended cab pickup truck size (approximately 20 feet in length)"; the FS page says max RV 35 ft and the site catalog lists 28-62-ft driveways. Kept with a backup-plan caveat. Drop if you trust the 20-ft notice. **ANSWERED AWH 2026-10-28: keep with the caveat.**
- **2541 Trujillo Meadows (CO, p3-190, 2026-10-28):** the FS page calls FR 118 a "4WD Forest Road" in its trail paragraph (Los Pinos trail access); the campground directions use 2.1 mi of FR 118 with no 4WD wording. Kept. Is the stretch to the campground 2WD? **ANSWERED AWH 2026-10-28: keep with a caveat.** Road line added to the note.

- **2377 Willows (CO, p3-191, 2026-10-28):** the White River NF 2026 operating-dates table lists a 20-ft maximum site; recreation.gov's catalog shows roadside pull-outs of 30-93 ft and one 25-ft pull-through, and imagery shows open gravel pull-outs (the table gives Prairie Point the same 20, so it may be a default). Kept with a backup-plan caveat; max_rig_ft stored as the agency's 20. Keep or drop? **ANSWERED AWH 2026-10-28: keep with the caveat.**

- **208 Beartown State Forest (MA, p3-194, 2026-10-28):** your entry ("Limited number of RV spots"). ReserveAmerica now sells only one site EKKO fits: 001, the 25-ft universal-access site, which DCR asks you to book only if someone needs it or it is the last one left (003 and 004 are rated 20 ft; the rest are tent-only). Otter River was dropped for the same shape. Keep or drop? **ANSWERED AWH 2026-10-28: drop.** Done.

- **2629 Travel Port (CO, p3-169), 15565 Navajo (Tiffany) separate entry (add-co-1), 14881 Sun Retreats Estero Bay (FL):** asked in chat 2026-10-28. **ANSWERED AWH 2026-10-28:** Travel Port dropped; Navajo (Tiffany) stays separate; Estero Bay kept.

- **14374 Bear Branch RV Park (Twin City GA, p3-195, 2026-10-29):** no website, booking engine or Facebook page (old domain dead); presence rests on Google Maps alone (open, 4.8 from 39 reviews, phone 478-494-0094) and price on RV Life $$. Two Google reviews describe living there for months while working nearby; others describe overnight stays. Kept. Drop it as long-stay in character (no nightly rate posted = test 2)? **ANSWERED AWH 2026-10-29: keep, just barely.**

- **182 Cat Head Creek RV Park (Townsend GA, p3-198, 2026-10-29):** your entry (the note was only "RVLife 9.4/10 --AWH", now dropped as the rating field holds it). Recent RV Life reviews say "mostly permanent residence" (5/2025) and "a lot of full timers" (2/2026). The operator's site lists 24 sites and phone reservations but posts no rate; campers paid $50-55 in 2025-26 (right at the $50 line); no gateway within 40 km. That fails long-stay test 2 (no posted nightly rate or engine). Kept for now because it is yours. Drop? **ANSWERED AWH 2026-10-29: drop.** Done.
- **4601 Currahee RV Park (Toccoa GA, p3-198, 2026-10-29):** Facebook only (no website, no engine); "several long term folks" (7/2026), "a lot of full timers" (2/2025); campers paid $25-35 in 2026. Same shape as Bear Branch, which you kept just barely, but without Bear Branch's RV Life $$. Kept for now. Drop under test 2, or keep like Bear Branch? **ANSWERED AWH 2026-10-29: drop.** Done.

- **737 Duckett Mill (Hall County, Lake Lanier, p3-199, 2026-10-29):** your note says "Many of the 88 sites have 180-degree lake views", word for word the same as Bolding Mill's; the county's map lists 97 water/electric sites plus 14 primitive (111). Change 88 to 97 in your note, or leave it? (The site count on file is now the 97.) **ANSWERED AWH 2026-10-29: update it.** Done (88 -> 97 in the --AWH note).

- **4641 Scenic Mountain RV Park, Milledgeville (p3-203, 2026-10-29):** its website is down (scenicmountainrv.com doesn't answer). Kept: it's a Good Sam Park in the GS directory with phone 478-454-1013, and RV Life $$. One 2025 guest review says $60 (over $50 even at GS 10% off = $54; no gateway within 40 km). Keep, or drop until the site comes back / a call confirms the rate? **ANSWERED (AWH 2026-10-29): the site is live at scenicmountainrvresort.com (the stored domain was the wrong one) and Google reviews run to two weeks ago. Rates page: $50 back-in, $60 pull-through, 10% Good Sam/military off - passes on the back-in sites. Kept; website, fees, booking updated.**
- **4696 Sprewell Bluff River Ridge, Upson County (p3-203):** the stored pin is in woods south of the Flint with no pads visible; site lengths aren't posted and booking (Firefly) is behind a captcha. Kept as is (6 county RV sites, 30/50 A). Do you know where the RV sites sit, or that a 23-ft rig fits? **ANSWERED (AWH 2026-10-29): campground at 32.871252,-84.473533; Firefly quote for Jul 2027: six RV sites (1, 2, 3, 10, 11, 12), 42-80 ft, $45, 30/50 A + water. Re-pinned (~2.2 km), sites/fees/hookups set from the quote.**

- **4615 Inland Harbor RV Park, Darien (p3-206, 2026-10-30):** posts no rate ("CALL FOR ... RATES", cash or check, phone booking). Four 2026 RV Life motorhome reports say $55 (over $50, no gateway: Savannah 84 km); RV Life tier $$. Kept for now - keep, or drop on the camper reports? **ANSWERED (AWH 2026-10-30): drop. Dropped.**
- **4618 Jellystone Park Cochran (p3-206):** Campspot's 2027 rates are $51.45 Tuesday / $56.70 Saturday on every RV type (fall 2026 nights $49.50; the operator's page still says $45). Not a Good Sam Park, no gateway (Atlanta 183 km). Kept for now - $1.45 over on a 2027 weeknight; keep or drop? **ANSWERED (AWH 2026-10-30): drop. Dropped.**

- **4645 Spence Field Campground, Moultrie (p3-208, 2026-10-30):** the City of Moultrie runs it on the Sunbelt Ag Expo grounds ($35 30 A / $40 50 A since 10/2025). Every source is Expo-oriented - a Visitor/Exhibitor reservation form, an Expo holiday minimum, the Expo's lodging page. If it only rents around events it is out like Jim R. Miller Park. Kept for now; a call to 229-890-5425 would settle it. Keep or drop? **ANSWERED (AWH 2026-10-30): drop. Dropped.**
- **4697 Tally Valley County Park, Tallapoosa (p3-208):** neither Haralson County's recreation page nor the City of Tallapoosa's parks page mentions it; the only source is an undated n-georgia.com directory listing ($16 + tax, Apr 15-Dec 1, 770-574-2076); the Google Maps place has no phone or reviews and the campground can't be found on imagery. Kept for now (a dead web presence isn't proof it's gone) - drop, or keep pending a call? **ANSWERED (AWH 2026-10-30): drop. Dropped.**
- **4648 Sugar Mill RV Park, Thomasville (p3-208):** Good Sam Park, $40 nightly posted (passes). The operator serves "individual travelers ... as well as the seasonal and permanent residents"; the rules page is written for residents of "home lots" with park-model homes (blocked, anchored, skirted) and lets a resident "sell his or her home and leave it in the park" to a manager-approved buyer. The park itself advertises no homes for sale, and no count of homes vs RV sites exists. Kept for now - does it fail test 5 (home community)? **ANSWERED (AWH 2026-10-30): drop, for very poor Google reviews. Dropped.**

- **13201 Andrews Cove Campground, near Helen (p3-209, 2026-10-30):** recreation.gov lists no RV/motorhome equipment at any of its 10 sites. Trailers are permitted only at sites 3 and 9 (24 ft, though site 3's driveway reads 14 ft) and site 10 (16 ft); the other seven take tents, cars and pickup campers. So EKKO fits about one site and couldn't book it as a motorhome. Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): drop. Dropped.**

- **753 Blackwater Ranch, St. Marys River (p3-210, 2026-10-30):** your note ("Private primitive kayak-friendly sites right on the Saint Marys River.  --AWH"). The cheapest RV-allowed site is $44.84 from the host but $52.79 with Hipcamp's mandatory service fee ($54.58 with tax) - over $50; nearest gateway Jacksonville at 46 km (just past 40). RVs allowed (sites to 25/30 ft, a 34-ft hookup site); a May 2026 reviewer warns the gravel drive out of the gate is steep. Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): keep.**
- **4550 Bussey Point Campground, Thurmond Lake (p3-210):** recreation.gov permits only "Pop up" equipment on all 14 sites - no RV, motorhome or trailer, and no driveway lengths. Same shape as Andrews Cove. Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): drop. Dropped.**

- **4561 Lake Conasauga Campground (p3-211, 2026-10-30):** recreation.gov permits an RV (motorhome) only up to 21 ft, on 20 of 29 sites (trailers to 25 ft on 18); the FS page says "RV maximum length 24 feet". EKKO books as a 23-ft motorhome, so the catalog says no and the FS page says yes. Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): keep, with a tight-fit warning (rec.gov's campsite photos look closer to the FS 24 ft). Done.** **AWH 2026-11-02: flag sites within 2 ft of EKKO as tight on the Availability page. Done.**
- **4567 Low Gap Campground, near Helen (p3-211):** recreation.gov lists no RV/motorhome type at any of its 13 sites (trailers to 24 ft at four sites, 26 ft at one); unlike Andrews Cove, the Forest Service page says "the recommended size of a RV is 28 ft". Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): keep.**
- **755 Pragma Farms (p3-211):** your note ("Single full-hookup RV site on a 4-acre pond.  $60+fees/night.  --AWH"). The Hipcamp listing's access is set to "4WD recommended" (EKKO isn't 4WD; no trip here), and the price is $54-60 from the host, $63.83-69.83 with Hipcamp's fee - over $50, no gateway (Jacksonville 175 km). Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): drop. Dropped.**
- **13373 James Dykes Memorial Park (Dykes Landing), Bleckley County (p3-211):** a 2022 county ordinance allows free first-come camping (7 days in any 31) on an open gravel boat landing on the Ocmulgee - no marked sites, water or toilets. County-designated, but it's the landing lot itself. Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): keep with a caveat. Done.**

- **13203 Upper Chattahoochee River Campground, near Helen (p3-212, 2026-10-30):** recreation.gov lists no RV/motorhome type. Trailers are capped at 10 ft on most sites (14-16 ft on three), and only sites 15-16 - parallel pull-offs with 39-41 ft driveways - take a trailer of any length; sites 9-11 are tent/car only. The FS page gives no RV length. Closer to Andrews Cove (dropped) than Low Gap (kept). Kept for now - keep or drop? **ANSWERED (AWH 2026-10-30): keep, with a caveat that only two sites fit. Done.**

- **Bonefish Bay Resort, Marathon (Keys re-screen, 2026-10-30):** real and open (Google 4.3/333, phone 305-289-0565 matches its site), with 17 full-hookup RV sites, but no posted RV rate ("Call for Motel Room & RV Site Rates and Reservations"; its online engine sells only cabins). RV Life rates it $$$$. The presence rule accepts "an RV Life $ or $$" in place of a published rate, a limit that came with the price gate, which the Keys zone lifts. Does $$$/$$$$ count as the price indicator in the Keys? Recorded as a skip (no rate) for now; yes would make it an add, and the same for any later Keys park in that position. **ANSWERED (AWH 2026-10-30): yes, RV Life $$$/$$$$ counts as a price in the Florida Keys.**

- **Sugarloaf Key RV Resort & Cottages, Summerland Key (Keys re-screen, 2026-10-30):** the same park as Sun Outdoors Sugarloaf Key (ex-Lazy Lakes, 311 Johnson Rd), but Blue Water took it off the Sun Outdoors brand on 2025-04-15 and runs it independently; no source says whether Sun keeps a stake (its rules page is still a copy of Sun's). Added as not-Sun, since the skip is on brand. 7-night minimum for Dec 1 - Mar 31 check-ins, kept as time-of-year (Quartzsite precedent). $217.80 in season incl. $15 resort fee; lakefront on a 7-acre saltwater pond; Google 4.5/482. Drop it if you count a former Sun park as Sun. **ANSWERED AWH 2026-10-30: "Sugarloaf can stay" - kept (15583); a park that has left the Sun brand is not skipped as Sun.**

- **1249 Jackson County Fairgrounds, Wellston OH (p3-213, 2026-10-30):** the fair board's site ((740) 384-6587) publishes only fair camping - July 1-20, $550 for 19 nights, spots leased yearly with a waiting list - plus a "Halloween Campout". Nothing sources the note's $25/night, FCFS or year-round; one Campendium review (April 2024) reports full-hookup field sites at $15/$20, so some ordinary nights may exist, but no operator page says so. Same shape as Elbert County Fairgrounds (held). Keep with a caveat, or drop? **Dropped 2026-10-31 (AWH: a fairground stays only with a published rate).**
- **14295 Freedom Valley Campground, New London OH (p3-213, 2026-10-30):** passes the gates ($40 weekday / $50 weekend for 2, plus a $15 season membership charged once; Google 4.7/211), but its About page "invites men over 21 to join our diverse group of Seasonals" and its rules say "Absolutely no nudity in non-designated areas" - likely a men's clothing-optional campground, like Cedar Hills WI (skipped 2026-10-21). Bookings are by request form, closed for the season when read. Keep or drop? **Dropped 2026-10-31 under AWH's standing calls.**

- **1300 River Bend Family Campground, Caledonia OH (p3-214, 2026-10-30):** at the line on price ($50.00 weeknights on ResNexus, $55 Fri-Sat; Google 4.4/278; no gateway), but mostly seasonal: of 231 RV sites only the 16 water/electric sites (91W-106W) are sold by the night (7%); the other 215 are seasonal full-hookup lots. With its ~25 nightly primitive tent sites it is 41 of ~256 (16%). Every RV night is a 2-night minimum. Does long-stay test 4 (1 site in 10 nightly) count RV sites only (drop) or all sites (keep)? **ANSWERED AWH 2026-10-30: "River Bend Family Campground tent sites can count toward the nightly number" - kept (41 of ~256, 16%).**
- **15471 Shelby / Mansfield KOA (p3-214, 2026-10-30):** kept for now: the cheapest motorhome site is $49 on May and September 2027 weeknights but $66 on a June 2027 weeknight - over US$50 all summer. No gateway within 40 km, not a GS Park, Google 4.5/470. The gate has used the cheapest real RV night, which passes; say if a summer price over the line should drop it. **ANSWERED AWH 2026-10-30: "Shelby keep it".**

- **1231 Ross County Fairgrounds (OH, p3-218):** the fair's site says the campgrounds are 'available for rental throughout the year' at $30 a night (motion of May 1, 2024), but publishes no hookups and no way for a non-fair camper to book; hookups and ~200-site count come from directories only. Same family as Elbert County and Jackson County. Keep with a caveat, or drop? A call to 740-775-5083 would settle it. Meanwhile kept. **ANSWERED AWH 2026-10-31: keep** (a published rate + phone is enough for a fairground). Under the same rule: 1249 Jackson publishes only the $550 fair lease, 2647 Elbert reads CLOSED on every rate - neither has a nightly rate; re-asked. **ANSWERED AWH 2026-10-31: 1249 Jackson dropped; 2647 Elbert kept, marked temporarily closed.**
- **1240 Piedmont (OH, p3-218):** joins 1228 Atwood Lake: reserve.mwcd.org needs a human captcha pass for per-site rates, lengths and season. **Piedmont done 2026-10-31 from AWH's saved pages: 27 reservable sites, $39/$49 confirmed, lakefront -> not waterfront. Atwood 2026-10-31 from AWH's saved grid: 332 reservable, 294 take 23 ft, $27-99 confirmed. Lakefront kept: AWH read the map view and Area F (sites 604-702, all reservable, $27-43) is definitely waterfront. Closed.**

- **1274 Adventure Bound Pleasant View (OH, p3-219):** $44 midweek shows beside $85 on the same row, so it may be a promotion. If so the real night is $78-85 and it fails the price gate (no gateway, not a GS Park, Google 3.7/386). Kept for now. **AWH 2026-10-31: rates start at $79; dropped.**
- **14292 Bluegrass (OH, p3-219):** has an 'Extended-Stay RV Sites for Traveling Workers' page; nightly rates posted ($50, GS member $45), nightly share unknown. Kept; worth a look against the workforce exclusion. **AWH 2026-10-31: stays.**
- **597 South Bass (OH, p3-219):** island campground reached by Miller Ferry at about $124 round trip with two adults, on top of the site. Kept. **Settled by the Beaver Island ruling (AWH 2026-10-26: keep, ferry details in the note) - the note carries the Miller Ferry details.**

- **1299 Clinton Lake (OH, p3-220):** no posted rate, no booking engine; looks long-stay ('close-knit community', monthly and seasonal rates listed by others, packed settled rows, third-generation campers). If long-stay it fails test 2, and RV Life $$ doesn't stand in. Google 4.6/175; a call to 419-585-3331 would settle it. **AWH 2026-10-31: dropped, reviews so-so.**
- **14297 Hickory Lakes (OH, p3-220):** $45 posted, but rules are written for seasonal owners (shed limits, 2014-or-newer) with ~150 packed units; nightly share may be under 1 in 10. Kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**
- **1244 Friendship Park (OH, p3-220):** its page also lists Sam Kerr RV Campground ($35, 30/50A, sewer; call for availability), not located. Can't tell which cluster the pin is on, so split undecided. Kept as one entry. **AWH 2026-11-02: cannot find Sam Kerr either. One entry stays.**

- **1266 Kenisee (OH, p3-221):** 300 sites; only ~12-25 appear sold nightly (4-8%, no published count), 'settle for a season', sells RVs set up on site, reviews mention long-term residents. $50 posted, Google 4.6/188. Test 4 looks failed; a call to 440-466-2320 would settle it. Kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **1292 Shady Trails (OH, p3-222):** stored 'mostly seasonal' has no source; no operator page or booking site; only rate is Good Sam's undated 'From $35'. Google 4.5/79 reads like overnight use ('a couple nights', 'every weekend'). Kept for now as an ordinary park; on test 2 it would go. 937-393-5618. **AWH 2026-11-01: dropped, reviews suggest mostly seasonal with many permanent campers.**

- **1014 Malabar Farm (OH, p3-223):** ODNR: 'outfitted for equestrian camping', '15 sites designated for equestrian camping'; ReserveOhio site 001 says 'available to all campers', pads 43-60 ft, campers report 36-ft trailers. Horse camps are out, general campgrounds with horse sites are in; this is a horse camp that admits others. Recommend drop. Kept for now. **AWH 2026-11-01: dropped, no separate horse and general areas found.**

- **1313 Timashamie (OH, p3-223):** no posted rate, no engine; operator leads with 'SEASONAL SITES ARE AVAILABLE!', tightly packed lots; a 2023 camper paid $35 a night. If long-stay it fails test 2. Google 4.4/125. Kept for now; 330-525-7054 would settle it. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **1241 Village Green (OH, p3-223):** public $45 daily, but a 2025 camper says 'mainly populated with seasonal campers', some with moss on them; share unposted, test 4 unmeasured. Kept for now; 440-224-0310. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **14306 Walnut Creek (OH, p3-223):** a 7/2026 motorhome review (4 of 10, 'Will not return') opens with a warning about the road in, Blacksmith Hill, and RV Life's API cuts the text there. Read it before taking EKKO; EKKO is not 4WD. Other 2025-26 reviews, incl. a motorhome, raise nothing readable. Kept. **AWH 2026-11-01: dropped, reviews indicate mostly full-time residents.**

- **1242 Sally Buffalo (OH, p3-224):** village park, no published rate (only ~$450/month, WOSU 2015); WOSU describes oilfield workers with no two-week cap, a 2007 review says 3 of 4 areas are permanent; imagery shows three packed lots. Village page doesn't say it takes ordinary nights. Google 4.4/468. Evidence is old; recommend drop unless 740-942-3213 says nightly. Kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **14318 Big Bear Lake (OH, p3-225):** $40 posted, Google 4.7/187, but lease-based: numbered lease sites 1-335 with 'one camp site for the year', members sell campers and improvements on their lots, leaf-off shows packed trailers. Overnight blocks look like ~25-35 sites, near or under 1 in 10 by a rough map count. Recommend drop. Kept for now. **Dropped 2026-10-31 under AWH's standing calls.**

- **13345 Charles Mill (OH, p3-225):** Eagle Point (electric with spigots, sites 400-612) and Main Camp (mostly full hookup) have own entrances either side of the causeway, ~800 m across the water, ~1 km by road: right at the split line. Per-area rates sit behind the captcha. Left as one entry; pages saved from a browser would allow a split. **AWH 2026-11-02: saved the booking calendar: sites 400-612 $30-56, the rest $30-87; the engine doesn't name the areas. Split queued (split-9).**

- **14307 Sandy Springs (OH, p3-226):** site is behind a bot check, so nothing was re-read. Stored $45 is an October rate, riverview $50, riverside $65; a summer rate over $50 wouldn't show. Google 4.9/207. A look at sandyspringscampground.com rates, or a saved page, would settle the gate and the riverside row. Kept for now. **AWH 2026-11-01: keep.**

- **1373 AOK (IN, p3-226):** Google 3.7/219, well below RV Life 5*, and the only readable snippet says 'some maybe full time residents'. $35, daily/weekly/monthly. You judge reviews by what they say and most were blocked; drop if they read poorly. Kept for now. **AWH 2026-11-01: dropped, under 4 stars and borderline long-stay.**

- **13346 Seneca Lake (OH, p3-226):** Marina Point (199 full-hookup sites, own gatehouse on SR 313, 1.3 km across the water) would be its own entry if it sells nights. Stored text says seasonal-only from a search excerpt; imagery fits; engine is behind the captcha. Left out. **AWH 2026-11-02: nothing called Marina Point on the engine, which lists the park as Senecaville Lake. Stays left out.**

- **1371 Covered Bridge (IN, p3-228):** Google 3.9/61, mixed: small close sites, shower stalls without locks, 'need a mow', also 'peaceful, clean', 'inexpensive'. Rates page 404s; last posted 2021 $32 W/E, RV Life $$ avg $32. Kept; your call on the reviews. **Dropped 2026-10-31 under AWH's standing calls.**

- **1318 Elkhart County Fairgrounds (IN, p3-228):** run by the Elkhart County 4H Fair association; no page says county-run. Stored local unconfirmed. About 3 months blacked out in 2026. Kept under the fairground rule. **AWH 2026-11-02: unknown, leave as is.**

- **1086 Hardy Lake (IN, p3-228):** Wooster's on-water sites are $14 primitive, 'primarily to serve fishermen'; Shale Bluff is the main campground above the water. Does the entry's rating follow Wooster? **Resolved 2026-11-01 (wf-in-1): lakefront on site 155.**

- **1380 Robinson's Whitewater (IN, p3-230):** temporarily closed after the August 2026 flood, no reopening date. Owner's listing says 'daily, weekly, seasonal and permanent camping', a June 2026 camper says 'a lot of people live at the campground', imagery shows settled units; no posted rate, no engine. Long-stay test 2 fails if that is its character. Google 4.6/273, warm. Recommend drop; kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **15432 Richmond KOA (IN, p3-230):** passes at $45.89 only on 30-amp back-ins KOA calls 'Perfect for pop-ups', offered to a 23-ft motorhome search. Next is $54.11, then $67+; no gateway. Google 4.6/628. Kept for now. **AWH 2026-11-02: an engine-offered site counts. Kept at $45.89.**

- **1363 Old Mill Run (IN, p3-230):** $46.73, about 1 night site in 7. Newest review: '90% of the sites are used by what looks like full time residents... looks like a run down mobile home park'. Others warm; Google 4.5/280. Kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **1367 Walnut Ridge (IN, p3-231):** $50 at the line ($55 for 50-amp), Google 4.3/129. About 113 of 160 sites priced as seasonal (~29% left, by subtraction). Reviews: 'Mostly permanent sites. We were put right next to maintenance building', 'We will never return', 'Many of the sites appear to be long term guests'. Sits beside an RV dealership. Recommend drop; kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **1370 White Oaks (IN, p3-231):** $50 weekdays at the line, Google 4.5/179. Operator says bathhouses are in rough shape, laundry closed; a review says cold water only. Kept for now. **Dropped 2026-10-31 under AWH's standing calls.**

- **1369 Amishville (IN, p3-232):** no operator site (amishville.com parked), no operator rate, Good Sam 'from $31' undated. Recent reviews: 'very few full hook-up sites that aren't occupied by people living there full time'; 'monthly payers who live there'; 'Never, ever staying here again'. Google 4.3/259. If long-stay, test 2 fails. Recommend drop; kept for now. **Dropped 2026-10-31 under AWH's standing call (on the fence, mostly seasonal and iffy).**

- **1320 Johnson County Fairgrounds (IN, p3-233):** run by a member Fair Association; no filing found and nothing says who holds the grounds. Stored local left, same question as 1318 Elkhart. $30 passes either way. **AWH 2026-11-02: unknown, leave as is.**

- **1341 Lake Waveland (IN, p3-233):** pin moved to the loops in wf-in-3 (2026-11-01), value not waterfront; still no operator rate (camper report $30, undated). A call to 765-435-2073 would settle both. Kept. **AWH 2026-11-02: drop. Dropped.**

## 174 Blythe Island Regional Park (GA): your not waterfront, or lakeview? (wf-ga-1, 2026-11-01) — ANSWERED 2026-11-01: lakeview; RVs seen along the lakeshore in photos from across the lake (done)
Stored not waterfront rests on your note ("some sites may hav a water view, but this is not confirmed"). The county prices sites 1-13 as "Lakeview" at $45 against $42 for the wooded sites. Canopy hides the sites on imagery, so nothing confirms or refutes it. Recommend lakeview if you recall a view at the low-numbered sites; otherwise it stays.

## 4623 Lake Tobesofkee Claystone (GA): does the campground's own loop road block lakefront? (wf-ga-2, 2026-11-01) — ANSWERED 2026-11-01: yes; lakeview stays, rule added to the curation doc (done)
Sites 40-45 are sold as "RV WF"; the nearest is ~45-50 m from shore across the loop road and an open slope. Stored lakeview stays under the road-between rule. It would read lakefront only if a low-traffic loop road does not count.

## 725 Paulk Park (GA): does your lakefront stand under the new loop-road rule? (wf-ga-5, 2026-11-01) — ANSWERED 2026-11-01: AWH says lakeview, loop road; applied
Your note says "25 lakeside RV sites on a 10-acre lake", so the stored lakefront stays. On imagery the pull-through rows run ~40-65 m (east ends) to ~100 m (west ends) from shore across open lawn and the campground's loop road. Under your 2026-11-01 rule that would read lakeview, but you have been there and I have not.

## 597 South Bass Island (OH): does lakeview stand? (wf-oh-2, 2026-11-01) — ANSWERED 2026-11-01: lakeview, filtered view in reserveohio photos
Your note says RV sites "are set back a ways from the water", so I left lakeview alone. On leaf-off imagery the closest RV pads, 126 and 129, are ~40-50 m from shore through trees, the electric block 100-250 m back in woods, with no open sightline found. It reads not waterfront unless you remember a view.

## 15364 Leafy Oaks (OH): does a campground's own swim beach count as day use? (wf-oh-2, 2026-11-01) — ANSWERED 2026-11-01: own swim beach is day use; not waterfront stays
Operator-sold "Waterfront" sites 311-323 back onto a ~0.6 ha swim pond across ~15 m of grass and a roped sand beach. Left not waterfront under the no-day-use rule. If the campers' own beach doesn't block, those sites earn pond.

## 567 West Branch (OH): does your not waterfront stand? (wf-oh-3, 2026-11-01) — ANSWERED 2026-11-01: lakeview, filtered view in reserveohio photos; applied
Your note says wooded loops, not on the shoreline, so the value stays. On the ODNR map and leaf-off imagery, lake-side pads read about 20-35 m through thin woods with no road between (a rough scale reading). Say if you remember any lake-side sites worth lakefront.

## Also open, 2026-11-01 (raised in chat, logged here)
- **1294 Shadow Lake (OH):** packed with parked rigs, nightly share unpublished, $45, Google 4.7/87; kept. **AWH 2026-11-01: keep.**
- **15591 Maple Grove (OH):** reviewers say "space is tight", nobody reports a 23-ft rig, no limit posted; kept under the posted-limit rule. **AWH 2026-11-01: keep; overhead imagery and Google review photos show room for EKKO.**
- **13347 Clendening / 1238 Pleasant Hill (OH):** reserve.mwcd.org captcha; saved pages would settle 93-99 nightly (lakefront) and Pleasant Hill's per-site tags. **AWH 2026-11-02 rule: both stay lakeview unless a page turns up.**
- **4671 Broad River / 14379 Clay Hill (GA):** Firefly "RV Site - Water Access" units behind reCAPTCHA; Broad River's fees also open. **AWH 2026-11-02 rule: both stay not waterfront unless a page turns up.**
- **4561 Lake Conasauga:** Availability page hides all sites on rec.gov's 21-ft motorhome limit; recommend leaving it, alternative is a "tight" flag within 2 ft. **Done 2026-11-02 (AWH): `TIGHT_MIN_FT` = 21 shows those sites as tight.**
- **3900 Bond Falls (MI):** two areas ~4 km apart, pin below the dam; split? Held until answered. **AWH 2026-11-02: Google reviews suggest EKKO fits both campgrounds. Split queued (split-10).**
- **`header-icon-bar`:** merged branch only AWH can delete. **2026-11-08: no such branch locally or on GitHub; closed.**

- **2658 Molas Lake (CO), wf-co-4:** the town's site PDF calls P32 "waterfront... RVs up to 23 ft" under a header saying "under 23 ft", and says over 23 ft belongs in the view sites. If EKKO fits P32 it's lakefront (pad ~17 m over open shore); held at lakeview. **AWH 2026-11-02 rule: unsure goes down without asking. Stays lakeview.**
- **2469 Cement Creek (CO), wf-co-7:** Campendium: "nothing larger than 20ish feet" (2022), a 25-ft trailer fit one site (2021), Loop 2 cars and vans only; no posted limit. Kept, tight; note now says so. Drop if that's too thin for EKKO. **AWH 2026-11-02: unclear pad size = keep with a caveat. Kept; caveat in the note.**
- **2388 Elk Wallow (CO), wf-co-8:** Campendium and a Dyrt review (10/2020) give a 22-ft max vehicle; allstays says 30 ft. No agency figure read. Kept unless an agency source caps it. **AWH 2026-11-02: unclear pad size = keep with a caveat. Kept; caveat in the note.**
- **2357 Blue River (CO), wf-co-16:** rec.gov says "tents and smaller trailers"; catalog driveways 10-20 ft on the river sites, only 009 lists 23 ft+, while imagery shows spurs ~15-20 m long. Kept, value held at riverview. Drop if the catalog lengths are right. **AWH 2026-11-02: unclear pad size = keep with a caveat. Kept; caveat in the note.**
- **2590 Drake (CO), wf-co-17:** private, no website (domain parked), no rate, Google 3.9/98, listed for sale in 2026, nightly vs seasonal row unknown. Fails the price-and-presence test on what's on file; kept 10-26 with a caveat. Recommend drop. **Superseded: it passed the private gate (RV Life $$, Google presence), but AWH's 2026-11-02 under-4-stars rule drops it at Google 3.9/98. Dropped.**

- **4185 Big Eddy (ME, p3-237):** bigeddy.chewonki.org refuses scripted requests (Cloudflare). Saved pages (rates, site map) would settle the rate, the RV sites and riverfront vs riverview. Stored riverfront left in the meantime. Search excerpts of its pages say maximum trailer 30 ft and no water or sewer at sites, and a Campendium camper paid $40 in Aug 2024, not stored because the operator has a page. **AWH 2026-11-02: sent the map and booking page. Settled: rate, nightly RV sites, riverfront kept.**
- **657 Seawall (ME, p3-239):** stored `coastal woods` came from your note, which says the sites "are not waterfront". Route 102A and the picnic area lie between the sites and the shore, so your highway rule points to `not waterfront`. Change it? **AWH 2026-11-02: stays `coastal woods`; only a local road between is probably OK (Seawall, Blackwoods yes, Dunewood no). Rule softened in the curation doc.**

- **3243 Lil' Bit of Country RV Park (IA, p3-271):** the website's amenity checklist includes a '55-plus' tag; no policy text, booking page or review repeats an age rule, and RoverPass sells single nights to anyone. Kept with no note line. Is a stray '55-plus' tag enough to treat it as age-restricted? **AWH 2026-11-04: 55-plus is never a drop on its own. Kept, with a note line naming the tag.**

- **13541 Smidt Campground, Titonka (IA, p3-275):** stored as city-run, but nothing read shows the city runs it (own Gmail, Facebook and Google phone; the city just lists it). No operator posts a nightly rate; one 2020 review says almost everyone was there for work at $500 a month, open through winter. Fall imagery shows ~15-20 units on ~80 pads. Google 4.8/47. Kept as local. If it is private, it has no posted price and leans workforce: drop? **AWH 2026-11-04: drop if private. Private (taxed parcel 16-09-202-008, sold 2018, per ATTOM). Dropped.**

- **2721 North Shore, Lake McConaughy SRA (NE, p3-278):** camping is on the open beach, reached only by sand two-tracks through the dunes. No page I could read says whether a 2WD motorhome can get in or warns about getting stuck (outdoornebraska.gov, visitkeithcounty.com and ilovelakemac.com all blocked automated reads), so it is kept with no flag. Have you driven Lake Mac's beaches, or should beach-only camping on sand be treated like a 4WD recommendation and dropped? **AWH 2026-11-04: driving on sand or open beach is not safe for EKKO. Dropped, with 2724 Omaha Beach, 2735 Sandy Beach, 2713 Martin Bay, 7151 Padre North Beach, 11321 Lone Rock, 11679 Oceano Dunes, 11415 SB Cove, 7110 Cedar Canyon, 7655 Magnolia Beach.**

- **14516 Deer Ridge (IA, p3-268):** mostly seasonal; held because AWH had kept it. **AWH 2026-11-04: drop. Dropped.**
- **Sand rule, still open (2026-11-04):** 2725 Otter Creek (Lake McConaughy: 10 Basic sites in a 'sandy-beach camping area'), 6101 Confederate (MT, Canyon Ferry: north side is beach camping, south side sites suit smaller RVs), 10135 Cisco Beach (UT, Bear Lake: ~59 primitive sites strung along the beach). Each needs a read of what the sites sit on before a drop. **2026-11-07: not a question for AWH any more** - under the 2026-11-05 clarification (bare open beach = drop, maintained packed surface = keep) these are my reads to make and report.
- **2678 Bridgeport SRA (NE, p3-284), sand rule:** five sandpit lakes; imagery shows no developed loop or pads, camping strung along sand tracks around the lakes, and open sand at the waterline in the main shore areas (NGPC's magazine: 'The Beaches of Bridgeport'). The official description is Cloudflare-blocked; reviews say RVs camp there (sites far apart) and none mentions getting stuck. Kept, lakefront, until a read of the tracks settles it. (2026-11-05: under AWH's clarification the question is whether those tracks are maintained packed roads to packed sites, or bare beach.) **2026-11-07: my read to make and report, as with 6101/10135.**

- **Merritt Reservoir sand driveways (p3-287, 2026-11-05):** ReserveAmerica lists 'Driveway Surface: Sand' for every site at 2716 Boardman Creek and 2717 Cedar Bay (and Willow Cove, most of Beed's Landing). They are developed numbered loops with electric pedestals, and NGPC's photos show packed sand-gravel pads and loop roads - not beach camping. Does a packed-sand pad and loop count as driving on sand for EKKO? Kept for now; Willow Cove (9 sites, not in the DB) held on the answer. **AWH 2026-11-05: packed gravel/sand pads via a maintained packed gravel/sand road are fine; the concern is the bare sand of an open beach. Kept; Willow Cove released to vet.**

- **Rosebud Casino RV Park (2876, SD, p3-288, 2026-11-05):** the RV park has no Google listing of its own; the casino's listing is 3.8 over 864 reviews (gaming, hotel, restaurant). I kept it, reading that as the casino's rating rather than the park's. RV Life 7.75 over only 8. Drop it on the casino's rating? **AWH 2026-11-07: drop - done.**

- **Tuxedo Park, Crete (2841, p3-290, 2026-11-05):** the city page says the main entrance crosses a '3 ton bridge'. A new concrete bridge opened in 2021, so the posting may be out of date, and there is a back entrance off Idaho Road. Kept, with a note line sending EKKO in the back way. OK, or drop? **AWH 2026-11-07: keep.**

- **Battle Creek Municipal Park (2772, p3-292, 2026-11-05):** the city's parks page doesn't mention camping, and a Cowboy Trail site says 'two campsites' against our ~18 electric sites; only a tourism stub lists it. Kept for now. Drop, or keep until someone rings City Hall (402-675-2165)? **AWH 2026-11-07: keep with a caveat - caveat line added.**

- **Otter Creek, Lake McConaughy (2725) - sand rule update (p3-294, 2026-11-05):** the '10 Basic sites' don't exist: ReserveAmerica has no Otter Creek loop and NGPC's site inventory maps none there (the old note probably mixed it up with Sandy Beach Campground at Lemoyne). What is there: open sand beach south of the ramp road (driving onto sand) and a dirt-and-grass clearing under cottonwoods north of the creek with ~5 trailers, which no source names as designated sites. I'd drop it under the sand rule. Drop? **Dropped 2026-11-05 under AWH's clarification (only camping is bare open beach).**

- **Miller Creek, Lewis and Clark SRA (15612, lead, 2026-11-05):** added as Basic camping (NGPC's 2026 guide lists it; 2022 imagery shows a trailer in a pull-off), but the brochure icon says 'Non Reservable Tent Camping', a 2021 reviewer advises a small rig or tent (rough dirt road from the west, mud after rain) and a 2026 Google reviewer calls it tent-only. Kept with the fit caveat in the note. Keep, or drop as tent-only? **AWH 2026-11-07: drop - done.**

- **Jayhawker RV Park, La Harpe KS (14543, p3-300, 2026-11-06):** sells daily, weekly and monthly stays with an 11 a.m. check-out, Google 4.1/65, but its rules page is written for residents (mail via a P.O. box, deliveries held at the office, proof of liability insurance, 'lessee' throughout). Kept. Drop as mostly residential? **AWH 2026-11-06: keep.**

- **Lake Afton Park (2156, Sedgwick County KS, p3-309, 2026-11-06):** the county park rules say 'Operating a vehicle more than 1-1/2 tons is prohibited unless operated by request of the county'. Read literally that bars every motorhome (EKKO is ~5 tons), so it probably targets trucks on park roads; the park sells RV permits with hookups. Kept. Treat it as a truck rule, or drop? **AWH 2026-11-07: keep - read as the truck rating class (medium/heavy trucks), not vehicle weight; no note line.**

- **El Dorado SP Boulder Bluff (13955, p3-310, 2026-11-06):** the Equestrian Loop's 22 water/electric 50 A sites each have a corral, but campitks sells them as 'RV Site,Tent Site,Trailer Site' and no page says horse-only. Kept and counted (as with 15624 Tuttle Creek South Randolph). If it's a horse camp, the entry becomes the 21 primitive Pintail sites with no hookups. Keep, or treat as horse camp? **AWH 2026-11-07: drop - horse camps are out unless the horse area is separate from the campground. Done.**

- **Camelot RV Campground (2038, Poplar Bluff MO, private, p3-317, 2026-11-07):** posts $56 a night, no gateway within 40 km and not a Good Sam Park, so the price gate would drop it. But the operator itself gives 20% off ($45) to Good Sam, FMCA, AARP and Escapees members, seniors, military, veterans and first responders. Kept for now. Does an operator's own member discount lift the gate the way a Good Sam Park's 10% does, or drop it? **AWH 2026-11-07: keep it.**

- **Unionville City RV Park (1952, MO, p3-316, 2026-11-07):** the town's website lapsed to casino spam, so nothing online describes the park any more; the only trace is a Campendium phone (660-947-2438) next to the city office's 660-947-2437. Kept as a town park (public land is exempt from the presence rule). Keep, or drop with no page left? **AWH 2026-11-07: keep with a caveat - caveat line added.**

- **The Last Resort RV Park (2070, Warsaw MO, private, p3-319, 2026-11-07):** mostly an annual park ($220/month plus electric, by application) with about 16 of ~130 sites sold by the night at $45 ($65 holiday weekends) on its own engine; 'No Full Time Living'. Passes all five long-stay tests narrowly; Google 4.9 from 12 reviews; occupancy couldn't be checked. Kept for now. Keep, or drop as mostly seasonal? **AWH 2026-11-07: keep.**

- **Pomme de Terre State Park - Hermitage (1847, MO, p3-320, 2026-11-07):** Loop 400 basic sites H409-H412 sit 35-45 m from the lake over open sandy shore, ~4-5 m above normal pool, with no road between. Stored lakeview. Upgrade to lakefront? **AWH 2026-11-07: lakefront, as long as that shore is not a dedicated day-use beach (it isn't; the swim beach is elsewhere) - set.**

- **Mellon Acres Event Center RV Park (1961, Lawson MO, private, p3-320, 2026-11-07):** a wedding/event estate that lists 21 full-hookup RV lots; its RV page blocked the verifier, Google lists it as a wedding venue (4.8, 97 reviews) and no recent review mentions an RV stay; RV Life $$ (~$39). Kept for now. Keep, or drop as not really selling ordinary nights? **AWH 2026-11-07: drop - done.**

- **Show-Me Rest RV Park (1960, Butler MO, private, p3-321, 2026-11-07):** no website (Hipcamp page 'coming soon'), no posted rate (RV Life $$, avg ~$28), Google 4.7 from 108. One review mentions a work crew staying 'for the next few months'; winter imagery shows ~12 rigs in 19 sites. Kept. Keep, or drop as long-stay in character (it would then fail the posted-rate test)? **AWH 2026-11-07: drop - done.**

- **Red Cedar RV Park (1965, Bolivar MO, private, with a motel, p3-321, 2026-11-07):** no operator website; the only listing is an unclaimed RoverPass page (now cleared); camper-reported $28 a night (Campendium), RV Life $$ / 4.5 from 37, Google 4.3 from 137, phone answers. Kept under the camper-reported-rate rule. Keep? **AWH 2026-11-07: drop - done.**

- **Soggy Bottom Campground (14558, Cameron MO, private, p3-321, 2026-11-07):** operator site is live (23 full-hookup sites, phones), but rates are quoted by email and a mandatory gate fee is unpriced; only RV Life's $$ tier indicates price; Google 4.6 from 118. Kept. Keep, or drop for no posted price? **AWH 2026-11-07: drop - done.**

- **Bass' River Resort (1997, Steelville MO, private, p3-322, 2026-11-07):** priced per person: two adults on the cheapest hookup site pay $51 before tax ($14.50-20.50 per adult + $22 per hookup site), $1 over the US$50 gate; nearest gateway St. Louis at 111 km; not a Good Sam Park, and no posted member discount. Google 4.6 from 1,494, RV Life 4.0 from 13. Kept for now, pending the price-cap question (2026-11-07: whether to retire the cap and restore the 307 price-only drops). If the cap stays, the Google tiebreaker is close (4.6, not 4.7+). **AWH 2026-11-07: price cap stays as-is (no restore). Dropped - $1 over, 4.6 under the tiebreaker, loud-area quiet hours 2:30-6 am.**

- **Bayview Campers Park (2077, Hannibal MO, private, p3-323, 2026-11-07):** no posted nightly rate and no booking engine, phone only; reads as mostly seasonal ('Camp With Us for the "Rest" of Your Life!', set-up units with decks, sheds and private docks; reviews talk about summer seasons). A recent reviewer's two tries to book two weeks went unanswered (new 2025 owners say the phone line was down). Google 4.3 from 56 under its new name, Berry's Lakeview Campers Park. Kept for now. Drop as mostly seasonal with no posted price (as with Show-Me Rest / Soggy Bottom)? **AWH 2026-11-07: drop - done.**

- **Bevier RV Center (1992, MO, private, p3-323, 2026-11-07):** posts no rate ('Call our office'); its ResNexus booking engine exists but walls bots, so it went unread; RV Life $$ (avg $34), Google 4.3 from 303. Kept under the booking-page-is-both-indicators rule. Keep? **AWH 2026-11-07: keep.**

- **Blue Mountain Campground (1986, Branson MO, p3-323, 2026-11-07):** the stored website and its $69/$79 rates were a different Blue Mountain Campground (Catskills NY) - both cleared. No operator site exists; set the website to the park's Facebook page (Google's link) and phone 417-338-2114. Good Sam Park, Branson gateway 12 km, so no price gate. (FYI, no decision needed.)

## Re-check of every older ask (2026-11-08)
Nothing here is open. The last three items that were mine to do are done: 6101 Confederate
(beach side out under the sand rule; kept on the developed loop, lakefront -> lakeview), 10135 Cisco
Beach (units sit on a strip behind the beach on a dirt track, kept) and 2678 Bridgeport (graded
sand-dirt roads around the lakes, kept). The splits it queued (258, 146, split-9 Charles Mill,
split-10 Bond Falls) were done 2026-10-22 / 11-02.

## New asks (p3-326, 2026-11-08)
- **Ozark Country Campground (2028, Branson MO, private, p3-326):** kept. $60 a night passes only on the Branson gateway (7 km); Google 4.3 from 227, RV Life 4.5 from 140. But it leans long-stay: the operator runs "a long term section… open all the time", a reviewer puts ~50 of ~100 sites as residents, and the office email is @workforcehousingllc.com. The website is stale (footer ©2015) and carries a hidden spam link. Keep or drop?
- **Powell's Creekside Haven (2043, MO, private, p3-326):** still temporarily_closed. The operator banner "TEMPORARILY CLOSED FOR MAJOR RENOVATION" has been up since at least 2025-04 (Wayback), with no reopening date; the site's pages were last edited 2024-09; the cabins are listed on Airbnb. Google shows no closed label. Kept as temporarily closed with a caveat (standing rule); drop it if two years means gone.
- **Answered (AWH 2026-11-08):** 2043 Powell's Creekside Haven dropped (private, closed ~2 years); 2028 Ozark Country dropped.

## New asks (p3-333, 2026-11-09)
- **Castor River CA (13813, MO MDC):** the pinned camp is a gravel loop with ~6 back-in pads and tables at the multi-use trailhead off Route Y. MDC's map labels a camping symbol there 'Horse Camping Area (Trail Head)' (a second symbol ~250 m NE may be a separate loop). No MDC page restricts camping to riders and the area page lists general 'Designated Camping Sites'. Kept; drop if it is a horse camp? (Trace Creek Camping Area, split to 15639, is unaffected.)
- **Coldwater Access (14006, MO MDC):** no mapped site, lot or GIS point; brochure: 'Primitive camping is permitted along interior roads'. The only road is a single-lane dirt track across an old field, no gravel pad, may be muddy after rain. Kept with a caveat (Archangel/Bonnots Mill precedent); drop if a pad is required? Cedar Bluff Access (13980) is similar but has a ~15 x 25 m gravel pull-off lot.
- **Cobb Ridge Recreation Area (1922, Mark Twain NF):** kept as a general campground with an OHV side (45 sites, showers, host, trailheads are separate day-use areas), but the Forest Service says most visitors come for the Chadwick motorcycle/ATV trails. Drop as OHV-dominated?
- **Parking-lot camping at MDC areas (p3-334):** dropped 13897 Cross Timbers Access, where MDC allows camping only 'in the Northeast corner of the parking lot' (a boat-ramp lot - like Bird's Blue Hole). Kept 13874 Dark Hollow Natural Area and 13763 Charlie Heath, whose brochures say 'Camping is allowed on or adjacent to all graveled area parking lots' and whose area pages list 'Designated Camping Sites' with an MDC GIS camping point beside each lot. Drop those too?
- **Answered (AWH 2026-11-09):** 13813 Castor River dropped (no obvious distinction between the horse camp and the general camp; Trace Creek 15639 stays); 14006 Coldwater kept, no pad required, caveat added; 1922 Cobb Ridge kept with a caveat (riders, engine noise).
- **Answered (AWH 2026-11-09):** 13874 Dark Hollow and 13763 Charlie Heath kept - lot-adjacent camping stays where MDC marks designated camping points; a camping allowance inside a ramp/parking lot (Cross Timbers, Bird's Blue Hole) is still a drop.
- **I-49 RV Park (14586, Archie MO, private, p3-340):** one night on the cheapest site a 23-ft rig fits is $48.93 on most dates but $51.50 on November dates (dynamic pricing; the $39 'Standard' rate needs 7 nights). On a November weeknight ~60% of ~137 RV sites were taken, most likely extended stays; the park markets monthly stays to travel nurses and construction/pipeline crews, and its rules read residential (heated hose by Nov 1, skirting approval). It still sells a big nightly block (44 open nightly sites that night, 103 in June), so it passes the 1-in-10 test easily. Google 4.2 (184), highway noise mentioned. Kept for now - keep, or drop as mostly long-term + borderline price?
- **Answered (AWH 2026-11-09):** 14586 I-49 RV Park kept - "it still sells plenty of single nights" and the cheapest site a 23-ft rig fits is $48.93 on most dates.
- **Nannie B. Floyd Memorial Conservation Area (13907, MO, MDC, p3-345):** MDC designates one primitive camping spot (map symbol + GIS point), but the 20 acres have no parking lot, pad or drive: the spot is ~20 m inside woods behind a water-filled roadside ditch, so a motorhome could only stand on the edge of gravel Slater Avenue (which the map marks 'Impassable During Flood'). Kept for now with that caveat under the padless-roadside rule. Drop as a walk-in spot (as Hamilton City Lake)?
- **p3-348 (2026-11-09):** (a) 1927 Pulltite - raised not waterfront -> riverview; about 11 fitting sites are within 30 m of the Current River with no road between: riverfront? (b) 1929 Powder Mill - riverview held; sites 1-4 end 25-40 m from the river across mown grass: riverfront? (c) 13765 Ralph and Martha Perry and 13894 Pointers Creek are roadside/ramp lots kept only on their GIS camping points: keep or drop? (d) 13518 Pleasant Hill City Lake - the city's fee schedule is behind a bot wall; rates, booking and whether the lake-side spurs are the RV sites need a by-hand read.
- **p3-349/350 (2026-11-09):** (a) 1874 Ruark Bluff East - 13+ RV sites on open grass 10-35 m from Stockton Lake: lakeview -> lakefront? (b) 13912 Robert E. Talbot - MDC: 'best suited for tents or small travel trailers/RVs', a ~55 x 35 m gravel loop on a paved highway: keep with the caveat or drop? (c) 13755 Ranacker - Peno Creek loop 10-15 m from the creek: creekside? (d) 13797 Rinquelin Trail Lake - move the pin from the entrance lot to the lake spot (a tent plot beside the ramp lot) and call it lakeview? (e) 13756 Riverbreaks - pin on lot G beside a railroad main line or lot E on the ridge?
- **p3-351 (2026-11-09):** (a) 13884 Rush Bottoms - the only way in passes beneath a railroad bridge with no published clearance: keep with the caveat, or drop until measured? (b) 1875 Ruark Bluff West (and 1874 East) - lakeview -> lakefront on ten-plus open-shore sites each? (c) 13753 Rudolf Bennitt - pinned horse-free lake camp to lakeview? and is the shared equestrian Sites 6-16 loop wanted as its own entry? (d) 13872 Sears Community Lake - the only camping spot is the ramp lot's grass apron: lakefront or lakeview? (e) 13823 Schell-Osage - is the south camp inside the Oct 15 - Mar 1 refuge?
- **p3-352 (2026-11-09):** (a) 13517 Sumner Community Park - nothing published by the city, one 2021 camper report, pads visible on imagery: keep with the caveat or drop? (b) MDC bare lots that carry a GIS camping point (13809 Shoemaker, 13867 Soulard Access, 13799 Spring Creek Gap, 13819 Star School Hill Prairie, 13731 Sugar Creek, and earlier 13765 Perry, 13759 Prairie Home, 13756 Riverbreaks): the rule as applied keeps them - still right? (c) 14589 Sinking Creek Ranch - on-ranch dirt-bike and side-by-side trails: general campground with a riding side (kept) or off-road park? (d) 13828 Shawnee Trail - lake-point camp 10-25 m from Pin Oak Lake, open: lakefront? (e) 1942 Stump Island - write a season, given winter nights are sold but the bathhouse is shut Oct 15 - Apr 15?
- **p3-353 (2026-11-09):** (a) 1868 Talley Bend dropped as permanently closed on rec.gov's wording (deactivated, last rates 2019) - restore as temporarily closed instead? (b) 1869 Thibaut Point taken down to not waterfront (nearest pads 45-55 m, lake seen only through standing timber) - agree, or lakeview? (c) 13905 Thomas Hill - three of ~18 pads 38-45 m from the shore on open grass: lakefront? (d) 1892 Theodosia Park Loop A (7 sites, Not Available on rec.gov) - closed or walk-up? (e) 14561 Theo's RV Park - mostly annual sites, kept on the posted $40 nightly rate: keep?
- **p3-354 (2026-11-10):** (a) 1928 Two Rivers - one site (003, 28 ft) fits a 23-ft rig, the rest are posted 15-20 ft: keep with the caveat or drop? (b) 1916 Watercress - rec.gov notice says only the boat ramp is open (2017 flood); the FS page posts a 2026 season and fees: kept as open - do you know otherwise? (c) 13898 Tri-City Community Lake - spurs 19-30 m from the shore on open grass: lakefront? (d) 15630 Wakonda Lake Campground - write booking.season Apr 15 - Oct 31 (group is manual, left alone)?
- **p3-355 (2026-11-10):** (a) 1880 Wheatland Park - nine of 41 pads on an open apron 10-40 m from the lake: lakefront? (b) 13880 Wolf Creek Bend - land bought by the Corps, managed with MDC: ownership state (kept) or federal? (c) 13737 White Ranch - two of the 12 padless clearings are on a tract 8 km east off Highway 142: split, or leave as one (left)?
- **p3-357 (2026-11-10):** (a) 15268 Piney Mountain Parking Area (and 73 Big Flat) - DCNR's ATV trailheads with 'motorized camping': out of scope as OHV staging, or keep (kept)? (b) 15225 Akersville SH012-014 - no longer sold online, walk-up only, permit process unknown: keep (kept) or drop? (c) 15332 Tuscarora 071 - 25 ft, no RV category, ~13% driveway: keep (kept with caveat) or drop? (d) 15267 Swift Run - DCNR says closed mid-December to April 1, ReserveAmerica sells winter nights: season written from DCNR.

- **p3-358 (2026-11-10):** (a) 1729 Circle O IL - active Facebook page but no posted price anywhere readable and its inclusion evidence cites the pinecliff content farm: drop under the price-and-presence rule, or keep (kept, untouched)? (b) 15203 Bums Inn - ReserveAmerica lists "Overhead Clearance: 10" on an open lot that takes 50-ft vehicles: drop (rig is just under 10.5 ft) or treat as a page default (kept with caveat)? (c) 15338 site 084 - a grass roadside pull-off, no RV category, GIS TrailerAccess No: count it (kept, 3 sites) or cut to 2? And the Tuscarora 25-ft sites with no RV category generally (081, 084, 085, 071)? (d) 12875 Nature's Nest - C$63 before HST passes the C$69 gate, C$72.45 with HST does not: gate is before tax (kept)? (e) 8810 Mosquito Creek - Parks Canada says "10 meters (35 feet)": kept 33. (f) 8806 Johnston Canyon - pin moved to an imagery estimate; fine until a map-confirmed point turns up?

- **p3-359 (2026-11-10):** (a) Parks Canada entries inherit the US federal row (recreation.gov, 180 days, interagency senior/access discount) - add a Parks Canada row to the registry so they stop? (b) 8811 Two Jack Main - the page gives both 24 ft and 27 ft: kept 27. (c) 8793 Wapiti - written year-round (summer campground + winter loop, ~1 week gap in early May): or opens/closes for the main campground? (d) 8869 Payne Lake - pin is on the open shore loop at the dam; a larger wooded area with the boat launch is 450 m SW; which loop? (e) rename 8814 "Jonas Campground" and 8798 "Kerkeslin Campground" as Parks Canada has them? (f) 12798 Crooked Creek - now rate-less until the engine reopens in spring; re-read then. (g) 8803 Icefields Centre RV - Parks Canada calls it a parking lot that takes RVs overnight: keep (kept)?

- **p3-360 (2026-11-10):** (a) Bald Eagle 15198, 15199, 15202 (eight sites on Paddy Mountain, Old Mingle and Hunter roads) are blocked on ReserveAmerica for every night through Oct 2027, no reason posted: keep with the dated caveat (kept), or drop until DCNR reopens them? A call to the district (570-922-3344) would say why. (b) Driveways DCNR grades Severe - 023 (15198), 048 (15200), BV014 Route 75 (15208, ~16% off the highway): does Severe exclude a site? If yes 15198 has no usable site, 15200 goes to 1, 15208 drops. (c) DCNR's GIS layer (2022) says TrailerAccess No / "Tent only" where the booking page sells 40-50 ft trailer sites (047, 023, 028, 024, 025, 032): booking page wins (as applied)? (d) 15210 BV020 - 60 ft cleared because DCNR says "1 small camper trailer": fine? (e) 15206 BV009 Tower is the gravel lot at a communications tower on the ridge: keep (kept)?

- **p3-361 (2026-11-10):** (a) DROPPED 15211 Buchanan CV004 Shaffer Road on its 10-ft posted clearance under trees - say if a 10-ft posting should not drop. (b) 15212 CV013 Refuge Trail ATV and 15222 SH035 Cove Road ATV - campsites at the back of DCNR ATV trailhead lots, open to any camper: keep (kept) or drop as OHV staging? Same question as Piney Mountain 15268 and Big Flat 73. (c) 15223 - BV008 closed for maintenance until 2027-01-01: left in the count. (d) 15215 SH004 (800-ft grass track ~8%, not recommended when wet) and 15224 CV023 (~20% bank): keep as caveated (kept)?

- **p3-362 (2026-11-10):** (a) 15228 SH032 Waterflat - campsite inside the Waterflat ATV trailhead lot: keep (kept) or drop? Same question as Refuge Trail, Cove Road, Piney Mountain and Big Flat. (b) 15228 SH033 Cove Road Landing B - posted 10-ft clearance, but the landing is open sky and only the 800-ft access track is under trees: kept in the count; out instead? (c) 15239 S004 Shanty Draft - no RV category on the booking page: count it (counted) or cut to one site? (d) 15227 SH027 Summit Road A - "1 vehicle with tents", 30 ft, no visible pad: count 3 (kept) or 2? (e) 15232 Cornplanter - season Mar 28 - Jan 19 written from one booking year's dates: OK?

## Answered (AWH 2026-11-10, evening)

Rules: (1) a site in a lot the agency names as ATV parking drops; (2) a driveway graded Severe, or steep grass access, drops; (3) any posted clearance under 10.5 ft drops, open lot or not; (4) a site that fits and is listed for trailers stays even with no RV category; (5) where the booking page sells a trailer site that DCNR's older map layer calls tent-only, keep with the caveat in the note; (6) sites blocked from booking with no reason are marked temporarily closed; (7) recreation.gov may not maintain first-come-only campgrounds, so there the Forest Service page is trusted.

- **Dropped (13):** 15268 Piney Mountain, 73 Big Flat, 15212 CV013 Refuge Trail ATV, 15222 SH035 Cove Road ATV, 15228 (Waterflat ATV lot + Cove Road Landing B 10 ft), 15198 Paddy Mountain (Severe + 10 ft), 15208 BV014 (Severe), 15332 Tuscarora 071 (Severe), 15215 SH004 (steep grass), 15203 Bums Inn (10 ft), 1729 Circle O, 13907 Nannie B. Floyd, 14561 Theo's RV Park.
- **Trimmed:** 15200 is now site 045 alone (048 Severe); 15224 is now CV001 alone (CV003 ~11% grass, CV023 ~20% bank), pin moved to CV001.
- **Temporarily closed:** 15199 Old Mingle Road, 15202 Hunter Road. 15199 also carries the map-layer caveat for 024/025.
- **15267 Swift Run:** ReserveAmerica sells January-March nights, so year-round with a caveat.
- **Kept as written:** 15210 BV020, 15206 BV009 Tower, 12875 Nature's Nest, 8811 Two Jack Main, 8810 Mosquito Creek, 13912 Talbot, 13884 Rush Bottoms, 14589 Sinking Creek, 1868 Talley Bend (stays dropped), 1916 Watercress, trailer-listed sites (15338 site 084, 15239 S004, 15227 SH027).
- **8803 Icefields Centre RV:** kept as a special case (next to the Athabasca Glacier). **8793 Wapiti:** one campground whose winter loop is part of it, stays year-round with the note. **8869 Payne Lake:** one entry, two loops 450 m apart, said in the note.
- **Parks Canada:** fixed in code and registry - a Canadian federal entry no longer inherits the US `federal` row; `federal:parks-canada` now carries its own booking terms.
- **1928 Two Rivers:** site 003 (28 ft) is reservable on recreation.gov (site-specific, nights Available May 2027) - kept.
- **13518 Pleasant Hill City Lake:** rates written from the page AWH saved: electric $20 resident / $25 non-resident, primitive $10 / $15.
- **13517 Sumner:** no city phone is published anywhere searched (directories say "not published"; City Hall is 111 West Centre). Still open.
- **AWH does not know:** 1892 Theodosia Loop A, 13823 Schell-Osage refuge, 13880, 13737, 13756, 13797, 1942, 15630, 13753 - left as written; none is behind a bot check.
- **Still open, re-asked with detail:** the Missouri waterfront upgrades; the MDC bare-lots rule; the Jonas / Kerkeslin names; 15225 Akersville.

- **Closed (AWH 2026-11-10, later):** 15225 Akersville kept with a note to call the district office (717-485-3148, already on the entry); 13517 Sumner kept with the caveat; 8814 and 8798 renamed Jonas Campground and Kerkeslin Campground; agency-designated bare lots stay with a bare-lot caveat (nine MDC entries noted); all twelve Missouri waterfront leads keep their stored values. Rules written into docs/campground-curation.md.

## p3-363 (2026-11-10), Elk and Loyalsock state forest sites
- **15240 Elk site 017 Middle (West Hicks):** the only site. DIRT driveway, 300 ft, graded Moderate; elevation data puts it near 10% on average and imagery shows no pad. The rule drops Severe driveways and steep grass (about 8%+); dirt at 10% sits between. Kept with the grade in the note. Keep or drop?
- **15243 Elk site 060 Bronson (Montour):** the booking page's own route, Montour Road from PA 120, holds about 10% for 2.6 miles (Spade Road's grade at 3.5 times the length). The other way in (PA 872, Elk Lick Run Road, Trout Run Road) has one pitch of 10.5% for 0.8 mile, about the Spade Road yardstick, then 10 miles of ridge road; the driveway is dirt at 7-8%. Kept with both routes in the note. Keep or drop?
- **15244 Elk site 061 Bubbling Springs (Montour):** same two approaches, level driveway, 40-ft site. Kept as "about the limit" by the Elk Lick Run approach; say if that road is too much.

- **Closed (AWH 2026-11-10):** 15240, 15243 and 15244 all kept. Rule: no grade measuring and no close look at road surfaces; keep anything unless the owner, operator or agency mentions an issue with the road, then the rules decide between a warning and a drop.

## p3-366 (2026-11-10), Sproul state forest sites
- **15284 HY040 (Carrier Road):** the booking page says Max Vehicle Length 25 and sells it for RVs and trailers, but also gives Equipment Length 10, Driveway Length 15 and a 10-ft spur on a 30 x 40 ft site (added December 2024; the map layer says no trailer access). Kept at 25 ft with the figures in the note. Keep or drop?
- **15282 CR020 (Crowley Run Road):** Max Vehicle Length 30 against Equipment Length 20, on a 50 x 50 ft site with a 50-ft driveway. Kept.
- **15290 SS016:** the agency puts the campsite in the snowmobile parking area on PA 144 (a gravel lot, pull-through, 50 ft). Not an ATV lot, so kept with that in the note; say if a snowmobile lot should go the way of the ATV lots.
- **15300 WS011, WS012, WS013 (Robbins Road), p3-367:** the pages say each is 'part of the Northcentral Regional ATV Trail System' but none calls the ground a parking area, and the named ATV lots are all over 2 km away. Kept. (15299, the three sites inside the Whiskey Springs ATV trailhead lot, was dropped under the ATV-lot rule.) Say if ATV-system campsites like these should go too.

- **Closed (AWH 2026-11-10):** 15290 SS016 (snowmobile parking lot) and 15291 SS017 (beside a compressor station) dropped; 15284 HY040 kept with a fit caveat in the note; 15282 CR020 kept. Still open: 15300 WS011-013 (ATV-system sites not in a parking lot).
- **Closed (AWH 2026-11-10):** 15300 WS011-013 dropped (ATV tracks run through the sites).
- **p3-369 (2026-11-10):** 15321 Tiadaghton MF 001 (Manor Fork Road): the agency says it is 'adjacent to the Northcentral Regional ATV Trail System. Expect road noise and trail noise during ATV season.' Not called part of the system, a trailhead or parking; a former gas pump-station pad. Kept with the wording. Drop?
- **Closed (AWH 2026-11-10):** 15321 MF 001 dropped (adjacent to the ATV trail system, agency warns of trail noise).
- **p3-372 (2026-11-10):** 9025 Fort Macleod Lions Club Campground: no operator or municipal page exists (only a tourism listing and a Facebook group); the rate, season, phone and land owner are all unverified, Google shows 4.4 stars from 34 reviews. Keep as it is, or drop on the live-web-presence rule?
- **Answered by lookup (2026-11-10):** 9025 Fort Macleod Lions: RV Life lists it (300 m from the pin, open) at price level 1 ($), average rate 15, 5 stars, park type 'city'. With Google's 34 reviews and a phone it passes presence and price even if private. Kept; ownership still unsettled (RV Life's 'city' tag leans local).

## 12801 Drayton Valley RV Park (AB, town-run) - p3-377, 2026-11-10 - CLOSED: AWH 2026-11-10 "drop Drayton" (dropped, removals.json)
Keep or drop? Campspot sells nightly only 4 of its 42 RV sites (the "Full Service 30 Amp" type), beside a posted C$975/month rate and seasonal rentals - just under the 1-in-10 nightly test. Google 3.8 from 58 reviews. Both the long-stay tests and the under-4-stars rule were written for private parks; this one is the town's. C$65.10 a night tax included. Season also unclear (town: year-round; Campspot: May 1 - Oct 12).

## 616 Spruce Run Recreation Area (NJ, --AWH lakefront) - p3-404, 2026-11-11 - CLOSED: AWH 2026-11-12 "keep spruce run waterfront. at least a few of those pads are close enough." (kept lakefront)
Keep lakefront? Your note says the lakefront sites are marked blue on the reservation map; NJ Outdoors tags trailer sites 009, 011, 013, 015-017, 023, 033, 034, 037 and 041 as waterfront. On imagery those outer-loop sites sit behind a tree band 18-55 m deep, then a sand drawdown apron to the water - by the gate that reads lakeview. Kept lakefront pending your call (the pin was also moved 1.2 km from the office to the campground loop).

## 212 Hammonasset Beach State Park (CT, --AWH coastal woods) - p3-406, 2026-11-11 - CLOSED: AWH 2026-11-11 renamed coastal woods to "coastal walk" (any setting, own day-use beach allowed between) and cited Hammonasset as an example; set coastal walk
Keep coastal woods? Your note describes the campground as half a mile from the beach in a semi-wooded grassy area. On imagery the loops are open grass 400-800 m from Long Island Sound, with the park's day-use complex (big beach lots, the pavilion, park roads) and salt marsh between; the nearest sites (Beach Road 1-36 and A-J) are ~180-250 m from the beach across marsh and a road. The gate's coastal-woods value excludes a developed day-use complex in between, so by the rule this is bayview (if the marsh-and-Sound view from Beach Road counts) or not waterfront.

## 5495 Six Mile Lake Campground (MN, Chippewa NF) - p3-441, 2026-11-11 - CLOSED: AWH 2026-11-12 small free primitive NF sites stay on camper reports unless they report it closed/locked, with a call-ahead caveat; the open grass area south of the pin is the private Cherney's Resort (checked) - kept with the caveat, phone set to the forest office
Keep or drop? The Forest Service has no page for it: it is not on the Chippewa NF camping page, and none of the 22 dispersed-site maps covers Six Mile Lake. The only evidence is camper reports (Campendium 2023: "Only about 8 sites, vault toilet and a boat launch ... Free"; "8 primitive sites, one pit toilet. 14 days"), none giving an RV length. Stored site count 12 is above every report (6-8). Kept for now. A call to the Chippewa NF office (218-335-8600) could confirm it.

## 5498 Tamarack Point Campground (MN, Chippewa NF) - p3-442, 2026-11-11 - CLOSED: AWH 2026-11-12 "You can drop Tamarack Point" (dropped)
Keep (temporarily closed) or drop as abandoned? It is gone from the forest's 2026 Deer River District campground table and its 20-item camping list, the FS page (recid=26742) now redirects to the forest home page, and RIDB holds only a stub. The Dyrt: "Another padlocked campground" (Oct 2021); "it has not been upkeep at all... none of the sites are cleared, and the roads are overgrown" (Aug 31, 2025). Imagery shows no recognisable loop. A transfer to the Leech Lake Band is possible but unconfirmed. For now: status temporarily_closed with that evidence. A call to the Deer River District (218-246-2123) could settle it.

## 5504 West Seelye Bay Campground (MN, Chippewa NF) - p3-443, 2026-11-11 - CLOSED: AWH 2026-11-12 drop (dropped)
Same question as Tamarack Point 5498: keep or drop? The forest's full recreation listing has East Seelye Bay (5468, ~380 m across the bay) but not West; recreation.gov has no record; the stored FS link redirects to the forest index. A search result showed an alert "west seelye campground temporarily open", but its page is 404 with no archive copy. Kept with a dated caveat in the note (no status set). A call to the Deer River District (218-246-2123) could settle both.

## 5961 Larimore Dam Recreation Area (ND, Grand Forks County Park District) - p3-447, 2026-11-12 - CLOSED: AWH 2026-11-12 "drop Larimore under test 4" (12 of ~144 nightly; dropped)
Long-stay question on a county park. Posted rates: season $1,500, monthly $450, weekly $175, nightly $35. The HHS roster gives 144 lots; imagery shows ~140-150 long-parked units; a review says "a lot of fulltimers". The stored note's "12 overnight sites" (unsourced; gfcounty.nd.gov 403s) would make nightly ~8%, under the 1-in-10 line of test 4, but a nightly rate is posted and nothing discourages nightly guests. Kept for now. Keep, or drop as mostly seasonal? A phone call to the park district would settle the nightly-site count (same county as 5975 Fordville Dam, also unread and seasonal-looking).

## 6013 Warsing Dam Campground (ND, Eddy County, stored lakefront) - p3-448, 2026-11-12 - CLOSED: AWH 2026-11-12 "Drop Warsing Dam" (dropped)
Unread (ndtourism 403; no Eddy County domain resolves) and possibly closed to camping: Campendium marks it "permanently closed"; a camper 2023-09-14: "there was a tiny sign at the entrance that says it is closed overnight"; a snippet of the ndtourism listing says "tenting only". Imagery: loop road ~15-25 m from the water behind a reed/shrub fringe, shelters among trees, no pads seen. Nothing official either way. Drop, or hold for a phone call (stored 701-996-3020)?

## 5880 Fort Abraham Lincoln State Park (ND, stored riverview) - p3-449, 2026-11-12 - CLOSED: AWH 2026-11-12 the NE pads are riverfront; a single walking trail is OK; riprap is still riverfront with a caveat (set riverfront, caveat in the note)
Upgrade riverview -> riverfront with a caveat naming the primitive sites? Primitive sites 100-114 sit ~31-46 m from the Missouri across mown grass, a trail and riprap: 113 (46.76876,-100.84428) ~31 m, 114 ~31 m, 104 (46.76775,-100.84358) ~34 m, 108 (46.76817,-100.84388) ~36 m, 100 (46.76721,-100.84332) ~46 m. All nightly on reserveNDparks; they are also the $15 base sites. The open-apron rule allows open ground within ~50 m but no day use between - is a riverside trail day use? Left riverview (an upgrade, so not written without you).

## p3-454 (ND, 2026-11-12)
- 6011 Short Creek Dam (and 5951 McGregor Dam, p3-453): ND Game and Fish lists "Overnight camping prohibited Tuesdays and Wednesdays, except holidays" for these WMA reservoirs. McGregor's county page repeats it; at Short Creek it's unclear whether the county's 40-site campground falls under it. Keep both with the rule in booking.note, or treat a two-night weekly ban as disqualifying? (Short Creek: a call to Burke County, 701-939-5681, would settle which.)
  - ANSWERED AWH 2026-11-12: "Keep Short Creek and McGregor with a note." Short Creek got the booking.note; McGregor already had it.
- 5930 Red River Valley Fair Campground (West Fargo, fair association, stored local): passes the fairgrounds test (18 short-term sites sold nightly 04-15..11-01, "Daily Rate $55.00"), but 57 of 75 sites are monthly ($1,150, 31-night minimum) - 24% nightly. No discouraging wording. Kept; drop as mostly long-stay?
  - ANSWERED AWH 2026-11-12: "keep Red River Valley Fair as local" (passes test 4 at 24%; local, so the $55 rate is not price-gated).

- 6045 Parkhurst Campground (Pipestem Lake, Stutsman County, ND) - p3-460: the county says "six parking pads which are designed for horse trailers. There are also corrals and tethers for horses." No separate general-camping loop is described, but the county presents it as a general recreation area open to all at $10 (HHS licenses 80 units). Keep as a general campground with horse-sized pads (like Jorgen's Hollow), or drop as an indistinct horse camp? Kept meanwhile.
  - ANSWERED AWH 2026-11-12: "campgrounds that do not explicitly separate the horse areas from the general camping areas are not allowed." Dropped 6045 Parkhurst, and by the same rule 13708 Jorgen's Hollow (horse sites in the general loops) and 5916 Magpie (horses permitted at all sites). Rule written into docs/campground-curation.md.

- 1748 Cedar Lake Campground (Vienna IL, private) - p3-463: Campspot sells it as a general family campground (103 RV sites, $30, no horse site types), and it never calls itself a horse campground. But the operator's home page says "perfect getaway for nature-lovers and horse riders", the about page "Formerly known as Cedar Lake Ranch ... to trail ride", it hosts horse shows and the "3rd Annual Fall Heartland Mule" event (Nov 7-15, 2026), the Campspot map shows three stalls by the shower house, and imagery shows a riding arena near the RV loops. No separate horse area is described, and nothing says horses stay at the RV sites. Kept for now (note names the horse events); drop under the horse-separation rule?
  - **RESOLVED AWH 2026-11-15: drop.** Dropped (criteria_drops.py).

- 1697 Lone Point (Lake Shelbyville, USACE; your lakefront, "some waterfont") - p3-464: the closest RV sites, 50-53 (39.4498-39.4514, -88.7395 to -88.7404), sit 10-12 m above the summer pool with the water 33-40 m away down a steep wooded bank; the other recreation.gov "lakefront" sites are 80 m+ from the water. By the bluff rule that is lakeview (same as Bo Wood 1695, downgraded in p3-463). Not changed because the value is yours: lakeview?
  - **RESOLVED AWH 2026-11-15: downgrade.** lakeview; 'some waterfont' trimmed from the --AWH note line (original kept in curation_note).

## p3-467 (IL, 2026-11-12)
- **779 Hickory Point (Sangchris Lake), season (your stored year_round, manual).** The DNR contradicts itself: the camp page says "Hickory Point and Deer Run are open all year"; the activity page says "closed the second week in January through March 31st"; the 2023 brochure says "Campgrounds are closed from mid-January through March 31". Keep year_round, or set a mid-January to March 31 closure? (Your lakefront is confirmed - 23 units flagged waterfront on the engine.)
  - 2026-11-15 booking engine (il-rdr ... /rdr/search/grid, facility 346, read 2026-11-15): last winter every one of the 54 RV units was free every night 2026-01-01..03-31; only the two cabins 029C/030C were blocked (the DNR's 'Cabins are closed November 1st through March 31st'). So the engine encodes winter closures and left the RV sites open. All 2027 nights (01-01 through the window end 05-14) show blocked at Hickory Point AND all three Deer Run loops, May included - 2027 not released yet, not a closure. Nov 18-Dec 31 2026: all 56 free. Points to keeping year_round.
  - **RESOLVED AWH 2026-11-15: keep year-round.** Reasoning in curation_note.

## p3-471 (IL, 2026-11-13)
- 15428 Chicago Northwest KOA Holiday: the only class under $50 is "Pull In, No Hookups" ($43-45, 2027). The 30 A water/electric back-in ($47-52) says 30 A class C motorhomes should rent the 30 A pull-through, which is $63 ($56.70 with KOA Rewards). Kept on the no-hookup class - drop it instead? **RESOLVED AWH 2026-11-13: keep (close enough to Chicago for an exception); curation_note written.**

## p3-472 (IL, 2026-11-13)
- 1687 Jubilee College SP: your season 04-15..11-01 matches the park page, but the page also says the Coyote Cove loop stays open for winter camping (electric, privies, no water). Change to year-round with a winter caveat? **RESOLVED AWH 2026-11-13: year-round with a caveat; season.note names the Coyote Cove winter loop.**

## p3-477 (IL, 2026-11-15)
- 1800 Fulton County Camping & Recreation Area (county, near Canton): kept for now, waterfront downgraded to lakeview. It looks seasonal-leaning and iffy: "seasonal camping fees", "Private docks that belong to seasonal campers will be mark with lot numbers", "The Fulton County Campground and Recreation website is currently undergoing maintenance", and the price page is empty ("Contact Cindy at 309-219-2041"). No nightly rate or site count is posted anywhere; the stored "$30/night electric" comes from an old note. The nightly share was not measured (no imagery count, no Google check). Drop as mostly seasonal and iffy, or keep? | 2026-11-15 lookup: county-run (the county's appointed Camping & Recreation Director) on Metropolitan Water Reclamation District land; Google 4.3 from 153 reviews (listing links a login-gated Google Sites page). Awaiting AWH. RESOLVED 2026-11-16: kept (public county campground, Google 4.3/153; AWH continued on the keep recommendation).
- 14615 Lake CampaLot (Percy, private; your lakeview) - p3-479: every unit on the shore looks annual - east shore (~38.0124-38.0132,-89.5985) trailers with roofs, decks and private docks; west peninsula (~38.0128,-89.6010) trailers under permanent roofs with a dock. 90 of 119 sites are annual (24% nightly); no site map shows any nightly site near the water (the beach is ~38.0118,-89.5990). Downgrade lakeview -> not waterfront? Left as yours. RESOLVED 2026-11-15: AWH said downgrade -> not waterfront.

## 3401 Broken Bow Campground (WI, private) - price gate? (p3-485, 2026-11-16)
**ANSWERED (AWH 2026-11-17): keep with a caveat that pricing is confusing and may be $45+$6.**
Site unreadable now (406). The 2026-10-16 copy lists sites at $36/$39 (electric) and $30, then among the extras: "30-amp Service and Camping/Travel Trailers... $45.00 | over 20' ... add $6.00". If that is the nightly rate for a 30-amp RV, a 23-ft rig is $51 (over the $50 gate); if it is something else (a weekly or extra-unit fee) it stays. Google 4.8/52. Kept and unread meanwhile.

## 3486 HTR Door County (WI, private, Good Sam Park) - price gate? (p3-497, 2026-11-16)
Cheapest RV type (Deluxe Back In, full hookup) on Newbook: $49 on May/September 2027 Tuesdays; $54 on a June Tuesday ($48.60 after the Good Sam 10%); $80.66 on a July Saturday ($72.59 after Good Sam). No gateway within 40 km. Google 4.4/584; engine sells 6+ full-hookup types nightly. The GS exception covers weekday summer nights but not peak weekends. Kept meanwhile - keep or drop?
**AWH 2026-11-16: keep.**

## 3394 Reel Livin' Resort and Campground (WI, private) - price gate? (p3-499, 2026-11-16)
Operator: "Full Hook-up Daily $50 - $55" (when each applies not stated). No Good Sam record, no member discount (a 2% Venmo discount only), no gateway within 40 km. Mostly seasonal: about 7 of 32 sites nightly (note says so). Google 4.9/216 shared with the bar; RV Life 4*/$$. Now lakeview (RVs behind the shore cabins). Kept meanwhile - keep or drop?
**AWH 2026-11-16: drop** (dropped same day, criteria_drops.py).

## 14495 Dells Camping Resort (WI, private) - "Seasonal Sites For Sale"? (p3-507, 2026-11-17)
**ANSWERED (AWH 2026-11-17): keep - strong on nightly sales, good enough.** Campsites page (saved copy read 2026-11-17) confirms the stored rates ($43.50-77) and the 3-night holiday minimum; nothing on lot sales.
About 60 of 196 sites nightly (31%, 2026 map legend; note carries the mostly-seasonal caveat). Cheapest RV night $43.50 (W/E spring/fall), summer W/E $46.50, deluxe $63, holidays $77; Staylist booking; Google 4.6/172. Its seasonal page says "stay up to date on the seasonal sites available for sale at the park" under a "Seasonal Sites For Sale" heading (listing empty) - reads like campers' units changing hands on seasonal sites, but test 5 drops a park that sells or leases lots. No lot-sale or lease terms found. Kept meanwhile - keep or drop?

## 14499 Keyes Lake Campground (WI, private, Florence) - ATV park? (p3-510, 2026-11-17)
**ANSWERED (AWH 2026-11-17): keep - general campground with ATV access.**
New owners since Oct 1, 2025. Home page: "Direct access to hundreds of miles of ATV/UTV and snowmobile trails"; About: "We are proudly ATV and UTV friendly, with direct trail access to hundreds of miles of trails"; the layout map draws "ATV Trail Access" leaving the grounds by site 7. It also sells the lake beach, ski hill and general camping. Water + 30/50A from $45 + tax (passes; summer peak unposted); 2-night weekend / 3-night holiday minimums only; booking by phone/email/form; Google 4.5/90. Seasonal $2,150 posted, 46-site map doesn't mark seasonal vs nightly (share unmeasured). Kept meanwhile as a general campground with an OHV side - keep or drop?

## 452 North Nicolet Bay (WI, Peninsula SP) - --AWH bayfront vs imagery (p3-513, 2026-11-17)
**ANSWERED (AWH 2026-11-17): go with the imagery - bayfront -> bayview.**
Not changed (--AWH value). The shore sites on the 632-644 road (~45.1705-45.1735, -87.2215 to -87.2200) are ~35-45 m from Green Bay with a conifer band and a sand beach between; imagery alone would support bayview. Keep bayfront or go to bayview?

## 13433 Pietrek Park (WI, Trempealeau County) - one horse site (p3-514, 2026-11-17)
**ANSWERED (AWH 2026-11-17): keep.** Campspot capture 2026-10-13 sells exactly one "Rustic Horse" site ("Only 1 left!") beside Water + Electric / Electric Only / Group types; its position could not be read (no headless browser installed). Kept. The county lists "one new horse camping site" and Campspot sells a "Rustic Horse" type, but neither says where it sits. The horse rule drops horse sites mixed into general loops with no separate area; does a single horse site in a county park trigger it, or only a horse area/loop?

## 3562 Pioneer Park, Prairie Farm (WI, village) - no operator presence (p3-515, 2026-11-17)
**ANSWERED (AWH 2026-11-17): keep with a call-the-village caveat** (The Dyrt review 2025-03-12, 5 stars: camps there a few times a year).
Kept for now (re-pinned out of the flowage, riverfront -> not waterfront). No village, county or tourism page mentions camping; only aggregators (The Dyrt, AllStays, RV Life unclaimed with 0 reviews). Google "Pioneer Park" 4.7/101 covers the whole village park, no phone/website. No rate, booking method, site count, season or hookups from any operator source; 715-455-1024 is aggregator-only. Drop on presence (like Melrose 3524), or keep with a "call the village" caveat?

## 453 South Nicolet Bay (WI, Peninsula SP) - --AWH bayfront vs imagery (p3-516, 2026-11-17)
**ANSWERED (AWH 2026-11-17): go with the imagery - bayfront -> bayview.**
Same question as 452 North Nicolet Bay. Not changed (--AWH). Bay-side row 844-872 (~45.1650-45.1660, -87.2215 to -87.2170) sits ~40-60 m from Green Bay behind a continuous conifer band and a sand strip; imagery alone would support bayview.

## 14502 Timber Trail Campground (WI, private) - "Equestrian camping" (p3-517, 2026-11-17)
Kept (price passes at exactly $50 + tax for 30 A, peak $55; Google 4.7/309; ~36% nightly with the mostly-seasonal caveat). The park lists "Equestrian camping" but its 2024 map draws no horse area and the Campspot site types were not read, so whether horses share the general loops is unknown. Same question as 13433 Pietrek: drop under the horse rule, or keep unless a horse loop is shown mixed in?
**ANSWERED (AWH 2026-11-17): keep.** Checked: the 2024 map (Timber-Trails-Map-7-23-2024.pdf) shows open, seasonal, lodging and tent-only sites and a group tent area - no horse site, corral or hitching area. "Equestrian camping" sits in the amenities list beside "Located near the Ahnapee State Trail (hiking, biking, & horseback riding trail)", which adjoins the park; it reads as camping for trail riders, not horse sites.

## 9308 Prairie View Park, Rosetown (SK) - local or private? (p3-523, 2026-11-18) - AWH 2026-11-20: KEEP AS LOCAL for now
Kept as stored `local`. Run by Wheatland Regional Centre, a registered charity (108205717 RR 0001) serving people with intellectual disabilities; whether the land is the Town of Rosetown's is unread (a search snippet says Tourism Saskatchewan calls it "a municipal campground", but the listing rendered empty). 35 full-service sites, phone booking, no posted rate, Google 4.8/61. If it should be `private`, the price indicator is RV Life $$ only (no posted rate), so the C$69 gate is untested.

## 9228 Fillmore Community Campground (SK, village) - presence and fit (p3-528, 2026-11-18)
Held, nothing changed (result in kept_results/9228.json). No Village of Fillmore or Tourism Saskatchewan page mentions the campground; only directories (RV Life, AllStays) carry it. Newest dated report is Campendium 2023-05-28: "FREE for the first night and $10 Canadian per night after", "There Is Electric and 1 water Spigot", "Very tight maneuvering needed if you have a trailer or anything bigger than about 20 feet". Google 3.0 from 2 reviews. Village office 306-722-3330. Nothing from 2024 or later shows it still operates. Options: drop (no presence, tight for a 23-ft rig), or keep with a call-the-village caveat as Pioneer Park (WI) was.
RESOLVED 2026-11-18: AWH - drop. Dropped via criteria_drops.py.

## 9276 Sylvan Valley Regional Park (SK) - presence (p3-530, 2026-11-18)
Held, nothing changed (result in kept_results/9276.json). Stored saskregionalparks.ca/park/sylvan-valley/ is 404; the SRPA 2026 guide lists it only under "Non Accredited Regional Parks" ("...some are operational and have employees on site while other parks may not."). No Google place, no Tourism Saskatchewan listing, no operator or RM page; only undated directories (one says no potable water). Stored counts, amps, showers and season are all unsourced. Phone 306-642-5850 unconfirmed. Trailers visible on imagery ~250 m N of the pin (49.4142,-105.8795). Like Fillmore (dropped): drop, or keep with a call-before-going caveat?
RESOLVED 2026-11-18: AWH - drop. Dropped via criteria_drops.py.

## 14985 Canora Beach Resort (SK, private, Good Spirit Lake) - long-stay / lot sales (p3-531, 2026-11-19) - AWH 2026-11-19: KEEP FOR NOW (held result applied; phone -> 306-563-6363, website -> /campground)
Held, nothing changed (result in kept_results/14985.json). C$48 + GST nightly (passes the C$69 gate), 129 full-service sites, phone booking, Google 4.3 (60). Operator: "The 129 sites are available for daily, weekly or seasonal rental" - nightly share unmeasured; home-page title "Seasonal Camping at Canora Beach Resort"; imagery shows the loops nearly full; seasonal C$2,700-3,100. The developer also sells titled RV lots in the resort ("You may park your RV permanently on these lots"; "Lakefront, Lakeview, and RV Lots available now!") - test 5 (sells or leases lots) if those lots are part of the campground. No wording discouraging nightly guests. Keep (rental campground beside a lot development, with a mostly-seasonal caveat) or drop?

## 15719 Rolling Green Fairways RV Park (AB, Lloydminster) - workforce mix (SK lead 2, 2026-11-19) - AWH 2026-11-19: KEEP (site mentions wedding guests and Christmas bookings)
Added: C$37 partial / C$42-48 full hook-up nightly on the operator's own page, Google 4.5 (216, shared with the golf course/events), RV Life 3.5*/$$ on 3 old reviews. But the welcome leads with "contract and short-term workers", and it sells weekly, monthly and May-Oct seasonal sites with no published split; Esri imagery shows pads turning over (2015/2023 mostly empty, 2024 mostly full). Nightly share unmeasured; note says so. Keep, or drop as a workforce park?

## 6541 Parkway RV Campground (Cody WY) - mobile-home park with an RV middle (p3-542, 2026-11-20) - OPEN -> AWH 2026-11-20: KEEP with the 'mostly long-term' caveat (already in the note)
Kept for now (renamed from "Parkway Trailer & RV Park" per the Cody chamber listing; dead bookyoursite link replaced by https://www.codyyellowstone.org/stay/parkway-rv-campground-trailer-village/). Campendium tags "Full-time residents present" / "Mobile homes present"; 2023 review "Full time single wides around the perimeter, RVs in the middle"; MHVillage lists it as a mobile home park. No operator site or posted rate (camper reports $40-55, 2025; RV Life $$); Google 4.3 (140); nightly share unmeasured. Note already says "Mostly long-term". Keep with the caveat, or drop as mostly residential + iffy?

## 6560 Kettle Restaurant & Base Camp RV Park (Kemmerer WY) - reviews + boom-town long-stay (p3-545, 2026-11-20) - OPEN -> AWH 2026-11-20: KEEP
Kept for now. Google 3.9 (111) - but the listing is shared with the restaurant; RV Life (RV-only) 3.5 on 5 reviews. Operator: "full hook up RV sites available daily, weekly, or monthly", April-November; no posted rate anywhere (RV Life $$, avg $40, last $45). Kemmerer is a construction-boom town (TerraPower plant); nightly share unmeasured. Under-4 reviews + possible workforce lean: drop, or keep with a caveat?

## 6358 White Mountain Road Dispersed Camping (Rock Springs WY) - inclusion (p3-547, 2026-11-20) - OPEN -> AWH 2026-11-20: KEEP (Google 'White Mountain Road Boondock' pin beside ours, 4.8 on 11 reviews; added to inclusion_evidence; pin unchanged)
Kept for now. BLM's surface-management layer puts the pin (41.54900,-109.42110) on PRIVATE land in the Union Pacific checkerboard (nearest BLM ground ~280 m S at 41.5465 or ~1.4 km E). BLM has no camping page for this road (website now the Pilot Butte Wild Horse Scenic Tour page, "most of which is on a gravel road"); the only camping evidence is an unclaimed RV Life listing (4*, 20 reviews). Unsourced "near the petroglyphs" (they are ~50 km off) and "passable to 2WD" removed from the note. Keep, re-pin to BLM ground, or drop?

## 6449 Cottonwood Lake (Bridger-Teton NF, Smoot WY) - horse loop (p3-548, 2026-11-20) - OPEN -> AWH 2026-11-20: KEEP, assume the horse areas are separate
Kept for now. FS: "On the west loop, 6 sites have hitching rails for horses", plus three corrals; the east loop is the general/ATV loop, the two loops separate branches of a Y. The FS page does not say whether the west loop also has non-horse sites. If the west loop is purely the horse loop, keep (separated); if general sites are mixed in with the hitching-rail sites, the horse rule says drop. Keep?

## 6445 Brown Mountain (Shoshone NF, Meeteetse WY) - one usable site (p3-550, 2026-11-20) - OPEN -> AWH 2026-11-20: KEEP with the one-usable-site note (already in the note)
Kept with a caveat in the note. FS: "Maximum spur length is 16 feet, with the exception of one spur of 40 feet" - 7 sites, one a 23-ft rig fits. Keep (as Lizard Creek's few-sites case) or drop as effectively under the minimum?

## 6439 Bobbie Thomson (Medicine Bow NF) - inclusion weak (p3-550, 2026-11-20) - FYI -> AWH 2026-11-20: KEEP with the caveat
Kept under the small-free-NF rule with a "check with the Laramie Ranger District" caveat: the FS no longer lists it anywhere (no page, EDW record or rec.gov); Campflare says not opened for 2026; the loop is still on imagery. A call to (307) 745-2300 would settle it if you want one.

## WY lead 4 Spread Creek Designated Camping Area (Bridger-Teton NF) — held: road layer vs recreation page - AWH 2026-11-20: SKIP Spread Creek (verdicts.jsonl), KEEP 6493 Moran Vista
Vetted as an add (held in audit/verify/leads/held/spread-creek.json, pin 43.77253,-110.49005 on spur 30290A, free FCFS, 5-night summer limit). The FS camping page's designated-sites table says "Follow Forest Road 30290 to designated sites. Some sites can accommodate larger groups and RVs" (no road warning, unlike its Mosquito Creek/Flat Creek rows), and Dyrt reviews report a 38-ft motorhome and a 24-ft toy hauler in. But the FS EDW road layer rates all 2.7 mi of FR 30290 and spurs A-D maintenance level 2 "HIGH CLEARANCE VEHICLES" - the rating that decided 497 Mower Tract (2026-10-22). Recent reviews: rougher past the first mile, 4WD suggested on the fork to sites 10-13. Moran Vista (6493) sits 1/4 mile in on the same road (FS: "Great area for large RVs"). Add with a scout-first caveat, or skip on the road rating (and does 6493 then face the same question)? I lean skip for Spread Creek and keep 6493 (the FS names it an RV area at the road's start).

## WY lead 15 Glendo Broken Arrow - 4WD recommendation tied to rain (2026-11-20) - AWH 2026-11-20: SKIP (stays skipped)
Wyoming State Parks' Broken Arrow page: the road past the Indian Point ramp "is a dirt road, with several sandy areas. Heavy precipitation can quickly make the road impassable ... we recommend camping at Broken Arrow only with smaller camping units and 4wheel drive vehicles." Skipped under the 4WD rule (agency recommendation). If you read it as wet-weather-only wording (a caveat) or know the road is fine in 2WD when dry, the add is ready in audit/verify/leads/results/glendo-broken-arrow.json (16 non-electric grass pads, 60-100 ft, $10, reserve.wyoming.gov facility 333).

## WY lead 25 Blackrock Meadows - FS summer RV area that is the winter snowmobile trailhead (2026-11-20) - AWH 2026-11-20: ADD as a summer campground (added 15747; exception written into docs/campground-curation.md)
Bridger-Teton's camping page lists "Blackrock Meadows" under "RV and Camper Van Areas - Great for large RVs" ("Large, flat area for RVs and vans ... No campfires"; free, first-come, 50+ sites per the 2025 brochure, right off paved US 26/287 ~15 mi E of Moran). The FS recreation-site layer names the same lot "Togwotee Snowmobile Trailhead" ("This large parking area offers visitors access to numerous Snowmobile trails"). Skipped under the snowmobile-parking-area rule (Sproul SS016, 2026-11-10), but unlike SS016 the FS itself markets it as a summer RV camp and the uses don't overlap in season. Say "add" and it goes in from audit/verify/leads/results/blackrock-meadows.json (not waterfront, $0, vault toilet, no water).

## 1763 Sandy Oaks Campground (Keithsburg IL) - dead site + for sale + MX park + horse sites (u-02, 2026-11-20) -> AWH 2026-11-20: DROP (dropped)
Result held in audit/verify/results/1763.json (not applied). The operator site is down (Wix "domain isn't connected", 11-15 and 11-20). LandHub lists the 76 acres for $575,000 as an "Established Sandy Oaks Campground business" with "over 70 campsites with power and water" (stored 100). Google still open, 4.7/73, phone matches, newest reviews ~a year old ("Went for the new sand mx track"; "they are restoring the park"). The stored note says it has equestrian sites riding straight onto Big River SF horse trails AND a 50-acre dirt-bike/ATV park with a motocross track that hosts races. Presence passes on Google; price only from the dead site's $25 + RV Life $$. Lean DROP: a private park whose draw is its MX/ATV park (off-road rule) with horse sites not shown separated, and no live operator page while it is for sale. Keep would carry a for-sale + MX caveat.

## 13412 Citizens Lake (Monmouth IL, city) - monthly guests get first pick (u-04, 2026-11-20) - OPEN -> AWH 2026-11-21: KEEP with a caveat (note: monthly/weekly campers get first pick)
Applied as kept (lakeview, $45/$145 wk/$475 mo, 30 full-service sites, reservations by phone with the manager). The city's reservation policy: "Reservation preference for specified camp sites will be given in the following order: Monthly, Weekly, Weekend" and "Preferably any seasonal reservations for specific sites will be made by April 1st"; but "Reservations will be accepted for: Season, Month, Week, Weekend, Overnight". Nightly share unpublished. Google 4.3/108. Is this "wording that discourages nightly guests" (drop) or keep with a caveat ("Monthly and weekly stays get first pick of sites")? Lean keep with the caveat: it ranks reservations for particular sites, and overnight stays are offered. https://www.monmouthil.org (city campground page) · map https://www.google.com/maps?q=40.9084,-90.6635

## 5975 Fordville Dam Recreation Area (Grand Forks County ND) - annual/monthly RV rates, loops packed with trailers (u-08, 2026-11-20) - OPEN -> AWH 2026-11-21: KEEP with a caveat (note: many sites long-stay)
Applied as kept ($40 overnight). The county page (Wayback 2026-08-14; live page Akamai-walled) sells "Annual RV Camping $1500, Monthly $450, Weekly $150" beside "Overnight $40", plus "Storage $225"; Esri shows both RV loops (~48.1752,-97.7618) packed with ~45-50 travel trailers in tight rows. Nothing discourages nightly guests; no booking engine or site map, so the nightly share can't be measured; Google 4.8/20. Keep (no discouraging wording, public county park), or drop as mostly seasonal? A call to the county (701-270-8493) would measure it - only on your go-ahead.

## 3369 Featherstone RV & ATV Park (Birchwood WI) - dropped as a ride-out ATV base (u-05, 2026-11-20) - OPEN (reversible) -> AWH 2026-11-21: KEEP with a caveat (RESTORED; note: mostly an ATV crowd)
Dropped under the off-road rule (as 5583 Trails Inn Quadna). Operator site: "Featherstone RV & ATV Park ... ATV Friendly ... ATV Camping on The Tuscobia State Trail", "Campers usually ride out daily ... Most rides are 5-6 hours"; ATV wash on site; ~18 full-hookup sites, cash/check by phone. Say "keep" to restore it as a general campground with ATV trail access.

## 3429 Leon Valley Campground (WI) - narrow price pass + Google 4.4 (u-05, 2026-11-20) - OPEN -> AWH 2026-11-21: KEEP
Applied as kept. Cheapest RV night $48 + 5.5% tax (just under the $50 gate), no Good Sam Park, no gateway within 40 km; Google 4.4/155; ~30% of sites nightly (note says mostly seasonal). A narrow pass with sub-4.5 reviews is the reviewer's call: keep or drop?

## ND thin-evidence small parks (u-09, 2026-11-21) - OPEN (all applied as kept; drop or call?) -> AWH 2026-11-21: DROP all four (dropped)
- **5995 Buffalo Lodge Lake** (McHenry County): ND Tourism "county park with picnic shelters, picnic tables, camping area and fishing pier"; its only camping amenity tag is "Tenting"; not on the ND HHS licensed RV park list; imagery shows grass, no pads, no RVs; stored "water and electric" unsourced (cleared). Tent-only = drop, or keep as padless primitive camping with a caveat? Re-pinned 650 m to the shelters/ramp.
- **6009 Hendrickson Park** (Sheyenne): ND Tourism listing now unpublished ("not authorized"); 2023 capture "Tent, 6 RV sites with electric"; not on the HHS list; no city/county page; grass loops around an arena with pens (RV Life reviewer: "Pull off road into grass and park"). Dead link removed. Drop for no presence, or a call to 701-996-3576?
- **6015 Coldwater Lake Park** (Ashley): ~25 trailers packed in rows against 15 stated sites; no rate published anywhere; Facebook login-walled; operator unnamed (ownership local unconfirmed). Mostly-seasonal drop, or a call to (701) 830-0110?
- **6021 Hague City Park**: no live official page; 2019 ND Tourism capture "4 full-service RV hook-ups ... one dumping station"; HHS 2025 licence "CITY OF HAGUE TRAILER PARK", 4 lots (expired 12/31/2025); pin on a Main Street intersection, no pads visible. Keep on the licence, or drop for no current presence?

## ND no-presence city parks (u-10, 2026-11-21) - OPEN (applied as kept; drop?) -> AWH 2026-11-21: DROP 6032 Monango + 6048 Sarles (dropped); KEEP 6039 Columbus + 6042 Dickey
- **6032 Monango City Park**: ND Tourism listing removed (404), last capture 2020 ("4 sites"); no city site; not on the ND HHS licensed list; only current description is Campendium's (two 30 A outlets on the park building, RVs on grass); no pads on imagery. Unsourced 30 A / flush toilets / $0 fees cleared.
- **6048 Sarles City Park**: ND Tourism listing removed (404); last capture 2023-03-27 "Primitive camping, shelter with tables and water"; no city site; not on the HHS list; imagery a treed lawn block, no pads, lanes or RVs. Dead link removed.
- Weaker (lean keep): **6039 Columbus City Park** (2025 capture "Tent, 2 RV sites with electric"; listing unpublished since; stored website was Columbus, MONTANA - both links removed) and **6042 Dickey City Park** (2025 capture "12 RV sites, electric/sewer hook-ups, dump station"; listing unpublished; dead link removed).

## 4097 Hazen's Notch Campground (Montgomery Center VT) - $50 exactly + seasonal lean (u-11, 2026-11-21) - OPEN -> AWH 2026-11-21: DROP (dropped)
Applied as kept. Operator site (headless 2026-11-21): $50/night (was $40 in 2025-07, $30 in 2017), weekly $300 / monthly $900 / seasonal $2,100; phone booking only; 30 RV + 20 tent-or-trailer sites. At the $50 line, not over it; no Good Sam, no member discount, no gateway within 40 km (Montreal 113 km). Google 4.5/17. 2026 reviews: "Most of the people there seem to be seasonal campers"; one ~July 2026 guest arrived to find the grounds rented for a private biker party ("50 bucks each if we wanted to join"). Leaf-off imagery: ~12 trailers over-wintering (~8 with decks/sheds). Nightly share unmeasurable (no engine/site map), estimated 10-50%; no discouraging wording. Keep (with the seasonal caveat the note carries) or drop on borderline price + seasonal lean?

## 5979 Strasburg Campground + 6010 Bisbee City Park (ND, cities) - phone-only, still unread (u-08..u-10, 2026-11-21) - OPEN -> AWH 2026-11-21: WAIT for a weekday (look up both city office numbers, then ask AWH before any call) -> AWH 2026-11-23: KEEP BOTH with a call-city-hall caveat (calls failed on the service); city hall numbers stored as phone, verify_scan stamped. CLOSED
- **5979 Strasburg** (City of Strasburg): no web page of its own. Evidence: the ND HHS licensed RV park list (24 lots, City of Strasburg), Google "Strasburg Campground" 4.6 from 11 reviews, RVs on imagery. Lean KEEP.
- **6010 Bisbee City Park** (City of Bisbee): only the ND HHS licence (5 lots, 302 Main St); the same city also runs 15679 Big Coulee Dam. Drop, keep, or call.
- Neither entry has a phone stored. AWH asked 2026-11-21 (a Saturday) whether the offices were open: no, ND city offices keep weekday hours and the campgrounds are closed for the season. Options offered: keep Strasburg and decide Bisbee now, or look up both city office numbers for a weekday call (dialmcp only on AWH go-ahead).
- Numbers found 2026-11-23 (no call yet; AWH plans a weekday-afternoon call): **Strasburg City Hall 701-336-7712**, 713 Main St (the city's own contact page, strasburgnd.govoffice3.com; hours Mon-Fri 8:00-4:30 Central outside summer). **Bisbee City Hall 701-656-3382**, 302 Main St (countyoffice.org only, no official city page; 302 Main St is also the address on the park's ND HHS licence).
- 2026-11-23 ~8:15 Central: AWH OK'd calls to both; both failed before ringing (dialmcp speech backend 'deepgram connect: expected 101, got 402' - a billing fault on the service side). Not yet asked; retry when the service works, or AWH calls.

## English Pale Campground and Resort (Melrose WI, private lead, 2026-11-21) - OPEN (held, not added) -> AWH 2026-11-21: SKIP (verdicts.jsonl)
- Passes every gate: 5 rustic RV sites (60-ft gravel pads), $35.30 for 2 + tax, Hipcamp-only booking (live, 54 of 55 positive) plus its own site with rules, rates and phone; Google 5.0/25. Not waterfront (wooded bluff ~250 m above the Black River). Closed early for 2026 (Sep 24), no 2027 date.
- The question: guests must be 21+, and nudity is tolerated for sunbathing at the sites, beach and sundeck ("not a nudist campground"). Some weekends the whole property goes to one group. Add (with an adults-only, clothing-optional caveat) or skip? Result held at audit/verify/leads/held/english-pale.json.

## 6021 Hague City Park (ND) - newer evidence after the drop (lead 33 check, 2026-11-21) - OPEN -> AWH 2026-11-21: RE-ADD (restored with a camper-reported-rate caveat)
- Dropped this morning on AWH's word (thin evidence, no current presence). The Hague Camping lead agent found a Campendium camper review dated 2026-08-02 ("Nice little city park", 3-4 full hookups, warm showers, tents $15 / full hookups $30) and another dated 2025-10-28. A public campground carries no presence rule, but no official source has turned up. Re-add with a caveat (camper report, call the city), or leave it dropped?

## 5873 Brooks Memorial Park (Martin SD, city) - inclusion unconfirmed (p3-560, 2026-11-21) - OPEN -> AWH 2026-11-21: DROP
- No city or chamber page mentions camping (the chamber lists picnic shelters only). The Dyrt calls it walk-in tent camping ("Park in a lot, walk to your site"); a 2022 camper: "a very small Parky area that I would not suggest pulling a large trailer down to". Our stored detail (two free 15 A sites at the shelter, gravel lot) came from Campendium, which refuses automated reads. Imagery: a small dirt lot on the park's south edge.
- Local parks are exempt from the presence rule, but nothing current shows RV sites. Lean DROP (tent/walk-in); alternative: keep with a call-the-city caveat ((605) 685-6525, City of Martin). Result moved to results/applied/.

## 5817 Bob's Resort (Gettysburg-area SD, private) - long-stay mix unmeasured (p3-565, 2026-11-21) - OPEN -> AWH 2026-11-23: KEEP (the motel caters to nightly travelers, so the campground very likely welcomes them too)
Operator: 'Sites are available on a nightly, weekly, monthly, or seasonal basis'; 'If you are looking for long term, we have yearly and seasonal rates, you can park your mobile home or build a cabin'. $45 nightly full hookup 50 A, weekly $250, monthly $650; 79 sites on the 2026 map; phone booking (ResNexus is the lodging's, not opened). Summer imagery shows the loop nearly full beside a ~100-unit mobile-home park. Nightly share unmeasurable. Kept for now (dated nightly rate, current map, Google 4.4/345 shared with motel + steakhouse). Keep, or drop as seasonal/residential?

## 5814 Ingalls Homestead (De Smet SD, private) - $50 + per-person admission (p3-567, 2026-11-21) - RESOLVED (AWH 2026-11-22: keep with a caveat)
4 back-in water/electric sites, $50 a night (exactly at the gate), booked by email with a 50% deposit, grounds open May 1-Oct 31. Admission $21.15 a person, charged once per stay, 'required if you plan to be on our grounds during our open hours'. Under the mandatory-fees rule two adults' admission ($42.30) on top of a one-night $50 puts it well over; no gateway within 40 km, no Good Sam. Is the admission mandatory for campers (camping is on the grounds), so drop on price - or optional (arrive after hours, leave before opening), so keep with a caveat? Kept for now.

## 5876 Bison City Park (Bison SD, local) - no current presence (p3-575, 2026-11-22) - RESOLVED (AWH 2026-11-22: drop)
No town page, no phone, no Google listing, no booking engine. The only evidence it operates is one ParkAdvisor review from May 2023 ($20, water + electric, pay showers, dump). Same shape as the ND city parks you dropped on 'no current presence' (Monango, Sarles) and Brooks Memorial here. Drop? Kept for now with the stored values marked unconfirmed. (5867 Veblen City Park, same batch, has a July 2025 RV LIFE stay report at $10 - kept with it as the source.)

## 14591 385 Grill & Campground + 5818 Bulldog Creek (Black Hills, private) - ride-from-your-site OHV parks? (p3-576, 2026-11-22) - RESOLVED (AWH 2026-11-22: keep both with a noise caveat)
Both are general campgrounds (nightly sites, 50 A, cabins; 385 Grill has a restaurant) that market trail riding hard. 14591: "Direct ATV & OHV trail access from your campsite into the Black Hills ... No trailering. No driving to a staging area." 5818: "easy trail access to 700+ miles of motorized trails just behind BCC". No agency noise warning on either. I kept both as general campgrounds with an OHV side (the Big Scrub / Mack Lake reading). Keep, or drop as camps that exist for the riders?

## 5878 Lake Pocasse Campground (Campbell County, near Pollock SD, local) - no current presence; town parks instead? (p3-577, 2026-11-22) - RESOLVED (AWH 2026-11-22: re-pointed as 'Pollock Town Park (East)' on the east-side lakeshore park; FCFS, $10 suggested donation)
No county page, Google listing or review for a Lake Pocasse campground; the stored facts come from a CampingRoadTrip table marked '2012 Rates'. Pollock's own lodging page (pollocksouthdakota.org/lodging) offers 'Pollock North Park Camping - First come, first serve... no electrical hook-ups... Suggested donation of $10 per night' and 'Pollock East Park Camping... only four 110 electrical hook-ups', without saying where either park is (Pollock sits on Lake Pocasse). Drop it, or re-point it at a town park (I'd need to place North/East Park first)? Kept for now; its stored 'reservations by phone' is contradicted (FCFS, donation).

## 804 Hampton Beach State Park RV campground (NH, --AWH 'coastal dunes') - which on-water value? (p3-582, 2026-11-23) - RESOLVED (AWH 2026-11-23: bayfront)
Verifier: the 29 sites are a paved/gravel lot; the front row (001 42.89772,-70.81520 to 014 42.89737,-70.81287) is ~15-25 m from the riprap edge of the Hampton River mouth / harbor inlet over open ground. RA tags 001-014 'Riverfront' and 015-016 'Oceanfront'. On-water either way (the map's 'On the water' filter counts both); the question is only whether `bayfront` (harbor inlet edge) describes it better than `coastal dunes`. Left as the --AWH value. Kept despite $70 a night: the price gate does not apply to a state park.

## 4110 Jericho Mountain State Park (NH, state) - OHV park or general campground? (p3-583, 2026-11-23) - RESOLVED (AWH 2026-11-23: keep Jericho Mountain with the ATV caveat; drop Jericho Gateway 14368)
For OHV: park page 'provides opportunities for miles of trail riding for ATV, UTV, trail bike, and snowmobile enthusiasts ... The park also includes a 20 site ride-in/ride-out campground'; 'The campground connects to the 75 miles of OHRV trails at the park, as well as ... the 1000 mile of trails in Coos County'; RA 'ATV trail within park leading from campground'; riders reach the trails on the campground roads. Against: swim beach and boat launch on Jericho Lake (no gas motors), Jericho Falls hiking, the 2019 info sheet 'The campground is not considered an ATV riding area', and a new 19-site full-hookup (50 A) RV loop opened for 2026 ($60; base sites $35). Precedents: Big Scrub 4731 and Mack Lake 3756 kept (agency campground with its own OHV trailhead); the PA ATV-trail-system sites dropped. Applied as verified and kept pending the call; water lakeview -> not waterfront (170 m+).
- Related (p3-585): **14368 Jericho Gateway Family Campground** (private, Berlin), next door: home page 'direct trail access to Jericho Mountain State Park, Ride the Wilds ... There is no reason to trailer your machine anywhere after you arrive!'; primitive RV sites (water delivery, septic pumping), daily $35 / weekly $210 / monthly $700 + 'Extended Stay'; RoverPass offered no RV site type on any 2027 test date (only 9 primitive tent sites); ~45-50 RVs on fall imagery; Google 4.6/50. Applied as verified and kept; if Jericho is ruled an OHV park this one reads as a rider base too.

## 15438 Renfro Valley KOA Holiday (KY, private) - does the $5 parking permit count toward the price? (p3-593, 2026-11-24) - ANSWERED
Cheapest site a 23-ft rig fits is $50 (back-in water/electric, 2026-10-19 quote; koa.com now behind Turnstile), exactly at the gate. The campground page says "ALL guests must register at the office to obtain a parking permit at $5 per person, $5 per day, & $5 per vehicle". If that binds registered campers (not just day visitors), the real night is $55+ and it is a drop under the mandatory-fees rule; read as a visitor charge, it stays. Kept for now; no gateway within 40 km (Louisville 157 km), Google 4.2/568.
Calls to 606-256-2474 (dialmcp, at AWH's request): 2026-11-24 09:02 ET and 10:08 ET both went to voicemail, no message left. Try again later or another day.
**AWH 2026-11-24: keep it in** - his read is that the permit fees are not for registered campers. No change to the entry.

## 14636 Myers Landing RV Resort (TN, private) - keep at a 7-13% nightly share? (p3-599, 2026-11-24) - ANSWERED
$35 nightly ($45 holiday weekends), Google 4.6/110. Nightly sites are only "campsites (1-13) ... around the pool" (the engine lists 10); the operator leads with "Seasonal - Most Sites $2,000 + Electric". Against the operator map's ~140 sites the nightly share is 7-9% (under the 10% line); against RV Life's 100 sites it is 10-13% (inside the keep-with-caveat band). Kept for now with a "Mostly seasonal" note.

**AWH 2026-11-24: drop.** Removed via criteria_drops.py.

## 4484 Hatchie Cove Campground (TN, private) — p3-602, 2026-11-24 — ANSWERED: keep (AWH 2026-11-25)
Seven RV sites near BlueOval City; only site 6 is sold by the night online (~14%), the rest go by phone, and it markets stays "for work". $40 a night, 50 A full hookups, Google 4.8 (70). Kept in the 10-50% caveat band (note says mostly longer stays); Myers Landing was dropped at 7-13%. Drop if you'd rather not have it.

## 4400 Natchez Trace SP, Cub Lake Campground (TN, state) — p3-603, 2026-11-24 — ANSWERED: leave as is (AWH 2026-11-24)
On reserve.tnstateparks.com every Campground One night is Unavailable from 2026-11-29 to the end of the horizon (2027-11-23), while Pin Oak and Campground Two (from 2027-08-01) are offered. No park page explains it (renovation?). Options: leave as is until a notice appears, add a "not bookable in 2027" caveat, or a phone call to the park (731-968-3742) - your OK needed for a call.

## 4515 Windy Rivers Campground (TN, private, Holston River) — p3-605, 2026-11-24 — ANSWERED: drop (AWH 2026-11-25)
Facebook-only operator (page unreadable without login); Hipcamp listing is an unclaimed placeholder. Google 4.6 (54) with phone 423-585-7927 is the presence; price rests on RV Life $$ only. Imagery shows tightly packed trailers with sheds and decks, so it may be a long-stay park - and a long-stay park needs a posted nightly rate or booking site, which this lacks. Waterfront downgraded riverfront -> riverview. Keep, or drop as probably long-stay?

## 14634 Coal Creek Campground (TN, private, Rocky Top) — p3-606, 2026-11-25 — ANSWERED: keep (AWH 2026-11-25), general RV park with an OHV side
18 full-hookup pull-throughs, $40 every date tried on its own booking engine, Google 4.5 (51). OHV side: the home page leads with "Access to Windrock Park and Royal Blue Off-road Riding Trails", the rules let early arrivals "access the trails" and mention "extra parking in the stage area". Against: "2.8 miles from campground to trail head. YOU MUST HAVE A WINDROCK RIDING PERMIT", and it also markets the Devil's Triangle motorcycle roads and Norris Lake. Read as a general RV park with an OHV side (like Windrock Gap 4514). Drop if you read it as an OHV base.

## 4498 Outer Haven Campground (TN, private, Cosby) — p3-608, 2026-11-25 — ANSWERED: drop (AWH 2026-11-25), applied
New park (opened 2025), 17 RV sites, ~6 miles from the Smokies' Cosby entrance (gateway, so its $75 Airbnb night passes). The RV page leads with "***Now offering monthly rates. $800 All RV sites." and only site 17 is sold by the night online (Airbnb); the other 16 have no online nightly channel or posted nightly rate. Google 5.0 from 6 reviews; own website with phone. Nightly share can't be measured (at least 1 of 17); under the 10% line it would fail like Myers Landing. Keep, or drop?

## 26 Cardens Bluff Campground (TN, Cherokee NF, Watauga Lake) — p3-609, 2026-11-25 — ANSWERED: lakeview (AWH 2026-11-25), applied
Stored lakefront rests on your note "site 29 is the only RV site on the Lake. --AWH". Measured: site 29 (36.313511,-82.117738, the one RV site rated 30 ft) is on the bluff top at 610.9 m (3DEP), ~14 m above Watauga's 597.1 m summer pool, with the ground reaching the water in ~25-30 m at ~27° under continuous canopy. By the kayak test that is lakeview. rec.gov tags 25 and 28 "Lakefront", not 29, and neither is rated for a 23-ft rig. Left lakefront; downgrade to lakeview, or keep on what you saw there?

## 14644 Frank's at Cane Hollow RV Park (TN, private, Sparta) — p3-611, 2026-11-25 — ANSWERED: keep for now, re-check in 2027 (AWH 2026-11-25)
Its Campspot terms post "$39 a night plus ALL TAXES" (Google 4.5/188, Good Sam and military 10%), but Campspot now lists zero sites on every date from 2026-11-30 to 2027-06-12 (it priced four RV types at $41.99 in October), and the terms speak of residents and lot-rental due dates. It may have stopped selling nights online. Kept for now. A short call to 931-761-2267 would settle it - may I place one?
AWH 2026-11-25: call approved. Called 2026-11-25 ~12:20 CT: answered, hung up within seconds of the AI disclosure ("Hello?" twice, no conversation). Still kept; status unsettled.

## 13391 RV Campground at Camp Jordan Park (TN, City of East Ridge) — p3-613, 2026-11-25 — ANSWERED: drop (AWH 2026-11-25), applied
The city says the RV lot "is available only in connection with events held within the park" and also "RV sites are available only on weekends and during special events." Booking is RecDesk (log-in needed, so I couldn't test an ordinary weekend). $30/35, 56 pads, 30 A, 4 days' notice. Keep (weekends bookable), or drop as event-only like a fairground that doesn't rent ordinary nights?

## 12370 Leapin' Lizard RV Ranch (CA, private, Ocotillo Wells) — p3-619, 2026-11-26 — ANSWERED
Off-road scope question. The operator: "Come to the Largest ATV Adventure Park", "we have a gated OHV entrance to an idle in area inside the RV Park", "Easy riding access to the Ocotillo Wells State Vehicular Recreation Area"; riders push machines out "across Kunkler Lane to the dirt trail before starting"; park map shows a "GATED OFF-ROAD VEHICLE ENTRANCE". Against: pool, spa, playground, no riding inside the park; Good Sam Park, $40-60, Google 4.7 (87), phone booking. Read as a riders' base camp (drop) or a general RV park with an OHV side (keep)? Kept for now.

**AWH 2026-11-27: keep with a caveat.** Note now warns of off-road riders, ATV traffic and engine noise.

## 12359 Wildcat Recreation Area (CA, USACE Eastman Lake) — p3-622, 2026-11-26 — ANSWERED
Horse-separation question. rec.gov: "includes three equestrian sites with horse corrals"; all 19 sites are one loop ("WCAT"); equestrian W16-W18 sit together at one end of a lobe (37.2083-37.2089,-119.9660..-119.9663) with standard sites W19 and W01 beside them. 16 general sites, $20, year-round. Read under the 11-17 ruling (a few sold horse sites in a general campground = keep, like Pietrek) or the 11-12 one (horse sites mixed into the general loop = drop)? Kept for now.

**AWH 2026-11-27: borderline - keep with a caveat** naming the sites next to the stalls (W16-W18 corral sites; W19 and W01 adjacent). Done in the note.

## 12347 Ivanpah Dry Lake East (CA, BLM) — p3-628, 2026-11-26 — ANSWERED
Inclusion is weak. BLM's only page for the area (Ivanpah Windsailing SRMA) never mentions camping; it says gates are locked "during wet seasons" and "Individual use of the dry lake bed for non-motorized sports is allowed with a permit". Needles FO's camping list omits Ivanpah. Only RV LIFE (4 reviews) supports overnight use; imagery at the pin shows playa edge by the railroad and a fenced pond installation, no camp vehicles. Not an FS small-free-site case (no agency ever listed it). Kept for now; drop?

**AWH 2026-11-27: drop.** Removed via criteria_drops.py.

## 277 Kirk Creek (CA, Los Padres NF) — p3-629, 2026-11-26 — ANSWERED
Stored waterfront 'coastal dunes' (--AWH). The camp is an open bluff top above the ocean with no dune field; under the current vocabulary it reads as 'coastal walk'. Not changed because the value is yours. Change to coastal walk?

**AWH 2026-11-27: switch to coastal walk.** Done.

## 12260 Obsidian (CA, Humboldt-Toiyabe NF) — p3-631, 2026-11-26 — ANSWERED
FS page and rec.gov both say "This campground is best suited for small vehicles and tent camping." No site lengths, no 4WD/clearance wording, no explicit "trailers/motorhomes not recommended"; ~3 mi of unpaved Little Walker Rd (FR 066). Kept with the line in the note. Drop?

**AWH 2026-11-27: keep with the caveat** and a note to call about vehicle size. Note now says to call the Bridgeport Ranger District (phone 760-932-7070).
- (CA lead 2, 2026-11-29) Big River Campground, Jackson DSF: SKIPPED on the 2016 JDSF Recreation Plan's campground-specific "not a good site for RVs or vehicles with trailers"; the same plan's table lists 2 of 5 sites as "Tent and RV" with the same size-dependent footnote Dunlap 15773 carries. Add it like Dunlap instead (state, $20 FCFS, 6 sites, outhouse only, no water, mid-May to end Sept, pad size unclear)? Facts in audit/verify/leads/results/jackson-dsf-big-river.json. **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): ADD like Dunlap (ruling 1); queued for a lead vetter.** ADDED 2026-11-30 as 15797.
- (CA lead 4, 2026-11-29) Upper Grays Meadow ADDED 15775 beside 12285 Lower Grays Meadow (renamed to the lower loop in p3-619). The loops are 449 m apart on one rec.gov facility (232052), short of the ~1 km split rule; kept separate because FS publishes separate pages, each loop has its own gate, and the lower loop alone stays open free in winter. Alternative: drop 15775 and rename 12285 'Grays Meadow Campground' (sites 1-52). Creekside on 15775 rests on rec.gov naming sites 10/12/13/14 'closest to the water' + hydrography 3-6 m + level 3DEP transects (canopy, no open apron). **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): keep separate (ruling 3).**
- (CA lead 7, 2026-11-29) 11614 Bow Willow (Anza-Borrego): the park's road report (parks.ca.gov page_id=30308, updated 10/30/2026) now rates "Bow Willow Camp" 4WD / Poor ("Sandy. Road has become washed out on some sides due to recent rains"). The 4WD rule would drop it, but this reads as a storm washout rather than a standing requirement. Drop, mark temporarily_closed-style caveat, or leave until the report changes? (Kept unchanged meanwhile.) **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): keep with a dated road-report caveat + call (ruling 8); done.**
- (CA lead 11, 2026-11-29) Ortega Flats ADDED 15779, ~700 m from 11812 Live Oak (Caspers Wilderness Park): under the ~1 km split rule; kept separate as its own OC Parks engine facility (1063) on its own spur with all-electric $26 sites vs Live Oak's non-electric $20. Fold into 11812 instead? **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): keep separate (ruling 3).**
- (CA lead 12, 2026-11-29) Senator Wash South Shore ADDED (BLM, $15 FCFS, lakefront): camping is parking on ~600 m of open GRAVEL beach with no pads (BLM: 'large gravel beaches'; dozens of fifth wheels/motorhomes in imagery; camper: 'easy access'). Kept as gravel, not the bare sand the no-sand rule targets - confirm, alongside Cisco Beach / Bridgeport. Also inside the Imperial Dam LTVA boundary (12348, pin 200 m away); unclear whether an LTVA permit covers it Sep 15-Apr 15. **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): gravel is fine (ruling 5); LTVA-permit doubt + call BLM added to the note.**
- (CA lead 13, 2026-11-29) Senator Wash North Shore ADDED (BLM, $15 FCFS, lakefront in the coves): same gravel-beach question as South Shore 15780; road is a 'long rocky gravel road' (campers 2023-2025: a 2WD ProMaster and a Camaro made it; one says high clearance needed 'in some spots'); BLM silent on access, so kept under act-only-on-the-agency. **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): gravel is fine (ruling 5); LTVA-permit doubt + call BLM added to the note.**
- (CA lead 15, 2026-11-29) Woodside (Salt Point SP) ADDED: ReserveCalifornia lists a 10-ft overhead clearance at every Woodside site (and the Gerstle Cove sites sampled) - under EKKO's ~10.5 ft but reads as an engine placeholder beside a 36-ft motorhome limit; kept. Same field may sit on other ReserveCalifornia parks. **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): uniform engine field is a placeholder (ruling 2); clearance caveat in the note.**
- (CA lead 25, 2026-11-29) Ruby Van Deventer County Park (Del Norte, $20 FCFS, riverview) ADDED with a fit caveat: county says only 'tent campers and small RVs' (no length; Florence Keller on the same page says 32 ft); Campendium/Dyrt carry an unsourced 20-ft max and 2019-20 reviewers say 19-20 ft, but a 31-ft Class C got into riverside site I-5 (2019) and a 2026 Class C 'barely fit' the entrance. The 2026-09-28 local-gap pass had excluded it on '19 ft' (no county source for that). Kept under the unclear-pad rule - drop instead? **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): keep (ruling 1); note already carries the caveat and call.**
- **CA lead 41 Peg Leg (ABDSP, 2026-11-29) - SKIPPED, reversible:** paved/gravel lot off S-22 inside the park with a park-built vault toilet; ABDNHA (the park's nonprofit partner) lists it as "a primitive camp area", but State Parks' own map, GIS primitive-camp layer (8 areas) and Google map omit it - so it reads as the park-wide "backcountry is a camping facility" rule, not a designated lot (Yaqui Pass 15794 is marked). Count the nonprofit listing + toilet as designation? If yes it adds in the 15794 shape (pin 33.2952,-116.2982; result file leads/results/peg-leg-abdsp.json). **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): stays skipped (ruling 4).**
- **(p3-698/701, UT 2026-11-30) ATV marketing consistency:** I DROPPED 10175 Monroe Canyon RV Park (operator 'Heart of the Paiute ATV trail system', 'hop on an ATV trail directly from the park', ATV Rentals link; $44, Google 5.0/244) and KEPT 10177 Ballard RV Park (55 full-hookup pull-throughs on I-70; one 'For the ATVers: ... ride from the park' paragraph; Google 4.5/379). UPDATE p3-706: also DROPPED 10173 South Forty RV Park (Junction; 'perfect base camp ... begin your adventure the moment you leave your site', 'gateway to the Paiute ATV trail system', ATV wash; $44, Google 4.6/211) - same pattern as Monroe Canyon. UPDATE p3-710: also DROPPED 10172 Rocky Ridge Resort (Paiute Trail ATV base with ATV/UTV rentals, $45 + tax). Kept 10167 Piute Trail RV Park ($22, 'easy access to the Piute and Fremont ATV trails' - one line, an ordinary park). All reversible - say if these private Paiute-trail parks should come back as general parks with an ATV side, or Ballard go. **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): restore 10175/10173/10172 with an ATV-noise caveat (ruling 6); done. Ballard and Piute Trail stay.**
- **10147 Crazy Horse RV Resort, Kanab (p3-708, 2026-11-30):** kept. Its policies page reads "Children: not allowed / Infants: not allowed / Not Suitable for toddlers and children under 12", but the yurts are marketed "Ideal for couples, families" - looks like rental-unit template text. Left as an ordinary park; say if it should be treated as adults-only. **ANSWERED AWH 2026-11-30 (default rulings, docs/campground-curation.md): ordinary park (ruling 7); children-policy conflict + call in the note.**
- **9976 Blackhawk (UT, p3-716):** rec.gov catalog has no plain family loop - loops A-D are 21 group sites, loop E 15 equestrian sites that rec.gov says "campers without horses are allowed to reserve"; its description still mentions single/double family sites. Kept (temporarily closed to 2027-07-15 for the fire rebuild anyway). Drop as group/horse-only, or keep? **ANSWERED AWH 2026-11-30: drop** ("nothing about blackhawk ... matches our criteria"); dropped.
- **10071 Bountiful Peak (UT, p3-716) - ANSWERED AWH 2026-11-30: keep with a caveat** (tent-only listing read as boilerplate against the 24-ft trailer figure; note warns of low branches / unlevel sites). Restored.

- **Balsam 9991 / East Fork Bear River 10058 (one fitting site) - ANSWERED AWH 2026-11-30:** keep with caveat + call (ruling 1); done.
- **Lead (AB, 2026-11-30): Lake Louise Soft-Sided Campground (Banff, Parks Canada)** not in the DB. The AB sweep (RV Life detection) entered only the hard-sided section (8800); no skip was ever recorded. Parks Canada: 206 unserviced reservable sites, May 29 - Sep 23 (2026), drinking water, showers, flush toilets, dump; "small motorhomes and trailers up to 7 meters (24 feet)"; inside an electric fence. Open question: whether a hard-sided motorhome may book it (page bars soft-sided units from the hard-sided section, says nothing the other way). Queued to vet after UT lead 3 as its own entry (default ruling 3: across the river, own season and count). **SKIPPED 2026-11-30 (rig fit):** hard-sided units are not barred, but the Parks Canada Reservation Service offers no "Trailer or Motorhome up to 24ft" class on any of the 206 soft-sided sites (80 tent, 70 tent+van/pickup, 45 +tent trailer, 11 "Trailer or Motorhome up to 21ft"); the page's 24 ft is not bookable. EKKO books 8800. A call to Parks Canada Banff could overturn it.

## Arizona phase 7 (2026-11-30)
- **11471 Buckeye Equestrian & Events Center** (p3-728): kept - stalls are in 9 barns sold separately, the RV park is its own lot, Campspot sells nights to anyone ($35-50). Reversible: the reservations page speaks to guests "with you and your equine partner". Keep?
- **11403 Bartlett Flat** (p3-728): dropped under the open-beach sand rule (no pads; rigs park on the bare lakeshore flat). Same pattern likely for Roosevelt Lake's Bermuda Flat / Crabtree Wash shoreline areas in later batches.
- **11344 Kofa NWR Palm Canyon Road** (p3-729): dropped - refuge map marks Palm Canyon Road 'Any High-Clearance Vehicle' (newest map 2021). Reversible if you know the road is fine for a 2WD motorhome.
- **Santa Catalina RD 22-ft wording** (p3-730): Molino Basin 11404 'Trailers and RVs under 22' permitted' and Rose Canyon 11412 '22 feet and less ... small motor homes permitted' (rec.gov RV sites Trailer to 22 ft) - kept as district boilerplate with a call-to-confirm caveat. Drop both if 22 ft should count against a 23-ft rig here.
- **11575 Western Sky Airpark** (p3-732): kept under ruling 6 with an off-road-traffic note - the Arizona Peace Trail crosses the property and UTVs "ride straight out from your site". Drop if the trail crossing counts as riding on its own grounds.
- **11468 Apache County Fairgrounds** (p3-732): dropped - no county/city/fair page mentions RV camping, the stored phone matches nothing, only one RV Life review (July 2025, $25). Reversible if you know it rents nights.
- **11536 Coronado Trail RV** (p3-734): dropped - the rules page is headed "55+ Mountain Retreat RV Park" and other pages say "quiet adult RV park", at exactly $50 cash-only with no gateway. A call would settle the age rule; reversible.
- **11357 Willard Springs Dispersed** (p3-741): kept with a call-the-ranger-district caveat. The Coconino road data classes FR 253 past mile 0.8 as maintenance level 2, "HIGH CLEARANCE VEHICLES" / "Not Maintained for Passenger Car", but the MVUM shows it open to all vehicles and ML2 is the standard class for Forest dispersed roads (a classification, not a page warning like Kofa's). Drop it, and every dispersed corridor on an ML2 road, if the class alone should count.
- **11383 Bermuda Flat** (p3-742): dropped like Bartlett Flat 11403 - FS 'no designated campsites at this shoreline area', unpaved, bare sand/dirt clearings on the Roosevelt drawdown flat. Counterpoint: FS also calls it 'expansive grassy areas' reached on graded roads. Reversible.
- **14833 Desert Trails RV Park, Tucson** (p3-744): dropped as "Adults 40+ only" under the adults-only = 55+ rule; otherwise passes (Campspot $53 incl. fee, Saguaro NP 8 km gateway, Google 4.2/280). Restore if 40+ shouldn't count.
- **14841 Encore Foothill Village, Yuma** (p3-744): all ages, dropped on the peak (January) rate $59 / $53.10 with Good Sam; June passes at $49.50.
- **14834 Diamond J ("Justin's") RV Park, Tucson** (p3-745): dropped on 'Adult RV Park' under the adults-only = 55+ rule; otherwise passes ($50 incl. taxes, Google 4.0/218). Restore if a bare "Adult RV Park" shouldn't count.
- **11514 Hidden Oasis, Wikieup** (p3-745): dropped - residential long-stay wording plus no posted nightly rate ("Call us"), so long-stay test 2 fails; its RV Life $$ can't stand in there. Old domain is a placeholder; current page wikieup.org/shaded-rv-sites/.
- **11456 La Paz County Park** (p3-745): riverfront -> riverview because the park map says RVs belong in the RV section; imagery shows rigs on the riverside ramada sites, so restore if that rule isn't enforced.
- **11527 Norma's RV Park, Wikieup** (p3-746): dropped - mostly full-timers, no operator website or booking channel (only camper-report rates $35-40 and Google 4.1/92), so long-stay test 2 fails. Restore if a Google listing + phone should carry a mostly-resident park.
- **11399 Owl Creek (BLM)** (p3-746): kept with a caveat; BLM's byway text says 2WD high-clearance and nothing over 40 ft for the whole byway, but the campground is ~4 mi in from US-191. Drop if high-clearance wording should count under the not-4WD rule.
- **11400 Riggs Flat (Coronado NF, Mt Graham)** (p3-747): dropped like Kofa 11344 - FS guide 'High-clearance recommended on dirt', steep narrow switchbacks, and 'Vehicles (including trailers) longer than 22 feet are not recommended' on AZ 366 (EKKO 23 ft). The length line is on every Pinaleño page; the high-clearance line is the Swift Trail guide's. Restore if you've driven Swift Trail or think a 23-ft 2WD motorhome is fine.
- **11505 Quartzsite RV Resort** (p3-747): dropped on the winter rate ($55-81.25 Nov-Jan, no gateway, no Good Sam); $39 off-season.
- **11497 Stampede RV Park, Tombstone** (p3-748): dropped under the borderline-price rule - CampLife $47.95-49.95 in Oct but camper reports $52-55 this fall, Google exactly 4.0/281, operator site a 'coming soon' placeholder. Reversible.
- **11569 Snowbird West, Salome** (p3-748): dropped with Norma's - Facebook-only snowbird dry camp, no website/booking channel, rate only a 2025 camper report. Restore both if Google + phone should carry these.
- **11511 Yuma Riverfront KOA** (p3-750): dropped on the January rate ($60, $54 with KOA Rewards; only July reaches $50). Reversible.
- **11352 Garland Prairie Road Dispersed** (p3-750): kept with the same ML2 'high clearance' road-class caveat as Willard Springs 11357 - one ruling covers both.
- **11362 Snyder Hill BLM (Tucson)** (p3-751): dropped under ruling 4 with Lone Tree 11394, Blankenship Wash 11393 and Yuma VFW 11392 - no BLM page or map names any of them. Snyder Hill is long-known and heavily reviewed; restore with a call-the-Tucson-FO (520-258-7200) caveat if you'd rather keep it.
- **11434 Crabtree Wash Shoreline Area (Apache Lake)** (p3-753): dropped under the sand rule like Bartlett Flat 11403 - no designated sites, camping on a bare wash-mouth flat at/below full pool. Reversible.
- **11428 Arcadia / 11438 Cunningham (Swift Trail, Pinaleños)** (p3-753): kept with caveats - FS recommends RVs ≤22 ft on the AZ 366 switchbacks. EKKO is ~23 ft; say if you'd rather drop them.
- **11427 Margies Cove West (BLM)** (p3-755): dropped on 'A high-clearance, two-wheel-drive vehicle is suitable for this road' (Kofa precedent). Reversible.
- **11417 Oak Flat** (p3-755): kept, but switched federal -> private (Resolution Copper owns it since the 2026-03-16 land exchange; free, contractor-run). Say if you'd rather drop it given the mine.
- **11437 Peppersauce** (p3-755): kept with the same 22-ft caveat as Arcadia/Cunningham.
- **Swift Trail (Mount Graham)** (p3-756): dropped 11424 Soldier Creek AND re-dropped 11438 Cunningham (which p3-753 had kept) on the FS guide's 'High-clearance recommended on dirt' past mile 22, matching Riggs Flat 11400. Arcadia 11428 (paved section) stays with the 22-ft caveat. One ruling restores all three dirt-road entries.
- **11423 Rustler Park (Chiricahuas)** (p3-756): dropped on 'suitable for two-wheel drive passenger vehicles, though high-clearance vehicles ... are recommended' - the softest form of the wording so far. Reversible.
- **11425 Stockton Pass** (p3-756): 'Trailers must be under 22 feet' - kept with the 22-ft caveat (strictly ≤21 ft).
- **11600 Wheatfields Lake (Navajo Nation)** (p3-756): kept, but no current official page names camping (Navajo Parks page gone since 2025). Drop under ruling 4 if you prefer.
- **14838 Sunsites Trailer Park** (p3-756): dropped as a mobile-home / long-stay park despite a posted $35 nightly rate. Reversible.
- **14840 Happy Trails (Meadview)** (u-13): kept; horses allowed as an $11/day add-on kept on the guest's own site (no separate horse area) - treated as amenity-level like Wildcat. Say if mixed horse/RV sites should drop.
- **AZ lead 1 arivaca-rv-retreat** (2026-12-01): SKIPPED. The name is dead; Google maps it to Mesquite Ranch Campground (Arivaca, 5.0/50 Google, Facebook-only, $50 on Harvest Hosts = at the gate, seasonal-heavy imagery, guest horse pens). Several borderlines together -> skip; the vetted add (pin, fees, hookups, evidence) is saved at audit/verify/kept_results/lead-arivaca-rv-retreat-add.json - say 'add Mesquite Ranch' to restore.
- **AZ lead 2 Wickenburg Community Center RV Parking** (2026-12-01): ADDED as 15817 - 30 asphalt spaces in the community-center lot (town lists it under Campgrounds; Hoisington/Pattee/Pratt parking-lot precedent); $45, W/E 20/30/50, reservations by phone; single campers get no restroom. Reversible.
- **AZ lead 4 West Sedona designated areas** (2026-12-01): ADDED 15819-15825 (Angel Valley, Nolan, Greasy Spoon, Javelina, Rockview, Surprise, Windmill) on Forest Order 03-04-06-26-04 (to 2028-08-31), which names them as the only places camping is allowed west of Sedona (11379 Cockscomb is the eighth). Reversible calls: Greasy Spoon ~0.9 km from both Nolan and Cockscomb (one FS page covers all eight); Angel Valley - camper reports of a high-clearance entrance and a 'no RV over 24'' sign, FS silent - kept with a call-the-district caveat; Rockview rough cattle-guard dip.
- **AZ lead 5 Tombstone RV Park & Campground** (2026-12-01): ADDED 15826 - $56 tax-included (~$49 pre-tax), Good Sam Park; rents horse pens ($15/day) in two corrals apart from the RV rows (Wildcat-style keep, sites 7-11/86-89 beside them). Rate page undated - call caveat. Reversible.
- **AZ lead 7 Meadow View RV Park, Alpine** (2026-12-01): ADDED 15827 as a borderline keep - 12 FHU spaces, $40+tax (sheet dated 2023-01-01, still live), overnighters welcome; imagery ~3-4 mobile homes/park models among ~9-10 RVs, weekly/monthly/yearly rates posted; nightly share unmeasured (Alpine Village part-long-stay precedent). Phones conflict (operator 928-856-1508 written; Google 339-1841, RV Life 339-1850). A call would settle it; reversible.
- **AZ lead 9 Craggy Wash Dispersed Camping Area** (2026-12-01): ADDED 15829 - BLM LHFO visitor map names the camping area; 2009 Federal Register rules set 14 days, no camping within 1 mile of Lake Havasu City. Pinned ~290 m east of the aggregator point (which is likely inside the no-camping mile). Road: BLM silent; campers report washboard/soft sand (one 'high clearance helps' for the far sites) - kept with a caveat. OHV and target shooting share the area.
- **AZ lead 10 Katherine Landing RV Park** (2026-12-01): ADDED 15830 as federal (NPS concession inside Lake Mead NRA, per the AZ kit; $55 nightly on Cloudbeds, so it would fail the price gate if read as private). Pads sit inside the long-term trailer village (NPS 2016 ROD plans to phase it out) - note says most neighbours are long-term. Waterfront `lakeview` on the operator's own photo from the pads (lake ~450-550 m, ~27 m below); 11356 next door is `not waterfront` - reversible.
- **p3-757 NM (2026-12-01):** dropped 8144 Angel Peak RV Park (Farmington) - operator 'We cater to the long-term monthly RV owners and also welcome daily or weekly visitors as availability allows', $50 at the gate line, phone only; Google 4.6/54. Reviewer rule (nightly-discouraging wording) - reversible. Dropped 7975 Dog Canyon Dispersed (no agency names a camping area; pin may be on DOD land).
- **p3-758 NM (2026-12-01):** dropped 7981 El Aguaje (BLM Wild Rivers) on the field office's "Recreational vehicles and small RV's under 20ft can fit in driveways" - it reads as a cap, but it is phrased as what fits; reversible. Dropped 8142 Mountain Valley Lodge, Rodeo (Google 3.9/55, shared with the lodge rooms; RV Life 2.5; no restrooms/showers). Kept with caveats: 8143 La Loma RV Park, Santa Rosa (website gone; Google exactly 4.0/174; 2025 reviews 'nobody there', 'sketchy', many locals) and 8028 Jacks Creek (FS silent on length; every directory says 16 ft max; temporarily closed to 2027-06-16 for construction).
- **p3-759 NM (2026-12-01):** dropped 8153 Pinon Hills RV Park, Capitan (Google 'Permanently closed', RV Life closed, domain gone). Downgraded 8019 Rio de las Vacas creekside -> not waterfront (only RV site sits 6 m above the stream down a wooded bank) and 8027 Rio de los Pinos riverfront -> creekside (borderline; temporarily closed by a FR 284 washout). Kept with caveats: 8162 Recreation Village, Ruidoso Downs (mixed RV/mobile-home park) and 8137 Temperate Zone RV Park (very cheap weekly/monthly rates).
- **p3-760 NM (2026-12-01):** no drops. Waterfront ruling wanted: 8093 Bonito Hollow RV Park - the operator's camp map puts sites 14-17 on the Rio Bonito bank (canopy hides it on imagery); creekside naming 14-17, or leave not waterfront? Your look wanted: 8069 Boot Hill RV Park, Alamogordo ($55 base, passes as a Good Sam Park and the White Sands gateway; mostly long-stay by appearance; two recent 1-star Google reviews, overall 4.4/285). 15460 White Sands KOA Journey at $50.40 passes on the White Sands gateway.
- **p3-761 NM (2026-12-01):** dropped 8004 Cimarron Campground, Valle Vidal (eleven horse-corral sites mixed through both loops - your 2026-11-12 rule) and 8101 Caballo Lake RV Park (55+ with full-time residents; no operator site or booking page and the only rate is a 2022 camper report, so long-stay test 2 fails - the 55+ alone would only have been a note line). Downgraded 7931 Bottomless Lakes Lea Lake lakefront -> lakeview.
- **p3-762 NM (2026-12-01):** no drops. Waterfront rulings wanted at Elephant Butte (measured to full pool; the lake is 80 ft down): 7937 Lions Beach Loop B and 7953 South Monticello east end both look over open ground to the full-pool shore ~300-400 m off - lakeview, or leave not waterfront? Kept on exceptions: 8073 Elephant Butte Lake RV Resort ($51, passes as a Good Sam Park at $45.90) and 8007 Coal Mine (FS 'Trailers limited to less than 22 feet', but rec.gov fits a 23-ft rig at 7 of 15 sites - caveat names them).
- **p3-763 NM (2026-12-01):** no drops. Kept on exceptions/caveats: 8062 High Desert RV Park, Albuquerque ($54.99, passes as a Good Sam Park at $49.49); 15461 Grants KOA ($49.89 cheapest); 8056 Jal Lake Park (free city park, camper-reported hookups, recent reviews about noise and safety). Creekside leads left not waterfront under canopy: 8009 Fawn Lakes, 7973 Fenton Lake.
- **p3-764 NM (2026-12-01):** dropped 8111 Moonflower Meadow RV Resort, San Patricio (website 404, RoverPass gone, Google 'Temporarily closed' with no review in ~2 years, last rate 2024) - reversible if you know it is operating.
- **p3-765 NM (2026-12-01):** no drops. 7980 Pecos Canyon SP Mora Campground: temporarily closed for bridge/campground reconstruction to summer 2027 (kept); riverfront -> creekside (Rio Mora is 5-8 m). Kept at the gate: 8072 Rose Valley RV Ranch, Silver City ($53, passes on the posted Good Sam 10%) and 8068 Raton Pass Camp ($42-50, Google exactly 4.0).
- **p3-766 NM (2026-12-01):** no drops. The agent proposed dropping two adults-only parks, 8125 Scenic Canyon RV Park, Cloudcroft (30+; $50 at the gate) and 8092 Stagecoach RV Ranch, Deming (monthly rates posted, nightly by phone, books on Campspot) - kept, since your 2026-11-12 rule makes adults-only a note line; both notes say it. Borderline kept: 8105 Spring River RV Park, Roswell (no rate posted anywhere, 'a place you can call home'). Raised 8114 Sierra Hermosa RV Park, Questa to pond (sites 4-8); lowered 8006 San Antonio (Jemez) riverview -> not waterfront.
- **p3-767 NM (2026-12-01):** no drops. Kept 8135 Tulie Pines RV Park, Tularosa: Facebook-only (now 'Tiny Homes, Lots as well as daily & monthly RV stays'), listed for sale May 2025, $40 self-pay from 2025/2026 camper reports, Google 4.7/26 - read as a small transient park; drop it if you read it as long-stay (no posted nightly rate). Lowered 7954 Villanueva SP riverview -> not waterfront.
