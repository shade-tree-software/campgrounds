"""Trip plans: loading, live checks and small edits (AWH 2026-11-30 / 12-07).

A plan is a JSON file in `trip_data/trip_plans/<slug>.json`, written by Claude
in conversation (the first one is the fall 2027 Grand Canyon loop). The app
displays a plan and checks it against the database as it stands today. Since
2026-12-07 a contributor can also make two edits in the browser: swap a night's
campground for another (`replace_stop`), and set the waypoints and figures of
one driving leg (`set_leg`). The routing itself happens in the browser, as it
does for drawing; these functions only validate and store what it sends.
Turning a plan into a trip comes later.

`trip_data/` is gitignored, and that is load-bearing: a plan carries exact
future dates and starts from home, and this repo is public. A plan is copied
between machines like the rest of `trip_data/` (`sync-from-pa.sh` brings PA's
copy down; a plan written here reaches PA only by being uploaded).

The checks are pure functions of (plan, entries-by-id, policies), so the tests
can feed them hand-made rows. Absent is unknown here as everywhere (schema doc
§2.2): a campground with no recorded season is "season unknown", never "open",
and a stop whose dump field is null has NOT been confirmed to have one.
"""

import json
import os
import re
from datetime import date, timedelta

import campground_schema

SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,80}$")

# Days of a 365-day year; Feb 29 folds onto Feb 28, as on the campground map.
_MONTH_START = (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334)


def _doy(month, day):
    return _MONTH_START[month - 1] + min(day, 28 if month == 2 else 31) - 1


def _parse_mmdd(text):
    try:
        m, d = (int(x) for x in str(text).split("-"))
    except (TypeError, ValueError):
        return None
    if not (1 <= m <= 12 and 1 <= d <= 31):
        return None
    return _doy(m, d)


def _parse_date(text):
    try:
        return date.fromisoformat(str(text))
    except (TypeError, ValueError):
        return None


def _via_points(raw):
    """A stop's `via` list as [[lat, lng], ...] for the map's road line.

    `via` is optional: points the leg INTO the stop must pass, so the router
    draws the road the plan chose rather than its own fastest one (the plan
    skips Albuquerque; the fastest Socorro-Santa Rosa line runs through it).
    Each item is {"name", "location": "lat,lng"} or a bare "lat,lng"; one
    that doesn't parse is dropped rather than drawn somewhere wrong.
    """
    out = []
    for item in raw if isinstance(raw, list) else []:
        text = item.get("location") if isinstance(item, dict) else item
        try:
            lat, lng = (float(x) for x in str(text).split(","))
        except (TypeError, ValueError):
            continue
        if -90 <= lat <= 90 and -180 <= lng <= 180:
            out.append([lat, lng])
    return out


def day_label(d):
    """'Tue Oct 6' (no zero padding, portable: %-d is glibc-only)."""
    return f"{d:%a %b} {d.day}"


def list_plans(plans_dir):
    """[(slug, plan)] for every readable plan, newest departure first."""
    out = []
    try:
        names = os.listdir(plans_dir)
    except OSError:
        return []
    for name in names:
        slug, ext = os.path.splitext(name)
        if ext != ".json" or not SLUG_RE.match(slug):
            continue
        plan = load_plan(plans_dir, slug)
        if plan is not None:
            out.append((slug, plan))
    out.sort(key=lambda sp: str(sp[1].get("depart") or ""), reverse=True)
    return out


def load_plan(plans_dir, slug):
    """One plan, or None when the slug is malformed, missing or unreadable."""
    if not SLUG_RE.match(slug or ""):
        return None
    try:
        with open(os.path.join(plans_dir, slug + ".json"), encoding="utf-8") as f:
            plan = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(plan, dict) or not isinstance(plan.get("stops"), list):
        return None
    return plan


def _season_check(values, nights):
    """(level, text) for the nights against a resolved season, or None if fine."""
    if not values:
        return ("unknown", "Season not recorded")
    if values.get("year_round"):
        return None
    o, c = _parse_mmdd(values.get("opens")), _parse_mmdd(values.get("closes"))
    if o is None or c is None:
        return ("unknown", "Season dates not recorded")
    shut = []
    for n in nights:
        d = _doy(n.month, n.day)
        # The closing date counts as an open night, as on the map's filter.
        inside = o <= d <= c if o <= c else (d >= o or d <= c)
        if not inside:
            shut.append(n)
    if not shut:
        return None
    span = f"{values.get('opens')} to {values.get('closes')}"
    if len(shut) == len(nights):
        return ("problem", f"Closed on these dates (season {span})")
    return ("problem", f"Closed on {len(shut)} of {len(nights)} nights (season {span})")


# Default driving limits (AWH 2026-12-07): 7.6 h a day (no mileage cap), with
# a long day of up to 8.8 h allowed once in any 5 driving days when it is
# needed to reach an acceptable campground, never on the first day out of home,
# the last day back, or a day that starts or ends at a family location. A
# plan's own `constraints` override any of these.
# The daily limit is DOOR TO DOOR (AWH 2026-12-08: "8.5 and 10, and see how it
# works"), stops included, since that is the day you live. A plan's legs carry
# OSRM's car-profile `drive_hours`; `door_to_door_hours` turns them into the
# day's expected length with a rule measured from EKKO's own GPS tracks
# (201 travel days, 2022-2026): EKKO drives at ~0.89 of OSRM's time but stops
# for more than that saves, and the stops grow with the day. Typical miss is
# about 40 minutes either way. The old drive-hour keys still work when a plan
# sets them (`max_drive_hours_per_day`, `long_day.max_drive_hours`).
DOOR_TO_DOOR = {"base_h": 0.17, "per_osrm_h": 1.14}
# Time actually at the wheel, from the same measurement: EKKO covers a route in
# 0.89 of OSRM's car time (steady across years and road types). The plan files
# keep OSRM's own hours (`drive_hours`); this is only how they are shown and
# what a plan's `max_drive_hours_per_day` is checked against (AWH 2026-12-08).
WHEEL_PER_OSRM_H = 0.89
DEFAULT_LIMITS = {"max_total_hours_per_day": 8.5,
                  "long_day": {"max_total_hours": 10, "one_in_days": 5}}


