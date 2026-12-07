---
name: project-android-auto-app
description: Sideloaded Android Auto companion app (AWH 2026-12-07) - next roadside stops + campgrounds while driving, opens Maps/Waze; site side built (/api/car/data + per-phone keys), app next
metadata:
  type: project
---

AWH 2026-12-07 replaced "add roadside stops to the Florida plan" with a sideloaded Android Auto app: list the next few roadside stops plus tonight's planned campground and a couple of campgrounds ahead within ~2 h; pick one and the car's default navigation app (Google Maps or Waze) routes to it.

**Decisions (AWH):** data live from the site with an offline copy; "next" = the plan's route on plan days, else direction of travel; campgrounds = tonight's planned stop + nearby options. AWH flagged that heading is wrong in parking lots, so: plan route first, then the REMEMBERED direction of the last few miles at road speed (survives a stop, expires after ~15-20 min parked), then all directions with arrows, plus a one-tap Reverse.

**Build 2 published 2026-12-07 (phone screen, GitHub run #2 green); still untested on a real phone. Open offers AWH hasn't answered: a fixed signing key in GitHub secrets (so updates install without uninstalling), and a phone-only "Set home here" button (home kept on the phone, shown as the last row on the drive-home day).** **Phone-screen version added 2026-12-07 (AWH asked): MainActivity shows the same Ranker list on the phone (dark theme, large rows, screen kept on, 8 rows = 5 roadside + 3 camps, tap = geo: intent), for cars without Android Auto; foreground only.** **App BUILT 2026-12-07 (build 1, GitHub release `car-app-latest`, ekko-stops.apk); not yet tested on a phone.** Main risk to check on the phone: Android Auto counts a list whose row titles change as a new screen step (limit ~5); the app only redraws every ~400 m, but passing a stop changes titles. **Site side DONE 2026-12-07:** `/api/car/data` (per-phone bearer key, ETag, never home/family) and admin key management on the Users page (`ekkoauto://pair?...` setup link); see CLAUDE.md "Car app". **App:** Kotlin + Car App Library (POI category), in `android-auto/`, built by GitHub Actions (this box has no Java/Android SDK and 3 GB RAM). Ask before pushing - the build only runs on push. First real test is AWH's phone (Android Auto developer mode + Unknown sources).

**Why:** see [[project-trip-planner-feature]] for the plan data the app reads; [[project-app-is-private-family-only]] for why the key never carries home/family.
