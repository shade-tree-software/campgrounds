"""Trip plans: read-only loading and live checks (AWH 2026-11-30, step 1).

A plan is a JSON file in `trip_data/trip_plans/<slug>.json`, written by Claude
in conversation (the first one is the fall 2027 Grand Canyon loop). The app
only DISPLAYS a plan and checks it against the database as it stands today;
turning a plan into a trip and editing one in the browser come later.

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
    cons = plan.get("constraints") or {}
    max_mi = cons.get("max_miles_per_day")
    max_h = cons.get("max_drive_hours_per_day")
    stops_out = []
    prev_serviced = True        # leaving home with empty tanks and a full fresh tank
    counts = {"problem": 0, "warn": 0, "unknown": 0}
    for raw in plan.get("stops") or []:
        stop = dict(raw)
        findings = []
        arrive = _parse_date(stop.get("date"))
        try:
            nights = max(int(stop.get("nights") or 1), 1)
        except (TypeError, ValueError):
            nights = 1
        stop["nights"] = nights
        stop["via_points"] = _via_points(stop.get("via"))
        night_dates = [arrive + timedelta(days=i) for i in range(nights)] if arrive else []
        stop["night_dates"] = [d.isoformat() for d in night_dates]
        if night_dates:
            leave = night_dates[-1] + timedelta(days=1)
            stop["leave_date"] = leave.isoformat()
            stop["arrive_label"] = day_label(arrive)
            stop["leave_label"] = day_label(leave)

        # Driving limits (the plan's own figures for the leg INTO this stop).
        for key, cap, unit in (("miles", max_mi, "mi"), ("drive_hours", max_h, "h")):
            val = stop.get(key)
            if isinstance(val, (int, float)) and isinstance(cap, (int, float)):
                if val > cap:
                    findings.append({"level": "warn",
                                     "text": f"Over the {cap:g} {unit} daily limit ({val:g} {unit})"})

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
            if booking.get("reservable") is False:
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
        for f in findings:
            counts[f["level"]] += 1
        stops_out.append(stop)

    end = plan.get("end") or {}
    end_findings = []
    for key, cap, unit in (("miles", max_mi, "mi"), ("drive_hours", max_h, "h")):
        val = end.get(key)
        if isinstance(val, (int, float)) and isinstance(cap, (int, float)) and val > cap:
            end_findings.append({"level": "warn",
                                 "text": f"Over the {cap:g} {unit} daily limit ({val:g} {unit})"})
    for f in end_findings:
        counts[f["level"]] += 1
    miles = sum(s.get("miles") or 0 for s in stops_out
                if isinstance(s.get("miles"), (int, float)))
    if isinstance(end.get("miles"), (int, float)):
        miles += end["miles"]
    end_date = _parse_date(end.get("date"))
    return {"stops": stops_out, "end_findings": end_findings,
            "end_via_points": _via_points(end.get("via")),
            "end_label": day_label(end_date) if end_date else None,
            "summary": {**counts, "nights": sum(s["nights"] for s in stops_out),
                        "miles": round(miles)}}