def wheel_hours(drive_hours):
    """EKKO's expected time at the wheel, from OSRM's car drive hours."""
    if not isinstance(drive_hours, (int, float)) or drive_hours <= 0:
        return None
    return round(WHEEL_PER_OSRM_H * drive_hours, 1)


def door_to_door_hours(drive_hours, stop_minutes=0):
    """A day's expected length from OSRM's car drive hours.

    The measured rule already holds the usual breaks (stretch, bathroom, lunch,
    fuel); `stop_minutes` is the time planned at the day's own stops (a museum,
    a viewpoint), which it doesn't, so that is added on top (AWH 2026-12-08).
    """
    if not isinstance(drive_hours, (int, float)) or drive_hours <= 0:
        return None
    return round(DOOR_TO_DOOR["base_h"] + DOOR_TO_DOOR["per_osrm_h"] * drive_hours
                 + (stop_minutes or 0) / 60, 1)


# ── Planned stops and outings (AWH 2026-12-08) ───────────────────────────────
#
# A museum or a viewpoint on the way is a waypoint you get out at: an item of
# the leg's `via` carrying `"stop": true` and, optionally, `minutes` (time
# planned there), `note` and `url`. Being a waypoint, the day's route, miles
# and hours already run through it; its minutes count toward the day's door to
# door figure. A day spent at a campground (a stop's second night onward) may
# hold `outings`: [{"date", "places": [stop items], "miles", "drive_hours",
# "route"}], routed as a loop from the campground and back. None of this is in
# the campground database: it belongs to the one plan.

MAX_STOP_MINUTES = 24 * 60
MAX_OUTING_PLACES = 10


def _stop_extras(item):
    """The planned-stop fields of a via/outing item, cleaned; {} for a bare waypoint."""
    out = {}
    try:
        m = int(round(float(item.get("minutes"))))
    except (TypeError, ValueError):
        m = None
    if m is not None and 0 < m <= MAX_STOP_MINUTES:
        out["minutes"] = m
    note = str(item.get("note") or "").replace("\r\n", "\n").strip()[:500]
    if note:
        out["note"] = note
    url = str(item.get("url") or "").strip()[:500]
    if url.startswith(("https://", "http://")):
        out["url"] = url
    return out


def planned_stops(raw):
    """The stop items of a `via` or outing list, each with its point as `pt`."""
    out = []
    for item in raw if isinstance(raw, list) else []:
        if not (isinstance(item, dict) and item.get("stop")):
            continue
        pt = _via_points([item])
        if pt:
            out.append({"name": item.get("name") or "Stop", "location": item.get("location"),
                        "pt": pt[0], **_stop_extras(item)})
    return out


def stop_minutes(stops):
    return sum(s.get("minutes") or 0 for s in stops)


def _hm(minutes):
    """90 -> '1 h 30 min', 45 -> '45 min', 120 -> '2 h'."""
    h, m = divmod(int(minutes), 60)
    return " ".join(x for x in (f"{h} h" if h else "", f"{m} min" if m else "") if x) or "0 min"


def _limits(plan):
    cons = dict(DEFAULT_LIMITS)
    cons.update({k: v for k, v in (plan.get("constraints") or {}).items() if v is not None})
    return cons


def _leg_findings(legs, cons, family_legs=()):
    """{leg index: [findings]} for the driving days in order.

    legs: [(miles, hours, stop minutes)] for every drive, first day out to the
    drive home, hours being OSRM's car hours and the minutes the time planned at
    the day's own stops (counted door to door, AWH 2026-12-08). A day is judged by EKKO's time at the wheel
    (`wheel_hours`) against the `*_drive_hours` limits and door to door
    (`door_to_door_hours`) against the `*_total_hours` ones.
    A day over the normal limit is a LONG day, allowed when it is within the
    long-day limit, not the first or last drive, and no other long day falls
    within `one_in_days` driving days of it, and it neither starts nor ends at a
    family location (`family_legs`). Every finding here is "info": the page
    reports the limits, it doesn't enforce them (AWH 2026-12-08).
    """
    long = cons.get("long_day") or {}
    every = long.get("one_in_days") or 5
    out, last_long = {}, None
    num = lambda v: isinstance(v, (int, float))
    for k, (mi, osrm_h, stop_min) in enumerate(legs):
        h, t = wheel_hours(osrm_h), door_to_door_hours(osrm_h, stop_min)
        # (value, daily cap, long-day cap, unit) for each way a day is measured.
        measures = ((mi, cons.get("max_miles_per_day"), long.get("max_miles"), "mi"),
                    (h, cons.get("max_drive_hours_per_day"), long.get("max_drive_hours"), "h driving"),
                    (t, cons.get("max_total_hours_per_day"), long.get("max_total_hours"), "h door to door"))
        over = [(v, cap, u) for v, cap, _, u in measures if num(v) and num(cap) and v > cap]
        if not over:
            continue
        fig = " / ".join(f"{v:g} {u}" for v, u in ((mi, "mi"), (h, "h driving"), (t, "h door to door"))
                         if num(v))
        if stop_min:
            fig += f", {_hm(stop_min)} of it at planned stops"
        # Informational on the page (AWH 2026-12-08): a day past the limits is
        # a choice the family may make once the plan is theirs, so it is noted,
        # never counted as something to fix. When Claude DRAFTS a plan the same
        # limits are strict (docs/pages.md, "Trip plans").
        if not long:
            out[k] = [{"level": "info", "text": f"Longer than the usual {cap:g} {u} a day ({v:g} {u})"}
                      for v, cap, u in over]
            continue
        too_long = [(v, cap, u) for v, _, cap, u in measures if num(v) and num(cap) and v > cap]
        if too_long:
            text = "Longer than even a long day (" + ", ".join(
                f"{cap:g} {u}" for _, cap, u in too_long) + f"): {fig}"
        elif k == 0:
            text = f"A long day ({fig}) on the first day out, which plans usually avoid"
        elif k == len(legs) - 1:
            text = f"A long day ({fig}) on the drive home, which plans usually avoid"
        elif k in family_legs:
            text = f"A long day ({fig}) to or from a family visit, which plans usually avoid"
        elif last_long is not None and k - last_long < every:
            text = f"A second long day ({fig}) within {every} driving days"
        else:
            text = f"A long day ({fig}), the one allowed in {every} driving days"
        f = {"level": "info", "text": text}
        last_long = k
        out[k] = [f]
    return out


