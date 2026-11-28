"""Forecast search over the campground database — the Weather Finder engine.

Replaces summer_finder.py, which asked Open-Meteo for one campground at a time.
That was fine when campgrounds.json held a few hundred entries; at ~12.9k (1,289
of them within 400 miles of home) a default search meant 1,289 sequential HTTP
calls — minutes of wall time and a near-certain rate limit. The forecast API
accepts comma-separated coordinate lists and returns one object per location, so
the same search is a handful of calls and a few seconds.

Deliberately stdlib-only (urllib, no `requests`/`geopy`): it's imported by both
the Flask app and the find_summer.py CLI, and dropping those left the repo with
no geopy dependency at all — the app already had its own haversine.

Three search modes, all against the same fetched forecast:
  range   — an absolute comfort band (the original "summer day" behaviour)
  cooler  — at least N °F cooler than home is that same day
  warmer  — at least N °F warmer than home is that same day
The relative modes need home's own forecast, which costs almost nothing: home is
prepended to the coordinate list and rides along in the first batch, and after
the first search of the hour it comes straight out of the cache below.
"""

import json
import logging
import math
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# Locations per request. 400 was measured working (URL ~7 KB, ~2 s); 200 keeps
# the URL near 3.5 KB, comfortably inside any proxy's request-line limit, and
# still turns a 1,289-campground search into 7 calls.
BATCH_SIZE = 200

# Open-Meteo's free forecast horizon.
FORECAST_DAYS = 16

# Cap on campgrounds returned. A 400-mile search can match well over a thousand
# campgrounds across 16 days; past a couple of hundred the list is unreadable
# and the JSON is megabytes. Callers get `truncated` so they can say so.
MAX_RESULTS = 200

# Coordinates are snapped to this grid before asking for a forecast, and every
# campground in a cell shares that cell's answer. 0.1° is ~11 km, which is the
# resolution of the models Open-Meteo blends — two campgrounds inside one cell
# are reading the same model grid point, so the second request would return a
# near-identical answer at full price. Worth ~1.2x on a 400-mile search.
GRID_DEG = 0.1

# Ceiling on forecast points per search. Open-Meteo's free tier bills per
# LOCATION, not per HTTP call, and allows 600 a minute — so an unbudgeted
# 400-mile search (1,289 campgrounds) doesn't half-work, it 429s outright.
# Searches under ~250 miles fit inside this and are unaffected; beyond that the
# budget picks which points to spend on (see _select_cells) and the caller is
# told the coverage rather than being quietly given a thinner answer.
FORECAST_BUDGET = 500

MODE_RANGE = "range"
MODE_COOLER = "cooler"
MODE_WARMER = "warmer"
MODES = (MODE_RANGE, MODE_COOLER, MODE_WARMER)

SORTS = ("distance", "temp", "rain", "waterfront")

# Ranking for the waterfront sort — best first. The tiers follow the curation
# vocabulary's own hierarchy rather than sorting the strings alphabetically,
# which would put "bayview" above "lakefront".
#
# `coastal shore` (in the dunes, or the ocean / Great Lake in sight, AWH
# 2026-11-28) ranks with the at-the-water types, as the campground map's "On the
# water" quick filter counts it. `coastal inland` (formerly `coastal walk`) sits
# between them and the view-only ones on purpose: an easy walk to an ocean or
# Great Lake shore but no sightline, which is why that filter excludes it.
# Ranking it above view-only reflects that access beats a view.
_WATERFRONT_RANKS = {
    "bayfront": 0, "lakefront": 0, "riverfront": 0,
    "creekside": 0, "pond": 0, "coastal shore": 0,
    "coastal inland": 1,
    "lakeview": 2, "riverview": 2, "bayview": 2,
    "not waterfront": 3,
}


def waterfront_rank(value):
    """Sort rank for a `waterfront` value; anything unrecognised sorts last."""
    return _WATERFRONT_RANKS.get((value or "not waterfront").strip().lower(), 3)


# Ownerships that are a government agency's campground. `provincial` is the
# Canadian twin of `state`, and `wma` is state-owned land (the map splits it out
# only so its informal camping can be hidden in one click). Listed rather than
# derived as "not private" so a new ownership value has to be classified here
# before it can count as public.
PUBLIC_OWNERSHIPS = frozenset({"federal", "state", "local", "provincial", "wma"})


