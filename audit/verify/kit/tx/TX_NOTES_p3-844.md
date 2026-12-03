# p3-844 TX notes
## Google (gm.py 2026-12-03)
7832 Summit 4.5 (1,332) ph 830-964-2531 pin 29.83153,-98.16483 (Google; ~830 m W of stored)
7833 Sunrise "Sunrise RV Resort by coastal cowboy" 4.7 (65) 361-360-4822, 701 Myrtle St Fulton
7834 Sunset 4.0 (49) 409-283-2290
7835 Sunshine Oaks 4.8 (24) 903-315-9378 (stored 574-386-3345 wrong)
7836 Tacklebox 4.5 (116) 361-547-9853, 22309 St Park Rd 25, Lake City (list clicked)
7838 Terrell 4.0 (193) 469-836-8026
7840 Music Park 4.7 (28) 903-244-0744
7841 "Texarkana RV Park" 5000 US-59 - no rating/phone shown in panel
7848 Big Spring 4.3 (234) 432-220-2677 (stored 432-267-7900)
7845 Texas Rose 4.5 (195) 832-643-3030; website = FB page 159213224111253
7855 Gathering Place 4.6 (32) 806-418-6789
## gateways: none within 40 km for all; no family stays (campground_references [] all)
## 7832 Summit: 110 sites 30/50, Campspot book/summitresorttexas; min stay rules page; winter Texans wording; specials 50% off Dec/Jan weekends
## 7833 Sunrise: rates page Daily std back-in $50 ... premium XL $75, PT $60; weekly/monthly; >3 months rig <10 yr
## 7834 Sunset: new SPA site (GoDaddy Airo) no phone, no rate, email+FB only; old rv-sites.html 404; Wayback 429
## 7835 Sunshine Oaks: $40 PT daily, back-ins monthly only; map 25 PT + 33 back-in + 4 tent; GOODSAM 10% code, PA Tue-Thu, no other group discounts
## 7838 Terrell: no posted rate, phone reservations, monthly/weekly/nightly
## 7841 Texarkana RV Resort: Firefly TEXARKANARVRESORT; site 'Texarkana RV Park & Event Center', 5000 South Lake Dr
## 7848 Big Spring: $40 daily (4 people), monthly $575/600, covered $900; Firefly BigSpringRVPark; phone 432-220-2677
## 7855 Gathering: $50 overnight, $300 wk, $700+elec month; booking = contact page; 52 sites
## 7845 Texas Rose: Campendium $20 (Nov 2024) was a 50% military refund; $40 in Nov 2022
## browser (driver, desktop Chrome UA, under lock) 2026-12-03
7840: rvparktexarkana.com is now "Texarkana RV Park", 500 St Michael Dr, (903) 568-7077: 33 short-term + 55 long-term RV sites, $50/$290/$450 - DIFFERENT PARK (lead; not in DB). Music Park Google: 64 Sam Thomas Rd, (903) 244-0744, 4.7 (28), no website; reviews: 6 mo 'Very affordable ... no signage ... level grass', 1 yr '$25 Passport America rate'
7836 Google 'The Tacklebox' bait shop 4.5 (116), 1 mo review 'Wonderful RV park w/full hookups and good well water'
7838 Terrell reviews: 'mostly occupied by full timers' (a year ago), 'Overnight spots are long pull through sites' (7 mo)
7845 Texas Rose reviews 4.5 (195): veteran discount mentions; Campendium 2024 'other permanent residents'
7834 Sunset review 1 mo: 'About 70% of the campers here are ... permanent residents'; drugs/law enforcement
7848 Firefly BigSpringRVPark calendar: 7-10 standard RV sites free each Dec night; Dec 3 search covered pad 50/30 $50; Firefly text says call (432) 267-7900
7841 Firefly TEXARKANARVRESORT: $45 (2 adults) PULL THRU / BACK IN, 36 units free 2026-12-08 and 2027-06-12; calendar 10+ every Dec night; '>30 days call'; max search 12-02-2028
7833 Campspot sunriservresort: $53 avg = $50 site + $3 res fee (2 nights $51.50); 25 free of 25 Dec 8 (10/9/4/1/1); March totals 15/14/9/13/5=56; 65-day window
7832 Campspot summitresorttexas 2027-01-12: $36 site (+$6 booking, 4% processing; pet fee $20 because API default) ; RV types 1+20+26=47 free/47
7841 pond: z19 imagery: 4 rental cabins on S edge, no RV pad fronts the ~0.13 ha pond -> downgrade to not waterfront
7833 coastal: ~410 m of Fulton residential blocks between park and Aransas Bay shore; no view -> not waterfront stays
## DONE 2026-12-03: all 11 results written; apply.py dry run clean (no !!). Driver quit (pid stopped).
Drop candidates: 7834 Sunset (test 2 + mostly long-term/iffy), 7838 Terrell (test 2).
Waterfront downgrade: 7841 pond -> not waterfront (cabins line the pond).
Lead: Texarkana RV Park, 500 St Michael Dr (rvparktexarkana.com).