def _outing_days(stop, night_dates):
    """(one record per day spent at this stop, outings whose date isn't one).

    The days are the stop's nights after the first (arrive, then stay put),
    each with its outing places, loop figures and the day's estimates; a day
    with no outing is listed too, so the page can offer one.
    """
    stored = {}
    stray = []
    days = [d.isoformat() for d in night_dates[1:]]
    for o in stop.get("outings") or []:
        if isinstance(o, dict) and o.get("date") in days:
            stored[o["date"]] = o
        elif isinstance(o, dict):
            stray.append(o)
    out = []
    for iso in days:
        o = stored.get(iso) or {}
        places = planned_stops(o.get("places"))
        mins = stop_minutes(places)
        out.append({"date": iso, "label": day_label(date.fromisoformat(iso)), "places": places,
                    "stop_minutes": mins, "miles": o.get("miles"), "route": o.get("route"),
                    "needs_route": bool(o.get("needs_route")),
                    "wheel_hours": wheel_hours(o.get("drive_hours")),
                    "door_hours": door_to_door_hours(o.get("drive_hours"), mins)})
    return out, stray


def check_plan(plan, entries_by_id, policies=None, today=None):
    """The plan's stops with live findings attached.

    Returns {"stops": [...], "summary": {...}}. Each stop is a shallow copy of
    the plan's own stop plus `night_dates`, `entry` (a small projection of the
    database row, or None) and `findings`: a list of {level, text}, where level
    is "problem" (the plan can't work as written), "warn" (at a limit, or
    something to act on) or "unknown" (the database can't answer).
    """
    policies = policies or {}
    today = today or date.today()
    cons = _limits(plan)
    raw_stops = plan.get("stops") or []
    end = plan.get("end") or {}
    family = {k for k, s in enumerate(raw_stops)
              if (entries_by_id.get(s.get("campground_id")) or {}).get("kind") == "family"}
    family_legs = family | {k + 1 for k in family}     # the drive in and the drive out
    leg_stops = [planned_stops(s.get("via")) for s in raw_stops]
    end_stops = planned_stops(end.get("via")) if end else []
    leg_f = _leg_findings([(s.get("miles"), s.get("drive_hours"), stop_minutes(ps))
                           for s, ps in zip(raw_stops, leg_stops)]
                          + ([(end.get("miles"), end.get("drive_hours"), stop_minutes(end_stops))]
                             if end else []),
                          cons, family_legs)
    stops_out = []
    prev_serviced = True        # leaving home with empty tanks and a full fresh tank
    counts = {"problem": 0, "warn": 0, "unknown": 0}
    for si, raw in enumerate(raw_stops):
        stop = dict(raw)
        findings = []
        arrive = _parse_date(stop.get("date"))
        try:
            nights = max(int(stop.get("nights") or 1), 1)
        except (TypeError, ValueError):
            nights = 1
        stop["nights"] = nights
        stop["via_points"] = _via_points(stop.get("via"))
        stop["planned"] = leg_stops[si]
        stop["stop_minutes"] = stop_minutes(leg_stops[si])
        stop["wheel_hours"] = wheel_hours(stop.get("drive_hours"))
        stop["door_hours"] = door_to_door_hours(stop.get("drive_hours"), stop["stop_minutes"])
        night_dates = [arrive + timedelta(days=i) for i in range(nights)] if arrive else []
        stop["night_dates"] = [d.isoformat() for d in night_dates]
        if night_dates:
            leave = night_dates[-1] + timedelta(days=1)
            stop["leave_date"] = leave.isoformat()
            stop["arrive_label"] = day_label(arrive)
            stop["leave_label"] = day_label(leave)

        # Driving limits (the plan's own figures for the leg INTO this stop).
        findings.extend(leg_f.get(si, []))

        if stop.get("needs_route"):
            findings.append({"level": "unknown",
                             "text": "Drive into this stop not recalculated yet"})

        # Days spent here (every night after the first): their outings, if any.
        stop["outing_days"], stray = _outing_days(stop, night_dates)
        for o in stray:
            findings.append({"level": "unknown",
                             "text": f"An outing dated {o.get('date')} isn't a day spent here"})
        for o in stop["outing_days"]:
            if o["places"] and o.get("needs_route"):
                findings.append({"level": "unknown",
                                 "text": f"Outing on {o['label']} not routed yet"})

        # Dump + potable water at least every other night.
        serviced = stop.get("dump") is True and stop.get("potable_water") is True
        if not serviced and not prev_serviced:
            findings.append({"level": "warn",
                             "text": "Second night in a row without confirmed dump + water"})
        prev_serviced = serviced

        cg_id = stop.get("campground_id")
        entry = entries_by_id.get(cg_id) if cg_id is not None else None
        stop["entry"] = None
        if cg_id is not None and entry is None:
            findings.append({"level": "problem",
                             "text": "No longer in the campground database (dropped?)"})
        elif entry is not None and entry.get("kind") == "family":
            # A relative's house: only its coordinates go onward (the pages route
            # to the driveway through the public router: AWH 2026-12-07, coords
            # without names are fine). Nothing else of the entry is passed, and the
            # car app uses the plan's own public `location` instead (_car_plans).
            loc = entry.get("driveway_location") or entry.get("location")
            stop["entry"] = {"id": entry.get("id"), "name": entry.get("name"), "kind": "family",
                             "location": loc}
        elif entry is not None:
            resolved = campground_schema.resolve(entry, policies)
            val = lambda g: (resolved.get(g) or {}).get("values") or {}
            status = val("status")
            if status.get("operating") == "temporarily_closed":
                reopens = status.get("reopens")
                findings.append({"level": "problem",
                                 "text": "Temporarily closed" + (f" (reopens {reopens})" if reopens else "")})
            if night_dates:
                s = _season_check(val("season"), night_dates)
                if s:
                    findings.append({"level": s[0], "text": s[1]})
            fac = val("facilities")
            if stop.get("dump") is True and fac.get("dump") is False:
                findings.append({"level": "unknown",
                                 "text": "Database lists no on-site dump (check the plan's note)"})
            if stop.get("potable_water") is True and fac.get("potable_water") is False:
                findings.append({"level": "unknown",
                                 "text": "Database lists no potable water (check the plan's note)"})
            booking = val("booking")
            fees = val("fees")
            opens_days = booking.get("window_opens_days")
            book_opens = None
            if isinstance(opens_days, int) and arrive:
                book_opens = arrive - timedelta(days=opens_days)
            # fcfs "always" means walk-ups are taken ALONGSIDE reservations
            # (Pennsylvania's honour envelope), not instead of them; only an
            # entry that takes no reservations at all is first-come only.
            # A night already reserved (AWH 2026-12-07) has nothing left to book,
            # unless the plan's dates moved under the booking since.
            moved = stop.get("reserved_moved")
            if stop.get("reserved") and isinstance(moved, dict):
                was = moved.get("date")
                n_was = moved.get("nights")
                findings.append({"level": "warn",
                                 "text": f"Reserved for {n_was} night{'' if n_was == 1 else 's'} from {was}; "
                                         "the plan's dates have moved since: change the booking, "
                                         "then tick Reserved again"})
            elif stop.get("reserved"):
                pass
            elif booking.get("reservable") is False:
                findings.append({"level": "warn", "text": "First-come, first-served only"})
            elif book_opens and book_opens <= today:
                findings.append({"level": "warn",
                                 "text": f"Reservations open now (since {book_opens.isoformat()})"})
            stop["entry"] = {
                "id": entry.get("id"),
                "name": entry.get("name"),
                "state": entry.get("state"),
                "location": entry.get("location"),
                "ownership": entry.get("ownership"),
                "website": entry.get("website"),
                "phone": entry.get("phone"),
                "waterfront": entry.get("waterfront"),
                "nightly_low": fees.get("nightly_low"),
                "nightly_high": fees.get("nightly_high"),
                "currency": fees.get("currency"),
                "platform": booking.get("platform"),
                "booking_url": booking.get("url"),
                "book_opens": book_opens.isoformat() if book_opens else None,
                "electric": val("hookups").get("electric"),
            }
        stop["findings"] = findings
        # A relative's house is never booked; every other night may be.
        stop["bookable"] = not (stop["entry"] and stop["entry"].get("kind") == "family")
        for f in findings:
            if f["level"] in counts:
                counts[f["level"]] += 1
        stops_out.append(stop)

    end_findings = list(leg_f.get(len(raw_stops), [])) if end else []
    end_min = stop_minutes(end_stops)
    if end.get("needs_route"):
        end_findings.append({"level": "unknown", "text": "Drive home not recalculated yet"})
    for f in end_findings:
        if f["level"] in counts:
            counts[f["level"]] += 1
    miles = sum(s.get("miles") or 0 for s in stops_out
                if isinstance(s.get("miles"), (int, float)))
    if isinstance(end.get("miles"), (int, float)):
        miles += end["miles"]
    end_date = _parse_date(end.get("date"))
    return {"stops": stops_out, "end_findings": end_findings, "limits": cons,
            "end_via_points": _via_points(end.get("via")),
            "end_wheel_hours": wheel_hours(end.get("drive_hours")),
            "end_door_hours": door_to_door_hours(end.get("drive_hours"), end_min),
            "end_planned": end_stops, "end_stop_minutes": end_min,
            "end_label": day_label(end_date) if end_date else None,
            "summary": {**counts, "nights": sum(s["nights"] for s in stops_out),
                        "miles": round(miles),
                        "bookable": sum(1 for s in stops_out if s["bookable"]),
                        "reserved": sum(1 for s in stops_out if s["bookable"] and s.get("reserved"))}}