def is_public(ownership):
    """True for a campground run by a federal, state/provincial or local agency."""
    return (ownership or "").strip().lower() in PUBLIC_OWNERSHIPS


def is_waterfront(value):
    """True for any water designation at all, view-only tiers included.

    Tested against "not waterfront" rather than against the rank table, so a
    designation added to the vocabulary later still counts as water here
    without having to be ranked first — the safe direction for a filter to
    fail, since the alternative is silently hiding campgrounds.
    """
    return (value or "not waterfront").strip().lower() != "not waterfront"


_DAILY_VARS = ("temperature_2m_max", "temperature_2m_min",
               "precipitation_sum", "precipitation_probability_max")


def haversine_miles(lat1, lng1, lat2, lng2):
    """Great-circle distance in statute miles."""
    r = 3958.7613
    p = math.pi / 180
    a = (math.sin((lat2 - lat1) * p / 2) ** 2
         + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lng2 - lng1) * p / 2) ** 2)
    return 2 * r * math.asin(math.sqrt(a))


# ── Forecast cache ─────────────────────────────────────────────────────────
# Keyed by grid cell, so it is shared across searches AND across users. This is
# what makes the feature usable at all: the provider allows 600 locations a
# minute (measured — 600 succeeds, 800 gives 429), and a single 400-mile search
# spends most of that. Without a cache, adjusting a threshold and searching
# again — the obvious way to use the page — would rate-limit almost every time.
# With it, only the first search of the hour costs anything; re-filtering is
# free and instant, because the filtering is all local anyway.
#
# An hour matches how often the upstream models actually refresh, so this
# doesn't serve anything staler than the API would.
#
# Two tiers. The in-process dict is the fast path; CACHE_PATH, when the caller
# sets it, is a SQLite file every PROCESS shares. The second tier is not
# optional on a multi-worker host (PythonAnywhere): with the dict alone, each
# web worker had its own cache, so a re-search that landed on a different
# worker re-fetched the very cells the first search had bought — "search again
# to widen it" did nothing on the second try and only worked on the third
# (AWH 2026-11-04), while spending a second full budget against the shared
# per-IP rate limit. The app points CACHE_PATH into trip_data/; the CLI leaves
# it None and runs in-process only. Any SQLite failure degrades to the dict
# rather than failing the search — a cache must never be why a search breaks.
FORECAST_TTL_S = 3600
CACHE_PATH = None
_forecast_cache = {}
_log = logging.getLogger(__name__)
_db_warned = False


def _db_key(key):
    (lat_idx, lng_idx), days = key
    return f"{lat_idx},{lng_idx},{days}"


def _db_connect():
    """A fresh connection per call: cheap, and sidesteps sqlite3's one-thread
    rule under a threaded server. The default rollback journal rather than WAL,
    because WAL needs shared memory that network filesystems (PA's) don't give."""
    con = sqlite3.connect(CACHE_PATH, timeout=10)
    con.execute("CREATE TABLE IF NOT EXISTS forecast ("
                "key TEXT PRIMARY KEY, fetched_at REAL NOT NULL, daily TEXT NOT NULL)")
    con.execute("CREATE INDEX IF NOT EXISTS forecast_fetched_at ON forecast (fetched_at)")
    return con


def _db_failed(e):
    global _db_warned
    if not _db_warned:
        _db_warned = True
        _log.warning("weather_finder: shared forecast cache at %s unavailable (%s); "
                     "using the in-process cache only", CACHE_PATH, e)


