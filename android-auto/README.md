# EKKO Stops: Android Auto companion

A sideloaded Android Auto app that also works on the phone alone. On the car screen (or the phone) it lists the next roadside stops, tonight's
planned campground and a couple of other campgrounds within about two hours. Tap one and the
car's navigation app (Google Maps or Waze, whichever is the default) takes you there.

## On the phone alone

In a car without Android Auto, open EKKO Stops on the phone (in a mount). It shows the same list,
picked the same way, in large type on a dark screen: up to five roadside stops, then tonight's
planned campground and a couple of others within about two hours. Tap a row to open it in the
navigation app (Google Maps or Waze, whichever answers a map link). **Reverse** and **Refresh**
sit above the list. **Navigate with** picks the app a tap opens: the phone's default map
app, a chooser every time, or Google Maps / Waze directly (those two start turn-by-turn
directions at once; if the chosen one isn't installed, the phone's default is used). The
setting is for the phone screen; on the Android Auto screen a tap goes to the car's navigation app. The screen stays on while the app is in front and the list updates every
~400 m; the app does nothing in the background, so keep it open.

## How "next" is decided

**Wrong side of the highway.** Interstate rest areas and welcome centers that serve one
direction carry that direction in the site's data; the app leaves out the one serving the
other carriageway (on a plan day by the route's heading at the stop, otherwise by the car's
heading, allowing for bends) and labels the rest "NB side", "EB side" and so on. Town parks and
anything else without a direction are offered either way. In "All directions" mode nothing is
hidden; the label tells you which side it's on.

1. **Plan day:** when the car is within 3 km of a plan day's road line, stops are taken from that
   day. Days dated up to two days either side of today count, so a trip running a day late or early
   still follows its route (the one nearest today's date wins; AWH 2026-12-12). On that line, stops are ordered by where they fall further along the line. Times are
   0.89 × OSRM's car times (EKKO's measured pace at the wheel, no stops); a stop off the route adds
   its detour at about 30 mph. The day's own planned stops (a museum, a viewpoint, added on the plan
   page) lead the list as "Planned: …", up to two, with the time planned there. A day spent at a
   campground with an outing is followed the same way: the outing is a loop from the campground
   and back, and the car's heading decides which way along it you're going when it uses the same
   road out and back.
2. **Off the plan's line, still bound for the day's campground** (AWH 2026-12-12): after a detour,
   the app asks OSRM for the fastest road from where the car is to the day's destination (tonight's
   campground, an outing's campground, or the plan's end point) and ranks stops along it exactly as
   on a plan day; the header reads "New route to camp". It keeps that line while the car stays within
   3 km of it and is going its way, and asks again at most every two minutes. It asks only while the
   car is moving at road speed, only while the screen is up (nothing runs in the background), and
   never within 15 km of a plan's starting point near home or of a plan stop that isn't a campground.
   Without signal, or while heading away from the campground, it falls back to step 3.
3. **No plan, or off the plan's line with no new route:** the direction of the last ~1.5 km driven at road speed
   (over ~20 mph). It survives stops, so a gas station or parking lot doesn't scramble it, and
   expires after 20 minutes without road-speed driving. Stops within 50° of that direction count.
4. **No recent road-speed travel:** the nearest stops in every direction. The arrow leads the
   distance ("↙ 1.2 mi SW") and points from you to the stop; it says nothing about which side of
   the road the stop serves (that's the "NB side" label).

   In steps 3 and 4, a day with a plan still leads with that day's planned stops, up to two in the
   plan's order, each with its arrow and distance from the car, whatever the heading (AWH
   2026-12-13). The plan's line starts at its public start point, not at home, so in the driveway
   (or anywhere over 3 km from the line) step 1 can't show them. A stop you're at (within 300 m)
   is skipped, and so is one already done today: the car came within 300 m of it, or was on the
   plan's line past it going the plan's way. The phone remembers those for the rest of the day
   (a restart keeps them), so the drive home doesn't point back at the store.

**Home (AWH 2026-12-13).** The site never sends the home address, so the phone screen has **Set
home here** (saves where the phone is, once its fix is within 100 m) and **Forget home**. It stays on
the phone and is never sent anywhere. With it saved: a plan's first drive and its drive home are
joined to it by a straight segment drawn on the phone (no OSRM request), so near the house you're on
the plan's line; the list ends with a **Home** row (arrow, distance, tap to navigate) on a drive home
or day trip and whenever no plan is being followed; and no new route is asked for within 15 km of it.

**Reverse** on the car screen flips "ahead" (for when you've turned around). **Refresh** re-downloads.

The road line for a plan day is fetched from the public OSRM server using the plan's own points
(its public route anchor, via points and stops), never the phone's position. The one exception is
the new route after a detour (step 2): its start is the car's position rounded to about 1 km, sent
only under the conditions above, and never saved. A request OSRM doesn't answer (its public
server returns 502 now and then) is retried once after 2 s; a plan day still without a line is
tried again every two minutes while a screen is up (AWH 2026-12-13: before this, one failed
request left a day trip unrouted until the data changed or Refresh was tapped). Requests name the app
(`EKKOStops/1.0` User-Agent): the public server answers Android's default `Dalvik/...` one with
403, which until 2026-12-13 kept every plan line and detour from loading.

## Data

`GET /api/car/data` on the site, with a per-phone key (`Authorization: Bearer`). The app keeps the
last download for dead zones, shows it at once, and checks the site each time a screen comes to the
front and every 30 minutes while one stays up, never in the background (AWH 2026-12-12; a 304
costs almost nothing). The response never includes the home address or family
locations.

## Install

1. Download `ekko-stops-build-<N>.apk` from the repo's **car-app-latest** release on the phone and
   install it (allow installs from the browser when asked). `<N>` is the GitHub build number; the
   phone screen shows the installed one as "App build N" at the bottom.
2. Turn on Android Auto developer mode (Android Auto settings → tap *Version* ten times), then in
   its developer settings turn on **Unknown sources**.
3. On the site, Users → **Car App Keys** → Create Key, then **Copy Setup Link**. Open that link on
   the phone (text it to yourself); the app saves the site and key and downloads the data.
4. Allow location when asked.

## Build

GitHub Actions (`.github/workflows/android-auto.yml`) builds on every push that touches
`android-auto/`. There is no local build: the dev box has no Java or Android SDK.

**Signing (fixed key since 2026-12-07):** builds are signed with one release key kept in the repo
secrets `EKKO_KEYSTORE_B64` (base64 PKCS12, alias `ekko`), `EKKO_KEYSTORE_PASSWORD`,
`EKKO_KEY_ALIAS` and `EKKO_KEY_PASSWORD`, so each new build installs over the last. The first
build with it still needs one uninstall, because builds 1-3 were signed with throwaway debug keys.
The only other copy is on the dev box, outside the repo: `~/.config/ekko/ekko-stops-release.p12`
and its `.password` file. **Keep a backup of those two files** — if the key is lost, the next
build signs with a new one and every phone has to uninstall again. Never commit them. Without
the secrets, the workflow falls back to a debug key.