# ── Edits (AWH 2026-12-07) ───────────────────────────────────────────────────
#
# Leg numbering: leg i (0 <= i < len(stops)) is the drive INTO stops[i], so it
# lives on that stop (`via`, `miles`, `drive_hours`, `route`); leg len(stops) is
# the drive home, on `plan["end"]`. A leg whose figures no longer match its
# end points carries `needs_route: true` until the browser re-routes it.

MAX_VIAS = 40


class PlanEditError(ValueError):
    """A request the plan can't take; the message is shown to the user."""


def leg_record(plan, leg):
    """The dict holding one leg's via and figures, or None if there's no such leg."""
    stops = plan.get("stops") or []
    if isinstance(leg, int) and 0 <= leg < len(stops):
        return stops[leg]
    end = plan.get("end")
    if leg == len(stops) and isinstance(end, dict):
        return end
    return None


def entry_services(entry, policies=None):
    """(dump, potable_water) for a campground row: True, False or None (unknown).

    A sewer hookup is as good as a dump station, and a water hookup as good as
    a fill spigot. False only when the database says so outright; a group it
    doesn't record stays None (absent is unknown, schema doc §2.2).
    """
    resolved = campground_schema.resolve(entry, policies or {})
    fac = (resolved.get("facilities") or {}).get("values") or {}
    hk = (resolved.get("hookups") or {}).get("values") or {}
    dump = True if (fac.get("dump") is True or hk.get("sewer") is True) else (
        False if fac.get("dump") is False else None)
    water = True if (fac.get("potable_water") is True or hk.get("water") is True) else (
        False if fac.get("potable_water") is False else None)
    return dump, water