def _cache_get_many(keys, now):
    """{key: daily} for every key with a fresh cached forecast; misses are absent."""
    out, misses = {}, []
    for key in keys:
        hit = _forecast_cache.get(key)
        if hit is not None and now - hit[0] <= FORECAST_TTL_S:
            out[key] = hit[1]
        else:
            if hit is not None:
                _forecast_cache.pop(key, None)
            misses.append(key)
    if not misses or not CACHE_PATH:
        return out

    by_db = {_db_key(k): k for k in misses}
    db_keys = list(by_db)
    try:
        con = _db_connect()
        try:
            # Chunked under SQLite's bound-parameter limit (999 on old builds).
            for i in range(0, len(db_keys), 500):
                chunk = db_keys[i:i + 500]
                rows = con.execute(
                    "SELECT key, fetched_at, daily FROM forecast WHERE fetched_at >= ? "
                    f"AND key IN ({','.join('?' * len(chunk))})",
                    [now - FORECAST_TTL_S, *chunk]).fetchall()
                for db_key, fetched_at, daily_json in rows:
                    key = by_db[db_key]
                    daily = json.loads(daily_json)
                    # Keep the ORIGINAL fetch time, so the TTL measures the
                    # forecast's age, not how long this process has held it.
                    _forecast_cache[key] = (fetched_at, daily)
                    out[key] = daily
        finally:
            con.close()
    except (sqlite3.Error, OSError, ValueError) as e:
        _db_failed(e)
    return out


def _cache_put_many(items, now):
    """Store [(key, daily), ...] in both tiers."""
    if not items:
        return
    # Cheap bounded-growth guard: when the cache gets large, drop what's expired
    # before adding more. Entries are small (16 days × 5 arrays), so this only
    # needs to stop unbounded accumulation over a long uptime.
    if len(_forecast_cache) > 20000:
        for k, (t, _) in list(_forecast_cache.items()):
            if now - t > FORECAST_TTL_S:
                _forecast_cache.pop(k, None)
    for key, daily in items:
        _forecast_cache[key] = (now, daily)
    if not CACHE_PATH:
        return
    try:
        con = _db_connect()
        try:
            with con:
                con.executemany(
                    "INSERT OR REPLACE INTO forecast (key, fetched_at, daily) VALUES (?, ?, ?)",
                    [(_db_key(k), now, json.dumps(d, separators=(",", ":")))
                     for k, d in items])
                # The file's own growth guard: anything past its TTL is dead.
                con.execute("DELETE FROM forecast WHERE fetched_at < ?",
                            (now - FORECAST_TTL_S,))
        finally:
            con.close()
    except (sqlite3.Error, OSError) as e:
        _db_failed(e)


def _cache_get(key, now):
    return _cache_get_many([key], now).get(key)


def _cache_put(key, daily, now):
    _cache_put_many([(key, daily)], now)


class RateLimited(RuntimeError):
    """Open-Meteo refused the batch because the free tier's budget is spent.

    Raised rather than swallowed: a partly-fetched search returns fewer matches,
    which is indistinguishable to the reader from "there aren't any" — the one
    failure mode worth being loud about.
    """


