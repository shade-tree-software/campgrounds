---
name: reference-google-review-counts
description: When headless Google Maps hides a park's review count, allcampsandparks.com states "N/5 rating based on M Google reviews" (plain curl) - used for the 25-review presence test
metadata:
  type: reference
---
The headless browser gets Google Maps' limited view, which shows a park's stars but hides the review count, so the private presence test (Google open + phone + 25+ reviews, [[feedback_require_live_web_presence]]) kept coming back "unconfirmed".

**allcampsandparks.com** ("Listings show contact details, amenities, photos and Google ratings") answers it with one plain curl of `https://www.allcampsandparks.com/park/<slug>-<city>-<st>`: its FAQ JSON says e.g. "Whistle Stop RV Park has a 5/5 rating based on 29 Google reviews", and the page carries the Google phone to match against ours. A web search for the park name usually surfaces the slug.

First used 2026-12-08 (phase 7 OR p3-924): restored 11180 Whistle Stop (dropped in p3-922 on an unreadable count; 29 reviews) and kept 11134 Cathi's Place (64). It is a copy, so it lags Google a little; match the phone before trusting it. Related: [[feedback_unread_retry_routes]], [[feedback-poor-google-reviews]].