def _needs_route(rec):
    rec["needs_route"] = True
    for k in ("miles", "drive_hours", "route"):
        rec[k] = None


def _retotal(plan, today):
    plan["updated"] = today.isoformat()
    totals = plan.get("totals")
    if isinstance(totals, dict):
        legs = [leg_record(plan, i) for i in range(len(plan.get("stops") or []) + 1)]
        miles = [r.get("miles") for r in legs if r is not None]
        if miles and all(isinstance(m, (int, float)) for m in miles):
            totals["miles_approx"] = round(sum(miles))
        else:
            totals.pop("miles_approx", None)


def replace_stop(plan, idx, entry, policies=None, today=None):
    """Put campground `entry` in place of stops[idx], keeping its day, date and nights.

    The legs into and out of it lose their figures and are flagged for the
    browser to re-route; their waypoints stay, because they're the roads the
    plan chose (AWH's Statesboro detour, say), and the map lets them be moved
    or removed. The old stop's note described the old campground, so it goes.
    """
    today = today or date.today()
    stops = plan.get("stops") or []
    if not (isinstance(idx, int) and 0 <= idx < len(stops)):
        raise PlanEditError("No such night in this plan")
    if not entry or entry.get("kind", "campground") != "campground":
        raise PlanEditError("Not a campground")
    if not _via_points([entry.get("location")]):
        raise PlanEditError("That campground has no map location")
    stop = stops[idx]
    if stop.get("campground_id") == entry.get("id"):
        raise PlanEditError("That campground is already this night's stop")
    old = stop.get("name")
    stop["campground_id"] = entry.get("id")
    stop["name"] = entry.get("name")
    stop["state"] = entry.get("state")
    stop["location"] = entry.get("location")
    stop["dump"], stop["potable_water"] = entry_services(entry, policies)
    stop.pop("note", None)
    stop["replaced"] = {"name": old, "on": today.isoformat()}
    # The reservation and the user's own note were for the old campground: they
    # ride along on `replaced` so the page can say there's a booking to cancel
    # and the gate code isn't simply lost.
    if stop.pop("reserved", None):
        stop["replaced"]["reserved"] = True
    old_note = stop.pop("user_note", None)
    if old_note:
        stop["replaced"]["user_note"] = old_note
    for leg in (idx, idx + 1):
        rec = leg_record(plan, leg)
        if rec is not None:
            _needs_route(rec)
    # Outings loop from the campground, so theirs are re-routed from the new one.
    for o in stop.get("outings") or []:
        if isinstance(o, dict) and o.get("places"):
            _needs_route(o)
    _retotal(plan, today)
    return plan


MAX_USER_NOTE = 2000


def set_stop_booking(plan, idx, reserved=None, user_note=None):
    """A night's Reserved box and the user's own note (AWH 2026-12-07).

    The note is for what the trip needs on the day: gate codes, when the gate
    closes, the site number. It is the user's, unlike `note` (the planning note
    Claude wrote), and nothing rewrites it. Either argument left None is
    unchanged. Both are stored only when set: `reserved` only when true, the
    note only when non-blank.
    """
    stops = plan.get("stops") or []
    if not (isinstance(idx, int) and 0 <= idx < len(stops)):
        raise PlanEditError("No such night in this plan")
    stop = stops[idx]
    if reserved is not None:
        if not isinstance(reserved, bool):
            raise PlanEditError("reserved must be true or false")
        if reserved:
            stop["reserved"] = True
        else:
            stop.pop("reserved", None)
        stop.pop("reserved_moved", None)        # ticking (or unticking) answers the warning
    if user_note is not None:
        if not isinstance(user_note, str):
            raise PlanEditError("The note must be text")
        text = user_note.replace("\r\n", "\n").strip()
        if len(text) > MAX_USER_NOTE:
            raise PlanEditError(f"The note is over {MAX_USER_NOTE} characters")
        if text:
            stop["user_note"] = text
        else:
            stop.pop("user_note", None)
    return plan


def _clean_via(raw, all_stops=False, limit=MAX_VIAS, what="waypoints on one day"):
    """A leg's `via` (or an outing's places) as sent by the browser, cleaned.

    A planned stop keeps `stop: true` and its `minutes` / `note` / `url`; a bare
    waypoint is only a name and a point. `all_stops` makes every item a stop.
    """
    if not isinstance(raw, list):
        raise PlanEditError("Waypoints must be a list")
    if len(raw) > limit:
        raise PlanEditError(f"At most {limit} {what}")
    out = []
    for item in raw:
        name, extra, is_stop = "", {}, all_stops
        if isinstance(item, dict):
            name = str(item.get("name") or "").strip()[:80]
            is_stop = is_stop or bool(item.get("stop"))
            extra = _stop_extras(item) if is_stop else {}
            item = item.get("location")
        if isinstance(item, (list, tuple)) and len(item) == 2:
            item = f"{item[0]},{item[1]}"
        pt = _via_points([item])
        if not pt:
            raise PlanEditError("A stop has no valid location" if is_stop
                                else "A waypoint has no valid location")
        lat, lng = pt[0]
        rec = {"name": name or ("Stop" if is_stop else "Waypoint"), "location": f"{lat:.5f},{lng:.5f}"}
        if is_stop:
            rec["stop"] = True
            rec.update(extra)
        out.append(rec)
    return out


def set_leg(plan, leg, via, miles=None, drive_hours=None, route=None, today=None):
    """Store one leg's waypoints and, when the browser routed it, its figures.

    Figures sent together clear `needs_route`; a waypoint change sent without
    them (the router was unreachable) leaves the leg flagged for next time.
    """
    today = today or date.today()
    rec = leg_record(plan, leg)
    if rec is None:
        raise PlanEditError("No such leg in this plan")
    rec["via"] = _clean_via(via)
    routed = isinstance(miles, (int, float)) and isinstance(drive_hours, (int, float))
    if routed:
        if not (0 <= miles <= 3000 and 0 <= drive_hours <= 60):
            raise PlanEditError("Implausible distance or time")
        rec["miles"] = round(miles)
        rec["drive_hours"] = round(drive_hours, 2)
        rec["route"] = (str(route).strip()[:400] or None) if route else None
        rec.pop("needs_route", None)
    else:
        _needs_route(rec)
    _retotal(plan, today)
    return plan