def fetch_daily_forecasts(points, *, forecast_days=FORECAST_DAYS, batch_size=BATCH_SIZE,
                          timeout=30, user_agent=None, progress=None, on_batch=None):
    """Daily forecast for each (lat, lng) in `points`, in the same order.

    Returns a list the same length as `points`; an entry is None where the API
    gave us nothing usable for that location. An ordinary failed batch degrades
    to Nones for its members rather than sinking the whole search, but a 429 is
    raised — see RateLimited.

    `on_batch(offset, dailies)` is called as each batch lands, before the next
    is requested. Callers cache from it rather than from the return value, so a
    429 partway through keeps the batches that already succeeded — the provider
    billed them either way, and the retry then starts where this one stopped
    instead of re-buying them.
    """
    out = [None] * len(points)
    if not points:
        return out
    headers = {"User-Agent": user_agent} if user_agent else {}
    done = 0

    for offset in range(0, len(points), batch_size):
        batch = points[offset:offset + batch_size]
        query = urllib.parse.urlencode({
            "latitude": ",".join(f"{lat:.4f}" for lat, _ in batch),
            "longitude": ",".join(f"{lng:.4f}" for _, lng in batch),
            "daily": ",".join(_DAILY_VARS),
            "timezone": "auto",
            "forecast_days": forecast_days,
            "temperature_unit": "fahrenheit",
            "precipitation_unit": "inch",
        })
        try:
            req = urllib.request.Request(f"{FORECAST_URL}?{query}", headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = json.loads(resp.read())
        except urllib.error.HTTPError as e:
            if e.code == 429:
                raise RateLimited(
                    "The weather service is rate-limited right now — it allows "
                    "600 locations a minute and this search asked for a big "
                    "slice of that. Wait a minute and try again, or narrow the "
                    "distance.") from e
            data = []
        except Exception:
            data = []
        # A single-location request returns a bare object rather than a
        # one-element list — which the last batch hits whenever the point count
        # is one past a multiple of batch_size.
        if isinstance(data, dict):
            data = [data]
        for i, loc in enumerate(data[:len(batch)]):
            daily = (loc or {}).get("daily") or {}
            if daily.get("time"):
                out[offset + i] = daily
        if on_batch:
            on_batch(offset, out[offset:offset + len(batch)])
        done += len(batch)
        if progress:
            progress(done, len(points))
    return out


def _select_cells(cells, mode, budget):
    """Choose which of the not-yet-cached cells to spend the forecast budget on.

    Under budget, everything is fetched and this is a no-op — the usual case for
    searches inside ~250 miles. Over budget, the spend is split in half:

      • half on the NEAREST cells, because the user set a radius and silently
        ignoring the near half of it would be indefensible; and
      • half on the cells whose climate estimate points the way they asked
        (coolest first for `cooler`, warmest for `warmer`), because for those
        modes the answer usually lives at the far, high end — proximity-only
        selection would systematically discard exactly what was asked for.

    The climate half uses `delta_temp`, the app's per-campground estimate from
    latitude and elevation. It's only a prior, not the answer: the actual
    forecast still decides. Entries without it (the CLI reads campgrounds.json
    raw) fall back to distance, which just collapses this to nearest-first.
    """
    if len(cells) <= budget:
        return cells

    half = budget // 2
    by_distance = sorted(cells, key=lambda c: c["dist"])
    chosen = {id(c): c for c in by_distance[:half]}

    if mode in (MODE_COOLER, MODE_WARMER):
        sign = 1 if mode == MODE_COOLER else -1
        by_climate = sorted(cells, key=lambda c: sign * c["delta_temp"])
    else:
        by_climate = by_distance
    for cell in by_climate:
        if len(chosen) >= budget:
            break
        chosen.setdefault(id(cell), cell)
    return list(chosen.values())


def _day_rows(daily):
    """Flatten one location's parallel daily arrays into per-date dicts.

    One deliberate departure from the API's own alignment: `overnight_low` is
    the NEXT calendar day's `temperature_2m_min`, not this day's.

    Open-Meteo's daily values are a plain min/max over the local calendar day
    (00:00-23:00; `timezone=auto` is what makes that local rather than UTC).
    Temperature bottoms out around sunrise, so a date's own minimum is almost
    always its PRE-DAWN reading — the morning you woke up on that date, hours
    before the high it's printed next to. Pairing the two as-is answers a
    question nobody asks. What a camper wants from "Sat 78°/54°" is the night
    they will actually sleep through after that 78° day, which is Sunday's
    pre-dawn minimum. So each day borrows the following day's.

    This also matches how NWS and TV forecasts present a day ("Saturday" and
    "Saturday Night" as one outlook), so the page reads the way a camping
    forecast is expected to.
    """
    times = daily.get("time") or []
    highs = daily.get("temperature_2m_max") or []
    lows = daily.get("temperature_2m_min") or []
    precip = daily.get("precipitation_sum") or []
    chance = daily.get("precipitation_probability_max") or []

    def at(seq, i):
        return seq[i] if i < len(seq) else None

    rows = []
    for i, date in enumerate(times):
        rows.append({
            "date": date,
            "high": at(highs, i),
            # The NEXT day's minimum, deliberately — see the note above. The
            # last day of the window has no next day and so carries None, which
            # every consumer already renders as "no low" rather than a zero.
            "overnight_low": at(lows, i + 1),
            "precip": at(precip, i),
            "precip_chance": at(chance, i),
        })
    return rows


def _weekday(date_str):
    return datetime.strptime(date_str, "%Y-%m-%d").strftime("%A")


def find_matching_days(campgrounds, home, *, mode=MODE_RANGE,
                       min_high=70.0, max_high=88.0, delta_f=5.0,
                       max_miles=400.0, weekends_only=True,
                       start_date=None, end_date=None,
                       max_precip_in=None, max_precip_chance=None,
                       waterfront_only=False, public_only=False, all_days=False,
                       sort="distance",
                       max_results=MAX_RESULTS, forecast_budget=FORECAST_BUDGET,
                       forecast_days=FORECAST_DAYS, progress=None, **fetch_kw):
    """Find campgrounds whose forecast matches, grouped one entry per campground.

    `campgrounds` is any iterable of dicts carrying `name` and `location`
    ("lat,lng") — the rows from the app's _load_campgrounds() are exactly right
    and already exclude family-kind entries. `home` is (lat, lng).

    Results are grouped rather than flattened: a campground that matches on six
    days is one result with six days attached, not six results. Flat rows put
    the same campground on screen over and over and made the payload enormous.

    A result's `days` is the whole window asked about, each day flagged `match`
    — not just the days that passed. The criteria decide which campgrounds are
    listed; they don't decide what you may see about one that made the list.

    `start_date`/`end_date` are inclusive "YYYY-MM-DD" strings restricting which
    forecast days may match — the trip you're actually planning is usually a
    specific window, and without them a match three days from now reads the same
    as one two weeks out. They filter LOCALLY rather than shortening the fetch:
    the provider bills per location, not per day, so a narrower window buys
    nothing upstream, while varying `forecast_days` would key the cache
    differently per window and throw away the sharing the cache exists for.

    `all_days` lists a campground only when EVERY day in that window matches,
    rather than any one of them — "the whole weekend is good" instead of "some
    day is". A day the forecast has no answer for (no high, or no home high in
    a relative mode) was never in the window, so it doesn't count against it.
    """
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode!r}")
    if sort not in SORTS:
        raise ValueError(f"unknown sort {sort!r}")
    home_lat, home_lng = float(home[0]), float(home[1])
    needs_home = mode in (MODE_COOLER, MODE_WARMER)

    # ── Narrow by distance (and water) before asking about weather ──────────
    # The waterfront filter is applied HERE, not to the finished results, for
    # two reasons: the forecast budget then buys only cells that can actually
    # produce a hit (about 61% of the database is `not waterfront`, so a much
    # wider radius fits), and the MAX_RESULTS cap then yields 200 waterfront
    # campgrounds rather than the waterfront few out of the 200 nearest. The
    # public-only filter sits here for the same reasons.
    eligible = []
    for cg in campgrounds:
        loc = cg.get("location")
        if not loc:
            continue
        if waterfront_only and not is_waterfront(cg.get("waterfront")):
            continue
        if public_only and not is_public(cg.get("ownership")):
            continue
        try:
            lat, lng = (float(x) for x in loc.split(","))
        except (ValueError, AttributeError):
            continue
        dist = haversine_miles(home_lat, home_lng, lat, lng)
        if dist <= max_miles:
            eligible.append((cg, lat, lng, dist))

    # ── Collapse onto the forecast grid, then spend the budget ──────────────
    cells = {}
    for item in eligible:
        cg, lat, lng, dist = item
        key = (round(lat / GRID_DEG), round(lng / GRID_DEG))
        cell = cells.get(key)
        if cell is None:
            cell = cells[key] = {"key": key, "lat": lat, "lng": lng, "dist": dist,
                                 "delta_temp": cg.get("delta_temp") or 0.0,
                                 "members": []}
        elif dist < cell["dist"]:
            # Represent the cell by its nearest member, so the coordinate we
            # ask about is the one a reader is most likely to care about.
            cell.update(lat=lat, lng=lng, dist=dist)
        cell["delta_temp"] = min(cell["delta_temp"], cg.get("delta_temp") or 0.0) \
            if mode == MODE_COOLER else max(cell["delta_temp"], cg.get("delta_temp") or 0.0)
        cell["members"].append(item)

    # ── Take everything already cached; ration only the new fetches ─────────
    # Cached cells are free, so they never compete for the budget. That gives
    # the budget a useful property: a radius too big to cover in one search
    # fills in over the next couple of searches instead of being permanently
    # truncated to the same 500 points every time. That holds across web
    # workers only because the cache's SQLite tier is shared (see CACHE_PATH).
    now = time.time()
    ck = lambda key: (key, forecast_days)
    home_key = (round(home_lat / GRID_DEG), round(home_lng / GRID_DEG))
    hits = _cache_get_many([ck(c["key"]) for c in cells.values()]
                           + ([ck(home_key)] if needs_home else []), now)
    cached, uncached = [], []
    for cell in cells.values():
        cell["daily"] = hits.get(ck(cell["key"]))
        (cached if cell["daily"] is not None else uncached).append(cell)

    need = _select_cells(uncached, mode, forecast_budget)
    selected = cached + need
    covered = sum(len(c["members"]) for c in selected)

    home_daily = hits.get(ck(home_key)) if needs_home else None
    fetch_home = needs_home and home_daily is None

    point_keys = [ck(c["key"]) for c in need]
    points = [(c["lat"], c["lng"]) for c in need]
    if fetch_home:
        point_keys.insert(0, ck(home_key))
        points.insert(0, (home_lat, home_lng))

    def cache_batch(offset, dailies):
        _cache_put_many([(point_keys[offset + i], d)
                         for i, d in enumerate(dailies) if d is not None], time.time())

    fetched = fetch_daily_forecasts(points, forecast_days=forecast_days,
                                    progress=progress, on_batch=cache_batch, **fetch_kw)
    offset = 0
    if fetch_home:
        home_daily = fetched[0]
        offset = 1
    for cell, daily in zip(need, fetched[offset:]):
        cell["daily"] = daily

    home_by_date = {}
    if needs_home:
        if home_daily is None:
            # Every cooler/warmer comparison is against home, so without it
            # there is no honest answer — say so rather than silently returning
            # an empty list the caller would report as "no matches".
            raise RuntimeError("Could not fetch the forecast for home, so there's "
                               "nothing to compare against.")
        for row in _day_rows(home_daily):
            if row["high"] is not None:
                home_by_date[row["date"]] = row["high"]

    # ── Test each cell's days, then attach to its campgrounds ──────────────
    # Day matching is per CELL, not per campground: everything in a cell shares
    # one forecast, so testing it once and fanning the result out is both the
    # obvious reading and the cheap one.
    results = []
    map_cells = []
    for cell in selected:
        daily = cell["daily"]
        if daily is None:
            continue
        # A campground is listed for its matching days, but it carries EVERY day
        # in the window you asked about, each flagged `match`. A campground that
        # matches on Saturday alone used to show one chip, which answers "is
        # there a good day" but not the question you're actually asking — what
        # the weekend looks like. The criteria decide whether it's LISTED; they
        # no longer decide what you get to see about it.
        #
        # The window is the date range and the weekends tick: those select which
        # days are candidates at all, so a day outside them was never in
        # question. Temperature and rain are the test applied to what's left.
        days, matches = [], []
        for row in _day_rows(daily):
            high = row["high"]
            if high is None:
                continue
            if start_date and row["date"] < start_date:
                continue
            if end_date and row["date"] > end_date:
                continue
            if weekends_only and _weekday(row["date"]) not in ("Saturday", "Sunday"):
                continue

            home_high = home_by_date.get(row["date"])
            hit = True
            if mode == MODE_RANGE:
                hit = min_high <= high <= max_high
                delta = None if home_high is None else round(high - home_high, 1)
            else:
                if home_high is None:
                    # No home temperature to compare against, so this day has no
                    # answer either way — drop it rather than show a chip whose
                    # whole point (the difference) is blank.
                    continue
                delta = round(high - home_high, 1)
                if mode == MODE_COOLER and delta > -delta_f:
                    hit = False
                if mode == MODE_WARMER and delta < delta_f:
                    hit = False

            # Rain filters. A missing value is treated as "unknown, don't
            # exclude" — dropping a campground because the API omitted a number
            # would quietly shrink the results for a reason nobody could see.
            if max_precip_in is not None and (row["precip"] or 0) > max_precip_in:
                hit = False
            if (max_precip_chance is not None and row["precip_chance"] is not None
                    and row["precip_chance"] > max_precip_chance):
                hit = False

            entry = {
                "date": row["date"],
                "day": _weekday(row["date"])[:3],
                "high": round(high, 1),
                "overnight_low": (None if row["overnight_low"] is None
                                  else round(row["overnight_low"], 1)),
                "precip": row["precip"],
                "precip_chance": row["precip_chance"],
                "home_high": None if home_high is None else round(home_high, 1),
                "delta": delta,
                "match": hit,
            }
            days.append(entry)
            if hit:
                matches.append(entry)

        # The map shows every campground whose forecast was checked, not just
        # the listed ones — shading is only informative with the misses in it
        # ("it's cooler to the north-west" is a statement about the whole
        # region). Recorded per CELL, like the forecast, before the listing
        # test below drops the misses.
        listed = bool(matches) and not (all_days and len(matches) < len(days))
        if days:
            map_cells.append((cell, days, listed))

        if not listed:
            continue
        # Per-cell "best day" figures, which are what the sorts rank on. A
        # campground with six matching days is judged on its best one — sorting
        # a list of campgrounds by an average of days nobody asked about would
        # bury the standout weekend among the mediocre midweek ones. Computed
        # over `matches`, never over `days`: the non-matching days are shown for
        # context, and letting a rained-out Friday drag down the ranking of a
        # campground listed for its dry Saturday would rank on the opposite of
        # what was asked for.
        deltas = [m["delta"] for m in matches if m["delta"] is not None]
        best_delta = (min(deltas) if mode == MODE_COOLER else max(deltas)) if deltas else None
        highs = [m["high"] for m in matches if m["high"] is not None]
        best_high = (max(highs) if mode == MODE_WARMER else min(highs)) if highs else None
        rains = [m["precip"] for m in matches if m["precip"] is not None]
        min_precip = min(rains) if rains else None

        for cg, lat, lng, dist in cell["members"]:
            results.append({
                "id": cg.get("id"),
                "name": cg.get("name"),
                "state": cg.get("state"),
                "waterfront": cg.get("waterfront") or "not waterfront",
                "ownership": cg.get("ownership"),
                "elevation_feet": cg.get("elevation_feet"),
                "website": cg.get("website"),
                "note": cg.get("note"),
                "visit_count": cg.get("visit_count", 0),
                "lat": lat,
                "lng": lng,
                "dist": round(dist, 1),
                "days": days,
                "match_count": len(matches),
                "best_delta": best_delta,
                "best_high": best_high,
                "min_precip": min_precip,
                "waterfront_rank": waterfront_rank(cg.get("waterfront")),
            })

    # ── Order ───────────────────────────────────────────────────────────────
    # Distance is always the tiebreaker: whatever you sorted on, among equals
    # the nearer one is the better trip.
    def key(r):
        if sort == "temp":
            if mode == MODE_RANGE:
                # No home temperature to differ from, so rank the actual high:
                # coolest first, which is what "too hot" searching wants.
                primary = r["best_high"] if r["best_high"] is not None else 999
            else:
                # Cooler wants the most negative delta first, warmer the most
                # positive — negate the latter so both read as "best first".
                d = r["best_delta"]
                primary = (999 if d is None
                           else (d if mode == MODE_COOLER else -d))
        elif sort == "rain":
            # Driest first. Unknown sorts last rather than first — an absent
            # number is not evidence of a dry day.
            primary = r["min_precip"] if r["min_precip"] is not None else 999
        elif sort == "waterfront":
            primary = r["waterfront_rank"]
        else:
            primary = r["dist"]
        return (primary, r["dist"], r["name"] or "")

    results.sort(key=key)
    total = len(results)
    return {
        # Everything inside the radius...
        "eligible": len(eligible),
        # ...of which this many actually had their forecast fetched. Equal to
        # `eligible` unless the budget bit; the UI says so when they differ,
        # because "no matches" means something different when only part of the
        # radius was checked.
        "considered": covered,
        "cells": len(cells),
        "fetched": len(need) + (1 if fetch_home else 0),
        "from_cache": len(cached),
        "matched": total,
        # Echoed back so the page can say which window it actually searched
        # rather than trusting the form still holds what was submitted.
        "start_date": start_date,
        "end_date": end_date,
        "truncated": total > max_results,
        "results": results[:max_results],
        "map": _map_payload(map_cells),
    }


def _map_payload(map_cells):
    """Compact form of every checked cell, for the page's weather map.

    The listed results are capped at MAX_RESULTS and carry a dozen fields
    each; the map wants every checked campground (a 400-mile search is ~1,300)
    but only where it is and what the weather does there. So the weather rides
    once per CELL, as rows aligned to one shared `dates` list — [high,
    overnight_low, precip, delta, match] or null for a date the cell has no
    answer for — and each campground is a short row pointing at its cell:
    [cell_index, id, name, state, lat, lng, dist]. Keyed-by-date dicts per cell
    were ~4x the bytes for the same information.
    """
    dates = sorted({d["date"] for _, days, _ in map_cells for d in days})
    cells, points = [], []
    for ci, (cell, days, listed) in enumerate(map_cells):
        by_date = {d["date"]: d for d in days}
        cells.append({
            "listed": listed,
            "w": [None if dt not in by_date else
                  [by_date[dt]["high"], by_date[dt]["overnight_low"],
                   by_date[dt]["precip"], by_date[dt]["delta"],
                   1 if by_date[dt]["match"] else 0]
                  for dt in dates],
        })
        for cg, lat, lng, dist in cell["members"]:
            points.append([ci, cg.get("id"), cg.get("name"), cg.get("state"),
                           round(lat, 5), round(lng, 5), round(dist, 1)])
    return {"dates": dates, "cells": cells, "points": points}