def outing_record(plan, idx, day):
    """The stored outing for stops[idx] on `day` ("YYYY-MM-DD"), or None."""
    stops = plan.get("stops") or []
    if not (isinstance(idx, int) and 0 <= idx < len(stops)):
        return None
    for o in stops[idx].get("outings") or []:
        if isinstance(o, dict) and o.get("date") == day:
            return o
    return None


def set_outing(plan, idx, day, places, miles=None, drive_hours=None, route=None, today=None):
    """One day's outing from stops[idx]: its places, in loop order, and figures.

    `day` must be a day spent there (a night after the first). An empty list of
    places removes the outing. Figures sent with the places clear `needs_route`,
    as `set_leg` does; without them the outing waits for the browser to route it.
    """
    today = today or date.today()
    stops = plan.get("stops") or []
    if not (isinstance(idx, int) and 0 <= idx < len(stops)):
        raise PlanEditError("No such night in this plan")
    stop = stops[idx]
    arrive = _parse_date(stop.get("date"))
    try:
        nights = max(int(stop.get("nights") or 1), 1)
    except (TypeError, ValueError):
        nights = 1
    days = [(arrive + timedelta(days=i)).isoformat() for i in range(1, nights)] if arrive else []
    if day not in days:
        raise PlanEditError("That isn't a day spent at this campground")
    clean = _clean_via(places, all_stops=True, limit=MAX_OUTING_PLACES, what="places on one outing")
    outings = [o for o in stop.get("outings") or [] if not (isinstance(o, dict) and o.get("date") == day)]
    if clean:
        rec = {"date": day, "places": clean}
        routed = isinstance(miles, (int, float)) and isinstance(drive_hours, (int, float))
        if routed:
            if not (0 <= miles <= 3000 and 0 <= drive_hours <= 60):
                raise PlanEditError("Implausible distance or time")
            rec.update(miles=round(miles), drive_hours=round(drive_hours, 2),
                       route=(str(route).strip()[:400] or None) if route else None)
        else:
            _needs_route(rec)
        outings.append(rec)
    outings.sort(key=lambda o: str(o.get("date")))
    if outings:
        stop["outings"] = outings
    else:
        stop.pop("outings", None)
    plan["updated"] = today.isoformat()
    return plan


# ── Plans made on the page (AWH 2026-12-08) ──────────────────────────────────
#
# A contributor can start a plan from the plans list: a camping trip (nights at
# campgrounds, added one by one) or a day trip (no nights: the one drive leaves
# home and comes back, its places being planned stops on that drive). Dates
# follow from `depart` and the nights: each night starts the day the one
# before ends, and the drive home is the last night's checkout (as every
# drafted plan already is). Adding, removing or resizing a night re-dates
# everything after it.

MAX_NIGHTS = 30
MAX_TITLE = 120


def _slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return s[:60].strip("-") or "plan"


def new_slug(title, depart, taken):
    """'2027-moab-loop', made unique against `taken` with -2, -3 ..."""
    base = f"{str(depart)[:4]}-{_slugify(title)}"
    slug, k = base, 2
    while slug in taken:
        slug, k = f"{base}-{k}", k + 1
    return slug


def new_plan(title, depart, like=None, today=None):
    """A new, empty plan. `like` is an existing plan whose home details
    (`start`, `route_anchor`, `rig`) the new one shares: the route anchor is the
    public point the home legs are routed from, so without it they don't route."""
    today = today or date.today()
    title = str(title or "").strip()[:MAX_TITLE]
    if not title:
        raise PlanEditError("Give the plan a name")
    d0 = _parse_date(depart)
    if not d0:
        raise PlanEditError("Choose a start date")
    plan = {"title": title, "status": "draft", "created": today.isoformat(),
            "updated": today.isoformat(), "depart": d0.isoformat(), "return": d0.isoformat(),
            "start": {"from": "home"}, "constraints": {}, "stops": [],
            "end": {"day": 1, "date": d0.isoformat(), "to": "home"}}
    for k in ("start", "route_anchor", "rig"):
        if isinstance(like, dict) and like.get(k):
            plan[k] = like[k]
    return plan


# ── Variations ──────────────────────────────────────────────────────────────
#
# A trip may be planned more than one way (two routes out, a long and a short
# version). Each variation is a plan file of its own, so every edit, Undo,
# share link and plan-pa.sh transfer works on it unchanged; what ties them
# together is `trip`, a key shared by every variation of one trip. The first
# plan of a trip carries none: its key is its own slug, so plans written before
# variations existed need no rewrite. `variant` is the variation's short label.

MAX_VARIANT = 60


def trip_key(slug, plan):
    """The key shared by every variation of the trip `plan` belongs to."""
    key = plan.get("trip") if isinstance(plan, dict) else None
    return key if isinstance(key, str) and SLUG_RE.match(key) else slug


def variant_label(slug, plan):
    """The variation's label: its own, else 'Original' for the trip's first plan."""
    label = str(plan.get("variant") or "").strip()
    if label:
        return label
    return "Original" if trip_key(slug, plan) == slug else slug


def display_title(plan, slug=None):
    """The title as shown away from the plan page: 'Trip — Variation' for a labelled one."""
    title = plan.get("title") or slug or "Plan"
    label = str(plan.get("variant") or "").strip()
    return f"{title} — {label}" if label else title