def forecast_for_point(lat, lng, home=None, *, forecast_days=FORECAST_DAYS, **fetch_kw):
    """Every forecast day for one location, with home's high alongside.

    The by-name lookup path: no distance limit, no day/temperature/rain filters
    — you named a campground, so you want its forecast, not a verdict on it.

    Shares the same grid cells and cache as the search, so looking up a
    campground inside an area you've already searched is free, and a lookup
    warms that cell for a later search.
    """
    now = time.time()
    key = ((round(lat / GRID_DEG), round(lng / GRID_DEG)), forecast_days)
    daily = _cache_get(key, now)

    home_key = home_daily = None
    if home is not None:
        home_key = ((round(home[0] / GRID_DEG), round(home[1] / GRID_DEG)), forecast_days)
        home_daily = _cache_get(home_key, now)

    points, wants = [], []
    if daily is None:
        points.append((lat, lng)); wants.append("point")
    if home is not None and home_daily is None:
        points.append((float(home[0]), float(home[1]))); wants.append("home")
    if points:
        got = fetch_daily_forecasts(points, forecast_days=forecast_days, **fetch_kw)
        for want, value in zip(wants, got):
            if want == "point":
                daily = value
                if value is not None:
                    _cache_put(key, value, time.time())
            else:
                home_daily = value
                if value is not None:
                    _cache_put(home_key, value, time.time())

    if daily is None:
        return None

    home_by_date = {}
    if home_daily:
        for row in _day_rows(home_daily):
            if row["high"] is not None:
                home_by_date[row["date"]] = row["high"]

    days = []
    for row in _day_rows(daily):
        home_high = home_by_date.get(row["date"])
        days.append({
            "date": row["date"],
            "day": _weekday(row["date"])[:3],
            "high": None if row["high"] is None else round(row["high"], 1),
            "overnight_low": (None if row["overnight_low"] is None
                              else round(row["overnight_low"], 1)),
            "precip": row["precip"],
            "precip_chance": row["precip_chance"],
            "home_high": None if home_high is None else round(home_high, 1),
            "delta": (None if (home_high is None or row["high"] is None)
                      else round(row["high"] - home_high, 1)),
        })
    return days


def send_sms_notification(phone, message):
    """Send an SMS via textbelt (used by the find_summer.py CLI)."""
    body = urllib.parse.urlencode({
        "phone": phone, "message": message, "key": "textbelt",
    }).encode()
    try:
        with urllib.request.urlopen("https://textbelt.com/text", body, timeout=15) as resp:
            return json.loads(resp.read())
    except Exception as e:
        return {"success": False, "error": str(e)}


def load_config(config_file="home.json"):
    """Read home.json (gitignored per-machine config). Missing file → {}."""
    try:
        with open(config_file, "rt", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def load_campgrounds(input_file="campgrounds.json"):
    """Campground-kind entries only.

    The `kind` filter is the point: campgrounds.json is a unified database that
    also holds `kind: "family"` records (relatives' houses). summer_finder.py
    predated that and read the file raw, so once family entries landed it would
    have reported the weather at your relatives' homes as search results.
    """
    with open(input_file, "rt", encoding="utf-8") as f:
        return [e for e in json.load(f) if e.get("kind") != "family"]