def group_plans(plans):
    """[(trip key, [(slug, plan), ...]), ...] from list_plans' pairs.

    Within a trip the first plan (slug == key) leads and the rest follow in the
    order they were made; trips keep list_plans' order (newest departure first),
    placed by their earliest-listed member."""
    groups = {}
    for slug, plan in plans:
        groups.setdefault(trip_key(slug, plan), []).append((slug, plan))
    for key, members in groups.items():
        members.sort(key=lambda sp: (sp[0] != key, str(sp[1].get("created") or ""), sp[0]))
    return list(groups.items())


def car_choice(members):
    """The slug of the one variation the car app follows, from a trip's
    (slug, plan) pairs in group_plans order: the one marked `car: true`, else
    the trip's first plan. Variations of one trip share roads and dates, so the
    app given them all could name either one's campground tonight (AWH 2026-12-18)."""
    if not members:
        return None
    for slug, plan in members:
        if plan.get("car") is True:
            return slug
    return members[0][0]


def car_plans(plans):
    """list_plans' pairs cut to one variation per trip (car_choice), same order."""
    keep = {car_choice(members) for _, members in group_plans(plans)}
    return [(s, p) for s, p in plans if s in keep]


def new_variation(plan, slug, name, siblings=(), today=None):
    """A copy of `plan` (whose slug is `slug`) as a new variation of its trip.

    Everything is copied: nights, drives, outings, reserved marks and the user's
    own notes (a booked night is booked whichever way the trip goes). `siblings`
    are the trip's existing (slug, plan) pairs, so the label can't repeat one."""
    today = today or date.today()
    name = str(name or "").strip()[:MAX_VARIANT]
    if not name:
        raise PlanEditError("Give the variation a name")
    taken = {variant_label(s, p).casefold() for s, p in siblings}
    if name.casefold() in taken:
        raise PlanEditError(f"This trip already has a variation called {name!r}")
    copy = json.loads(json.dumps(plan))
    copy.pop("car", None)                 # the car keeps following the one it was
    copy["trip"] = trip_key(slug, plan)
    copy["variant"] = name
    copy["created"] = copy["updated"] = today.isoformat()
    return copy


def variation_slug(key, name, taken):
    """'<trip key>-<name>', made unique against `taken` with -2, -3 ..."""
    base = f"{key}-{_slugify(name)}"[:81].rstrip("-")
    slug, k = base, 2
    while slug in taken:
        slug, k = f"{base}-{k}", k + 1
    return slug


def _nights(stop):
    try:
        return max(int(stop.get("nights") or 1), 1)
    except (TypeError, ValueError):
        return 1


def _redate(plan):
    """Every stop's date and day, the drive home and `return`, from `depart`.

    A stop's outings move with it (same day of its stay). A reserved night whose
    arrival or length changes is marked `reserved_moved` with what was booked.
    """
    d0 = _parse_date(plan.get("depart"))
    if not d0:
        return
    run = d0
    for stop in plan.get("stops") or []:
        old = _parse_date(stop.get("date"))
        if old and old != run:
            delta = run - old
            for o in stop.get("outings") or []:
                od = _parse_date(o.get("date")) if isinstance(o, dict) else None
                if od:
                    o["date"] = (od + delta).isoformat()
        if stop.get("reserved") and old and old != run and "reserved_moved" not in stop:
            stop["reserved_moved"] = {"date": old.isoformat(), "nights": _nights(stop)}
        stop["date"] = run.isoformat()
        stop["day"] = (run - d0).days + 1
        run += timedelta(days=_nights(stop))
    end = plan.setdefault("end", {"to": "home"})
    end["date"] = run.isoformat()
    end["day"] = (run - d0).days + 1
    plan["return"] = run.isoformat()


def set_plan_meta(plan, title=None, depart=None, today=None, variant=None, sibling_labels=()):
    """Rename the plan, its variation label and/or move its start date
    (everything moves with it). `sibling_labels` are the other variations'
    labels, which the new one may not repeat."""
    today = today or date.today()
    if variant is not None:
        variant = str(variant).strip()[:MAX_VARIANT]
        if not variant:
            raise PlanEditError("Give the variation a name")
        if variant.casefold() in {str(x).casefold() for x in sibling_labels}:
            raise PlanEditError(f"This trip already has a variation called {variant!r}")
        plan["variant"] = variant
    if title is not None:
        title = str(title).strip()[:MAX_TITLE]
        if not title:
            raise PlanEditError("Give the plan a name")
        plan["title"] = title
    if depart is not None:
        d0 = _parse_date(depart)
        if not d0:
            raise PlanEditError("Not a date")
        plan["depart"] = d0.isoformat()
        _redate(plan)
    plan["updated"] = today.isoformat()
    return plan


def add_stop(plan, pos, entry, policies=None, today=None):
    """A new night at campground `entry`, inserted at `pos` (0 = first night,
    len(stops) = the last). One night to start; the drives in and out of it are
    flagged for the browser to route. The waypoints of the drive it splits stay
    on the drive out of it (for a night added at the end: the drive home)."""
    today = today or date.today()
    stops = plan.setdefault("stops", [])
    if pos is None:
        pos = len(stops)
    if not (isinstance(pos, int) and 0 <= pos <= len(stops)):
        raise PlanEditError("No such place in this plan")
    if not entry or entry.get("kind", "campground") != "campground":
        raise PlanEditError("Not a campground")
    if not _via_points([entry.get("location")]):
        raise PlanEditError("That campground has no map location")
    stop = {"day": None, "date": None, "campground_id": entry.get("id"), "name": entry.get("name"),
            "state": entry.get("state"), "location": entry.get("location"), "nights": 1}
    stop["dump"], stop["potable_water"] = entry_services(entry, policies)
    stops.insert(pos, stop)
    for leg in (pos, pos + 1):
        rec = leg_record(plan, leg)
        if rec is not None:
            _needs_route(rec)
    _redate(plan)
    _retotal(plan, today)
    return plan


def remove_stop(plan, idx, today=None):
    """Take night `idx` out. The drives in and out of it become one drive, which
    keeps both their waypoints (in order) and is flagged for routing. The
    night's outings go with it (Undo brings them back)."""
    today = today or date.today()
    stops = plan.get("stops") or []
    if not (isinstance(idx, int) and 0 <= idx < len(stops)):
        raise PlanEditError("No such night in this plan")
    into = stops[idx].get("via") or []
    out_rec = leg_record(plan, idx + 1)
    del stops[idx]
    if out_rec is not None:
        out_rec["via"] = list(into) + list(out_rec.get("via") or [])
        if not out_rec["via"]:
            out_rec.pop("via")
        _needs_route(out_rec)
    _redate(plan)
    _retotal(plan, today)
    return plan


def set_stop_nights(plan, idx, nights, today=None):
    """Change how many nights a stop lasts; everything after it moves."""
    today = today or date.today()
    stops = plan.get("stops") or []
    if not (isinstance(idx, int) and 0 <= idx < len(stops)):
        raise PlanEditError("No such night in this plan")
    if not (isinstance(nights, int) and not isinstance(nights, bool) and 1 <= nights <= MAX_NIGHTS):
        raise PlanEditError(f"Nights must be 1 to {MAX_NIGHTS}")
    stop = stops[idx]
    if stop.get("reserved") and nights != _nights(stop) and "reserved_moved" not in stop:
        stop["reserved_moved"] = {"date": stop.get("date"), "nights": _nights(stop)}
    stop["nights"] = nights
    _redate(plan)
    plan["updated"] = today.isoformat()
    return plan


def _place_body(item, force_stop=False):
    """A via/outing item as the browser sends it back (the plan page's placeBody):
    name, "lat,lng" to 5 places, and a planned stop's own fields."""
    pt = _via_points([item])
    if not pt:
        return None
    name = (item.get("name") if isinstance(item, dict) else None) or ("Stop" if force_stop else "Waypoint")
    out = {"name": name, "location": f"{pt[0][0]:.5f},{pt[0][1]:.5f}"}
    if force_stop or (isinstance(item, dict) and item.get("stop")):
        out.update({"stop": True, "minutes": item.get("minutes") or None,
                    "note": item.get("note") or "", "url": item.get("url") or ""})
    return out


def reroute_work(plan, checked, anchor):
    """The drives and outing loops a swap or new night left without figures
    (AWH 2026-12-13: the campground map finishes a "Put in plan" itself).

    {"legs": [{"leg", "points", "via"}], "outings": [{"stop", "date", "points",
    "places"}]}. `points` is what the router is asked (the leg's two ends with
    its waypoints between; an outing's loop from the campground and back), and
    `via` / `places` is the body to send back unchanged. Leg i is the drive
    INTO night i, leg len(stops) the drive home. A stop sits at its live entry's
    pin when the entry exists, else the plan's own copy, exactly as on the plan
    page; `anchor` stands in for home at both ends (None: home legs are skipped,
    and home itself never appears).
    """
    stops = checked["stops"]
    pts = []
    for s in stops:
        live = s.get("entry") or {}
        p = _via_points([live.get("location") or s.get("location")])
        pts.append(p[0] if p else None)
    n = len(stops)

    def ends(leg):
        a = anchor if leg == 0 else pts[leg - 1]
        b = anchor if leg == n else pts[leg]
        return (a, b) if a and b else None

    legs = []
    raw_end = plan.get("end") or {}
    flagged = [(i, s.get("via")) for i, s in enumerate(stops) if s.get("needs_route")]
    if raw_end.get("needs_route"):
        flagged.append((n, raw_end.get("via")))
    for leg, raw in flagged:
        e = ends(leg)
        if not e:
            continue
        via = [b for b in (_place_body(v) for v in (raw if isinstance(raw, list) else [])) if b]
        legs.append({"leg": leg, "via": via,
                     "points": [list(e[0])] + [list(_via_points([v])[0]) for v in via] + [list(e[1])]})
    outings = []
    for i, s in enumerate(stops):
        if not pts[i]:
            continue
        for o in s.get("outing_days") or []:
            if not (o["places"] and o.get("needs_route")):
                continue
            places = [b for b in (_place_body(p, force_stop=True) for p in o["places"]) if b]
            outings.append({"stop": i, "date": o["date"], "places": places,
                            "points": [list(pts[i])] + [list(_via_points([p])[0]) for p in places]
                                      + [list(pts[i])]})
    return {"legs": legs, "outings": outings}


def leg_summaries(plan, checked):
    """Each driving day's figures for the map's tooltips (AWH 2026-12-08):
    one per leg, the drive into each night then the drive home, from
    `check_plan`'s output. Hours are EKKO's (driving 0.89 x OSRM; door to door
    with the usual breaks and the time planned at the day's own stops)."""
    out, prev = [], "Home"
    for s in checked["stops"]:
        name = (s.get("entry") or {}).get("name") or s.get("name")
        head = f"Day {s['day']}" if s.get("day") else f"To {name}"
        out.append({"title": head + (f" · {s['arrive_label']}" if s.get("arrive_label") else ""),
                    "from": prev, "to": name, "miles": s.get("miles"), "wheel": s.get("wheel_hours"),
                    "door": s.get("door_hours"), "stopMin": s.get("stop_minutes"), "route": s.get("route")})
        prev = name
    end = plan.get("end") or {}
    if end:
        head = f"Day {end['day']}" if end.get("day") else "Drive home"
        out.append({"title": head + (f" · {checked['end_label']}" if checked.get("end_label") else ""),
                    "from": prev, "to": "Home", "miles": end.get("miles"), "wheel": checked.get("end_wheel_hours"),
                    "door": checked.get("end_door_hours"), "stopMin": checked.get("end_stop_minutes"),
                    "route": end.get("route")})
    return out


def outing_summary(day):
    """An outing day's figures, in `leg_summaries`' shape, for its loop's tooltip."""
    return {"title": f"Outing {day['label']}", "from": None, "to": None, "outing": True,
            "miles": day.get("miles"), "wheel": day.get("wheel_hours"), "door": day.get("door_hours"),
            "stopMin": day.get("stop_minutes"), "route": day.get("route")}
