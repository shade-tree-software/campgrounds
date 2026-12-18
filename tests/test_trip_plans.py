"""Trip plans (AWH 2026-11-30, step 1: a read-only viewer).

Pinned here: the live checks (`trip_plans.check_plan`) against hand-made rows,
and who may see a plan — contributors only. A plan carries exact future dates
and starts from home, so a reader account, a share link and a campgrounds-only
account are all refused, and a slug can never reach outside the plans folder.

Plans, accounts and share links are temporary files; nothing real is read.

    python -m unittest tests.test_trip_plans -v
"""

import json
import os
import sys
import tempfile
import unittest
from unittest import mock
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import trip_plans  # noqa: E402
TP = trip_plans
import ekko_trips_app as A  # noqa: E402
from werkzeug.security import generate_password_hash  # noqa: E402


def _stop(day, d, cg_id, nights=1, dump=True, water=True, miles=200, hours=4.0):
    return {"day": day, "date": d, "campground_id": cg_id, "name": f"Camp {cg_id}",
            "state": "UT", "location": "38.5,-110.0", "nights": nights,
            "miles": miles, "drive_hours": hours, "dump": dump, "potable_water": water}


def _plan(*stops):
    return {"title": "Test", "constraints": {"max_miles_per_day": 300,
                                             "max_drive_hours_per_day": 6, "long_day": {}},
            "stops": list(stops), "end": {"date": "2027-10-20", "miles": 250}}


def _levels(stop):
    return [(f["level"], f["text"]) for f in stop["findings"]]


TODAY = date(2026, 11, 30)


class TestChecks(unittest.TestCase):

    def check(self, plan, entries):
        return trip_plans.check_plan(plan, {e["id"]: e for e in entries}, {}, today=TODAY)

    def test_dropped_entry_is_a_problem(self):
        out = self.check(_plan(_stop(1, "2027-10-01", 99)), [])
        self.assertIn("problem", [lv for lv, _ in _levels(out["stops"][0])])
        self.assertIsNone(out["stops"][0]["entry"])

    def test_absent_season_is_unknown_not_open(self):
        out = self.check(_plan(_stop(1, "2027-10-01", 1)), [{"id": 1, "name": "A"}])
        self.assertEqual(_levels(out["stops"][0]), [("unknown", "Season not recorded")])

    def test_season_misses_some_nights(self):
        e = {"id": 1, "name": "A", "season": {"opens": "05-15", "closes": "10-15"}}
        out = self.check(_plan(_stop(1, "2027-10-14", 1, nights=3)), [e])
        (lv, text), = _levels(out["stops"][0])
        self.assertEqual(lv, "problem")
        self.assertIn("1 of 3", text)          # 10-14 and 10-15 open, 10-16 not

    def test_closing_day_counts_as_open(self):
        e = {"id": 1, "name": "A", "season": {"opens": "05-15", "closes": "10-15"}}
        out = self.check(_plan(_stop(1, "2027-10-15", 1)), [e])
        self.assertEqual(_levels(out["stops"][0]), [])

    def test_season_over_new_year(self):
        e = {"id": 1, "name": "A", "season": {"opens": "11-01", "closes": "04-30"}}
        winter = self.check(_plan(_stop(1, "2027-01-10", 1)), [e])
        summer = self.check(_plan(_stop(1, "2027-07-10", 1)), [e])
        self.assertEqual(_levels(winter["stops"][0]), [])
        self.assertEqual(_levels(summer["stops"][0])[0][0], "problem")

    def test_year_round_and_closure(self):
        e = {"id": 1, "name": "A", "season": {"year_round": True},
             "status": {"operating": "temporarily_closed", "reopens": "2027"}}
        out = self.check(_plan(_stop(1, "2027-10-01", 1)), [e])
        self.assertEqual(_levels(out["stops"][0]),
                         [("problem", "Temporarily closed (reopens 2027)")])

    def test_driving_limits(self):
        e = {"id": 1, "name": "A", "season": {"year_round": True}}
        # A plan's own drive-hour cap is checked against EKKO's time at the
        # wheel, 0.89 of OSRM's hours: 6.5 OSRM h is 5.8 h, under a 6 h cap.
        out = self.check(_plan(_stop(1, "2027-10-01", 1, miles=290, hours=6.5)), [e])
        self.assertEqual(_levels(out["stops"][0]), [])
        self.assertEqual(out["stops"][0]["wheel_hours"], 5.8)
        out = self.check(_plan(_stop(1, "2027-10-01", 1, miles=310, hours=7.0)), [e])
        found = _levels(out["stops"][0])
        self.assertEqual(len(found), 2)
        # Informational only (AWH 2026-12-08): noted, never "to check".
        self.assertTrue(all(lv == "info" and t.startswith("Longer than the usual") for lv, t in found))
        self.assertIn("(6.2 h driving)", found[1][1])
        self.assertEqual(out["summary"]["warn"], 0)

    def test_long_days(self):
        e = {"id": 1, "name": "A", "season": {"year_round": True}}
        hours = [6.0, 8.5, 7.0, 6.0, 8.0, 6.0, 6.0, 6.0, 6.0, 8.6, 9.0]
        stops = [_stop(i + 1, f"2027-10-{i + 1:02d}", 1, miles=600, hours=h) for i, h in enumerate(hours)]
        plan = {"title": "T", "stops": stops, "end": {"date": "2027-10-20", "miles": 380, "drive_hours": 7.7}}
        out = self.check(plan, [e])
        f = [[(x["level"], x["text"]) for x in s["findings"]] for s in out["stops"]]
        self.assertEqual(f[0], [])                                   # no mileage cap: 600 mi in 6 h is fine
        # Every limit finding is informational on the page (AWH 2026-12-08);
        # the wording carries which rule a day departs from.
        self.assertIn("the one allowed in 5 driving days", f[1][0][1])  # first long day: allowed
        self.assertIn("second long day", f[4][0][1])                  # 3 driving days later: too soon
        self.assertIn("within 5 driving days", f[4][0][1])
        self.assertIn("the one allowed", f[9][0][1])                  # 5 driving days after the last one
        self.assertIn("Longer than even a long day", f[10][0][1])     # 9 h driving = 10.4 h door to door
        self.assertIn("drive home", out["end_findings"][0]["text"])   # usually not on the last day
        self.assertTrue(all(x[0] == "info" for day in f for x in day))
        self.assertEqual(out["end_findings"][0]["level"], "info")
        self.assertEqual(out["summary"]["warn"], 0)

    def test_limits_are_door_to_door(self):
        """AWH 2026-12-08: 8.5 h door to door, a long day 10 h, stops included."""
        self.assertEqual(trip_plans.door_to_door_hours(6.0), 7.0)      # 0.17 + 1.14 x 6
        self.assertIsNone(trip_plans.door_to_door_hours(None))
        e = {"id": 1, "name": "A", "season": {"year_round": True}}
        plan = {"title": "T", "stops": [_stop(1, "2027-10-01", 1, hours=6.5),
                                        _stop(2, "2027-10-02", 1, hours=7.4),
                                        _stop(3, "2027-10-03", 1, hours=6.0)],
                "end": {"date": "2027-10-04", "drive_hours": 4}}
        out = self.check(plan, [e])
        self.assertEqual(out["stops"][0]["door_hours"], 7.6)
        self.assertEqual(_levels(out["stops"][0]), [])                 # 7.6 h door to door: a normal day
        f = out["stops"][1]["findings"][0]                            # 7.4 h driving = 8.6 h door to door
        self.assertEqual(f["level"], "info")
        self.assertIn("6.6 h driving / 8.6 h door to door", f["text"])
        self.assertEqual(out["end_door_hours"], 4.7)

    def test_long_day_never_first(self):
        e = {"id": 1, "name": "A", "season": {"year_round": True}}
        plan = {"title": "T", "stops": [_stop(1, "2027-10-01", 1, miles=400, hours=8.0)],
                "end": {"date": "2027-10-02", "miles": 100, "drive_hours": 2}}
        out = self.check(plan, [e])
        self.assertIn("on the first day out", out["stops"][0]["findings"][0]["text"])

    def test_long_day_never_to_or_from_family(self):
        cg = {"id": 1, "name": "A", "season": {"year_round": True}}
        fam = {"id": 5, "name": "Aunt", "kind": "family", "location": "41.5000,-95.5000"}
        stops = [_stop(1, "2027-10-01", 1, hours=6), _stop(2, "2027-10-02", 5, hours=8.0),
                 _stop(3, "2027-10-04", 1, hours=8.0), _stop(4, "2027-10-05", 1, hours=6)]
        out = self.check({"title": "T", "stops": stops,
                          "end": {"date": "2027-10-06", "drive_hours": 5}}, [cg, fam])
        for k in (1, 2):                                             # the drive in and the drive out
            self.assertIn("family visit", out["stops"][k]["findings"][0]["text"])

    def test_two_unserviced_nights_in_a_row(self):
        e = {"id": 1, "name": "A", "season": {"year_round": True}}
        out = self.check(_plan(_stop(1, "2027-10-01", 1, dump=False),
                               # null is NOT a confirmed dump
                               _stop(2, "2027-10-02", 1, dump=None),
                               _stop(3, "2027-10-03", 1)), [e])
        self.assertEqual(_levels(out["stops"][0]), [])
        self.assertIn("Second night", _levels(out["stops"][1])[0][1])
        self.assertEqual(_levels(out["stops"][2]), [])

    def test_booking_window(self):
        e = {"id": 1, "name": "A", "season": {"year_round": True},
             "booking": {"window_opens_days": 180}}
        far = self.check(_plan(_stop(1, "2027-10-01", 1)), [e])
        near = self.check(_plan(_stop(1, "2027-03-01", 1)), [e])
        self.assertEqual(far["stops"][0]["entry"]["book_opens"], "2027-04-04")
        self.assertEqual(_levels(far["stops"][0]), [])
        self.assertEqual(_levels(near["stops"][0])[0][0], "warn")

    def test_a_reserved_night_has_nothing_left_to_book(self):
        open_now = {"id": 1, "name": "A", "season": {"year_round": True},
                    "booking": {"window_opens_days": 180}}
        fcfs = {"id": 2, "name": "B", "season": {"year_round": True},
                "booking": {"reservable": False}}
        fam = {"id": 3, "name": "Aunt's", "kind": "family", "location": "38.5,-110.0"}
        a, b = _stop(1, "2027-03-01", 1), _stop(2, "2027-03-02", 2)
        out = self.check(_plan(a, b, _stop(3, "2027-03-03", 3)), [open_now, fcfs, fam])
        self.assertEqual([lv for lv, _ in _levels(out["stops"][0])], ["warn"])
        self.assertEqual([lv for lv, _ in _levels(out["stops"][1])], ["warn"])
        self.assertEqual((out["summary"]["bookable"], out["summary"]["reserved"]), (2, 0))
        a["reserved"] = b["reserved"] = True
        out = self.check(_plan(a, b, _stop(3, "2027-03-03", 3, )), [open_now, fcfs, fam])
        self.assertEqual(_levels(out["stops"][0]), [])
        self.assertEqual(_levels(out["stops"][1]), [])
        self.assertFalse(out["stops"][2]["bookable"])            # a relative's house is never booked
        self.assertEqual((out["summary"]["bookable"], out["summary"]["reserved"]), (2, 2))

    def test_walk_ups_alongside_reservations_are_not_fcfs_only(self):
        both = {"id": 1, "name": "A", "season": {"year_round": True},
                "booking": {"reservable": True, "fcfs": "always", "window_opens_days": 330}}
        walk_up = {"id": 2, "name": "B", "season": {"year_round": True},
                   "booking": {"reservable": False, "fcfs": "always"}}
        out = self.check(_plan(_stop(1, "2027-07-01", 1), _stop(2, "2027-07-02", 2)),
                         [both, walk_up])
        self.assertEqual([lv for lv, _ in _levels(out["stops"][0])], ["warn"])
        self.assertIn("Reservations open now", _levels(out["stops"][0])[0][1])
        self.assertEqual(_levels(out["stops"][1]),
                         [("warn", "First-come, first-served only")])

    def test_family_stop_carries_only_the_driveway_coords(self):
        fam = {"id": 5, "kind": "family", "name": "Aunt", "location": "41.5000,-95.5000",
               "driveway_location": "41.5001,-95.5001"}
        stop = _stop(1, "2027-07-03", 5, nights=2)
        stop["location"] = "41.6000,-95.6000"                     # a public point nearby
        out = self.check(_plan(stop), [fam])["stops"][0]
        self.assertEqual(out["entry"], {"id": 5, "name": "Aunt", "kind": "family",
                                        "location": "41.5001,-95.5001"})
        self.assertEqual(out["findings"], [])

    def test_summary_counts_and_miles(self):
        out = self.check(_plan(_stop(1, "2027-10-01", 99, nights=2)), [])
        self.assertEqual(out["summary"]["nights"], 2)
        self.assertEqual(out["summary"]["miles"], 450)
        self.assertEqual(out["summary"]["problem"], 1)


class TestLoading(unittest.TestCase):

    def test_via_points_parse_and_bad_ones_drop(self):
        stop = _stop(1, "2027-10-01", 1)
        stop["via"] = [{"name": "Mountainair", "location": "34.5203,-106.2434"},
                       "34.6006,-105.2075", {"name": "no location"}, "95,0", "x,y"]
        out = trip_plans.check_plan(_plan(stop, _stop(2, "2027-10-02", 1)), {})["stops"]
        self.assertEqual(out[0]["via_points"], [[34.5203, -106.2434], [34.6006, -105.2075]])
        self.assertEqual(out[1]["via_points"], [])

    def test_end_via_points(self):
        plan = _plan(_stop(1, "2027-10-01", 1))
        self.assertEqual(trip_plans.check_plan(plan, {})["end_via_points"], [])
        plan["end"] = {"via": ["36.0,-79.8", "bad"]}
        self.assertEqual(trip_plans.check_plan(plan, {})["end_via_points"], [[36.0, -79.8]])

    def test_slugs_cannot_escape(self):
        d = tempfile.mkdtemp()
        for bad in ("../users", "..", "a/b", "", ".hidden"):
            self.assertIsNone(trip_plans.load_plan(d, bad), bad)

    def test_unreadable_and_shapeless_files_are_skipped(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "good.json"), "w") as f:
            json.dump(_plan(), f)
        with open(os.path.join(d, "bad.json"), "w") as f:
            f.write("{not json")
        with open(os.path.join(d, "nostops.json"), "w") as f:
            json.dump({"title": "x"}, f)
        self.assertEqual([s for s, _ in trip_plans.list_plans(d)], ["good"])


_SAVED = {}
TOKEN = "plantesttoken000000000000000000"


def setUpModule():
    tmp = tempfile.mkdtemp()
    for name in ("USERS_FILE", "SHARE_TOKENS_FILE", "ACCESS_LOG_FILE",
                 "CAMPGROUND_VIEWS_FILE", "TRIP_PLANS_DIR"):
        _SAVED[name] = getattr(A, name)
        setattr(A, name, os.path.join(tmp, name.lower()))
    os.makedirs(A.TRIP_PLANS_DIR)
    with open(os.path.join(A.TRIP_PLANS_DIR, "test-plan.json"), "w") as f:
        json.dump(_plan(_stop(1, "2027-10-01", 999999999)), f)
    h = generate_password_hash("x")
    with open(A.USERS_FILE, "w") as fh:
        json.dump({"admin": {"password_hash": h, "is_admin": True},
                   "uploader": {"password_hash": h, "can_upload": True},
                   "viewer": {"password_hash": h},
                   "camper": {"password_hash": h, "campgrounds_only": True,
                              "can_upload": True}}, fh)
    with open(A.SHARE_TOKENS_FILE, "w") as fh:
        json.dump({TOKEN: {"label": "t", "next": "/"}}, fh)


def tearDownModule():
    for name, value in _SAVED.items():
        setattr(A, name, value)


def _client(user):
    c = A.app.test_client()
    with c.session_transaction() as sess:
        sess["_user_id"] = user
        sess["_fresh"] = True
    return c


class TestAccess(unittest.TestCase):

    def test_contributors_see_plans(self):
        for user in ("admin", "uploader"):
            c = _client(user)
            with self.subTest(user=user):
                self.assertEqual(c.get("/plans").status_code, 200)
                r = c.get("/plans/test-plan")
                self.assertEqual(r.status_code, 200)
                self.assertIn(b"No longer in the campground database", r.data)
                self.assertEqual(c.get("/plans/missing").status_code, 404)

    def test_everyone_else_is_turned_away(self):
        share = A.app.test_client()
        self.assertEqual(share.get("/s/" + TOKEN).status_code, 302)
        for label, c in (("viewer", _client("viewer")), ("camper", _client("camper")),
                         ("share link", share), ("anonymous", A.app.test_client())):
            for url in ("/plans", "/plans/test-plan"):
                with self.subTest(who=label, url=url):
                    r = c.get(url)
                    self.assertEqual(r.status_code, 302)
                    # A redirect AWAY (the map, or login for anonymous,
                    # which carries ?next= back), never a page of the plan.
                    self.assertFalse(r.headers["Location"].split("?")[0]
                                     .startswith("/plans"))

    def test_plan_overlay_on_campground_map_is_contributor_only(self):
        r = _client("uploader").get("/campgrounds/map?plan=test-plan")
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"const PLAN =", r.data)
        self.assertNotIn(b"const PLAN =", _client("uploader").get("/campgrounds/map?plan=missing").data)
        # A plain viewer and the campgrounds-only role (even with can_upload)
        # get the ordinary map: the plan is silently ignored.
        for user in ("viewer", "camper"):
            with self.subTest(user=user):
                r = _client(user).get("/campgrounds/map?plan=test-plan")
                self.assertEqual(r.status_code, 200)
                self.assertNotIn(b"const PLAN =", r.data)

    def test_map_overlay_carries_the_route_editing_data(self):
        # AWH 2026-12-18: the campground map edits a plan's waypoints too, so a
        # contributor's overlay carries every leg's stored waypoints (one list per
        # night, then the drive home) and the plan's version for the 409 check.
        import re
        html = _client("uploader").get("/campgrounds/map?plan=test-plan").get_data(as_text=True)
        plan = json.loads(re.search(r"const PLAN = (\{.*?\});\n", html).group(1))
        stored = TP.load_plan(A.TRIP_PLANS_DIR, "test-plan")
        self.assertEqual(len(plan["edit"]["vias"]), len(stored["stops"]) + 1)
        self.assertEqual(plan["edit"]["vias"][:-1], [s.get("via") or [] for s in stored["stops"]])
        self.assertEqual(plan["edit"]["version"], A._plan_version("test-plan"))
        self.assertIn('src="/static/plan-route-edit.js', html)
        self.assertNotIn('src="/static/plan-route-edit.js', _client("uploader").get("/campgrounds/map").get_data(as_text=True))

    def test_map_rings_the_same_stops_as_the_plan_page(self):
        # AWH 2026-12-14: the plan page rings a warn-only stop in gold and the
        # map didn't, because the overlay carried only `problem`.
        stops = [{"day": i + 1, "location": f"3{i}.0,-8{i}.0", "findings": [{"level": lv} for lv in lvs]}
                 for i, lvs in enumerate([["warn"], ["problem", "warn"], [], ["info"]])]
        with mock.patch.object(A.trip_plans, "load_plan", return_value={"stops": []}), \
             mock.patch.object(A.trip_plans, "check_plan", return_value={"stops": stops, "end_planned": [], "end_via_points": []}):
            got = [(s["problem"], s["warn"]) for s in A._plan_map_overlay("x")["stops"]]
        self.assertEqual(got, [(False, True), (True, True), (False, False), (False, False)])
        page = open(os.path.join(os.path.dirname(A.__file__), "templates", "campground_map.html")).read()
        self.assertIn("const ring = !s.problem && s.warn ? '#c9a84c' : '#fff';", page)

    def test_not_on_the_campgrounds_only_allowlist(self):
        self.assertFalse({"plans_list", "plan_detail"} & A.CAMPGROUNDS_ONLY_ENDPOINTS)


class TestEdits(unittest.TestCase):
    """Swapping a night's campground and setting a leg (AWH 2026-12-07)."""

    def plan(self):
        a, b = _stop(1, "2027-10-01", 1), _stop(2, "2027-10-02", 2)
        a["via"] = [{"name": "Clito Road", "location": "32.46,-81.66"}]
        b["via"] = ["33.0,-81.0"]
        b["note"] = "About camp 2"
        p = _plan(a, b)
        p["end"]["via"] = ["36.0,-79.8"]
        p["totals"] = {"miles_approx": 650}
        return p

    def test_replace_keeps_dates_and_vias_and_flags_both_legs(self):
        p = self.plan()
        new = {"id": 7, "name": "New Camp", "state": "GA", "location": "32.7,-81.8",
               "hookups": {"water": True, "sewer": True}}
        trip_plans.replace_stop(p, 1, new, {}, today=TODAY)
        stop, end = p["stops"][1], p["end"]
        self.assertEqual((stop["campground_id"], stop["name"], stop["location"]), (7, "New Camp", "32.7,-81.8"))
        self.assertEqual((stop["day"], stop["date"], stop["nights"]), (2, "2027-10-02", 1))
        self.assertEqual((stop["dump"], stop["potable_water"]), (True, True))   # sewer + water hookups
        self.assertNotIn("note", stop)
        self.assertEqual(stop["replaced"], {"name": "Camp 2", "on": "2026-11-30"})
        self.assertEqual(stop["via"], ["33.0,-81.0"])                           # the chosen roads stay
        for rec in (stop, end):
            self.assertTrue(rec["needs_route"])
            self.assertIsNone(rec["miles"])
        self.assertNotIn("needs_route", p["stops"][0])                          # the leg before is untouched
        self.assertNotIn("miles_approx", p["totals"])                           # unknown until re-routed
        out = trip_plans.check_plan(p, {7: new}, {}, today=TODAY)
        self.assertIn(("unknown", "Drive into this stop not recalculated yet"), _levels(out["stops"][1]))
        self.assertIn({"level": "unknown", "text": "Drive home not recalculated yet"}, out["end_findings"])

    def test_unknown_services_stay_unknown(self):
        p = self.plan()
        trip_plans.replace_stop(p, 0, {"id": 8, "name": "X", "location": "33,-80"}, {}, today=TODAY)
        self.assertEqual((p["stops"][0]["dump"], p["stops"][0]["potable_water"]), (None, None))

    def test_replace_refuses_bad_requests(self):
        p = self.plan()
        for idx, entry in ((5, {"id": 8, "name": "X", "location": "33,-80"}),
                           (0, None),
                           (0, {"id": 8, "name": "X", "kind": "family", "location": "33,-80"}),
                           (0, {"id": 8, "name": "X"}),
                           (0, {"id": 1, "name": "Camp 1", "location": "33,-80"})):
            with self.subTest(idx=idx, entry=entry):
                with self.assertRaises(trip_plans.PlanEditError):
                    trip_plans.replace_stop(p, idx, entry, {}, today=TODAY)

    def test_booking_box_and_note(self):
        p = self.plan()
        trip_plans.set_stop_booking(p, 0, True, "  Gate code 4471\r\nGate shuts 10 pm  ")
        self.assertEqual((p["stops"][0]["reserved"], p["stops"][0]["user_note"]),
                         (True, "Gate code 4471\nGate shuts 10 pm"))
        trip_plans.set_stop_booking(p, 0, user_note="Site 12")           # reserved left alone
        self.assertEqual((p["stops"][0]["reserved"], p["stops"][0]["user_note"]), (True, "Site 12"))
        trip_plans.set_stop_booking(p, 0, False, "   ")                   # both cleared, keys gone
        self.assertNotIn("reserved", p["stops"][0])
        self.assertNotIn("user_note", p["stops"][0])
        for idx, reserved, note in ((5, True, None), (0, "yes", None), (0, None, 7), (0, None, "x" * 2001)):
            with self.subTest(idx=idx, reserved=reserved, note=str(note)[:10]):
                with self.assertRaises(trip_plans.PlanEditError):
                    trip_plans.set_stop_booking(p, idx, reserved, note)

    def test_replace_carries_the_booking_onto_replaced(self):
        p = self.plan()
        trip_plans.set_stop_booking(p, 1, True, "Gate code 4471")
        trip_plans.replace_stop(p, 1, {"id": 7, "name": "N", "location": "32.7,-81.8"}, {}, today=TODAY)
        stop = p["stops"][1]
        self.assertNotIn("reserved", stop)
        self.assertNotIn("user_note", stop)
        self.assertEqual(stop["replaced"], {"name": "Camp 2", "on": "2026-11-30", "reserved": True,
                                            "user_note": "Gate code 4471"})

    def test_set_leg_stores_figures_and_clears_the_flag(self):
        p = self.plan()
        trip_plans.replace_stop(p, 1, {"id": 7, "name": "N", "location": "32.7,-81.8"}, {}, today=TODAY)
        trip_plans.set_leg(p, 1, [{"name": "Millen", "location": [32.80451, -81.94912]}],
                           288.4, 6.912, "US-301 → GA-21", today=TODAY)
        stop = p["stops"][1]
        self.assertEqual(stop["via"], [{"name": "Millen", "location": "32.80451,-81.94912"}])
        self.assertEqual((stop["miles"], stop["drive_hours"], stop["route"]), (288, 6.91, "US-301 → GA-21"))
        self.assertNotIn("needs_route", stop)
        trip_plans.set_leg(p, 2, [], 250, 5.0, "", today=TODAY)                 # the drive home
        self.assertEqual(p["end"]["via"], [])
        self.assertEqual(p["totals"]["miles_approx"], 200 + 288 + 250)

    def test_set_leg_without_figures_leaves_it_flagged(self):
        p = self.plan()
        trip_plans.set_leg(p, 0, ["33.1,-80.1"], today=TODAY)
        self.assertTrue(p["stops"][0]["needs_route"])
        self.assertEqual(p["stops"][0]["via"], [{"name": "Waypoint", "location": "33.10000,-80.10000"}])

    def test_set_leg_refuses_bad_input(self):
        p = self.plan()
        for leg, via, miles in ((9, [], 1), (0, "x", 1), (0, ["bad"], 1), (0, ["95,0"], 1),
                                (0, ["33,-80"] * 41, 1), (0, [], 99999)):
            with self.subTest(leg=leg, via=str(via)[:20], miles=miles):
                with self.assertRaises(trip_plans.PlanEditError):
                    trip_plans.set_leg(p, leg, via, miles, 5.0, today=TODAY)


class TestStopsAndOutings(unittest.TestCase):
    """Planned stops on a drive and outings on a day at camp (AWH 2026-12-08)."""

    def plan(self):
        a, b = _stop(1, "2027-10-01", 1, hours=5.0), _stop(2, "2027-10-02", 2, nights=3)
        a["via"] = [{"name": "Clito Road", "location": "32.46,-81.66"},
                    {"name": "Air Museum", "location": "32.5,-81.7", "stop": True, "minutes": 90,
                     "note": "Closed Mondays", "url": "https://example.org/museum"}]
        return _plan(a, b)

    def test_stop_minutes_count_door_to_door(self):
        out = trip_plans.check_plan(self.plan(), {}, {}, today=TODAY)
        s0 = out["stops"][0]
        self.assertEqual([p["name"] for p in s0["planned"]], ["Air Museum"])   # the bare waypoint isn't one
        self.assertEqual(s0["stop_minutes"], 90)
        self.assertEqual(s0["door_hours"], trip_plans.door_to_door_hours(5.0) + 1.5)
        self.assertEqual(s0["wheel_hours"], trip_plans.wheel_hours(5.0))      # driving time unchanged

    def test_stop_minutes_can_make_a_long_day(self):
        p = self.plan()
        p["constraints"] = {"max_total_hours_per_day": 8.5,
                            "long_day": {"max_total_hours": 10, "one_in_days": 5}}
        p["stops"][0]["drive_hours"] = 6.4          # 7.5 h door to door before the museum
        p["stops"][0]["via"][1]["minutes"] = 120     # 9.5 h with it
        f = trip_plans.check_plan(p, {}, {}, today=TODAY)["stops"][0]["findings"]
        self.assertTrue(any(x["level"] == "info" and "2 h of it at planned stops" in x["text"] for x in f), f)

    def test_clean_via_keeps_stop_fields_and_drops_bad_ones(self):
        out = trip_plans._clean_via([
            {"name": "Museum", "location": "32.5,-81.7", "stop": True, "minutes": "75",
             "note": "  Tickets online  ", "url": "javascript:alert(1)"},
            {"name": "Bend", "location": "32.4,-81.6", "minutes": 30, "note": "x"}])
        self.assertEqual(out[0], {"name": "Museum", "location": "32.50000,-81.70000", "stop": True,
                                  "minutes": 75, "note": "Tickets online"})   # no unsafe link
        self.assertEqual(out[1], {"name": "Bend", "location": "32.40000,-81.60000"})  # a waypoint stays bare

    def test_outing_days_and_set_outing(self):
        p = self.plan()
        days = trip_plans.check_plan(p, {}, {}, today=TODAY)["stops"][1]["outing_days"]
        self.assertEqual([d["date"] for d in days], ["2027-10-03", "2027-10-04"])   # nights 2 and 3
        self.assertEqual(trip_plans.check_plan(p, {}, {}, today=TODAY)["stops"][0]["outing_days"], [])
        places = [{"name": "Falls", "location": "38.6,-110.2", "minutes": 60},
                  {"name": "Overlook", "location": "38.7,-110.3"}]
        trip_plans.set_outing(p, 1, "2027-10-03", places, 40, 1.0, "UT-24", today=TODAY)
        rec = p["stops"][1]["outings"][0]
        self.assertEqual([x["stop"] for x in rec["places"]], [True, True])       # every place is a stop
        self.assertEqual((rec["miles"], rec["drive_hours"]), (40, 1.0))
        day = trip_plans.check_plan(p, {}, {}, today=TODAY)["stops"][1]["outing_days"][0]
        self.assertEqual(day["door_hours"], trip_plans.door_to_door_hours(1.0, 60))
        for bad_day in ("2027-10-02", "2027-10-05", "nonsense"):                 # arrival day, after, junk
            with self.subTest(day=bad_day), self.assertRaises(trip_plans.PlanEditError):
                trip_plans.set_outing(p, 1, bad_day, places, today=TODAY)
        with self.assertRaises(trip_plans.PlanEditError):
            trip_plans.set_outing(p, 1, "2027-10-04", places * 6, today=TODAY)  # over 10 places
        trip_plans.set_outing(p, 1, "2027-10-04", places[:1], today=TODAY)       # unrouted
        self.assertTrue(p["stops"][1]["outings"][1]["needs_route"])
        trip_plans.set_outing(p, 1, "2027-10-03", [], today=TODAY)
        trip_plans.set_outing(p, 1, "2027-10-04", [], today=TODAY)
        self.assertNotIn("outings", p["stops"][1])                                # removed entirely

    def test_replacing_the_campground_reroutes_its_outings(self):
        p = self.plan()
        trip_plans.set_outing(p, 1, "2027-10-03", [{"name": "Falls", "location": "38.6,-110.2"}],
                              40, 1.0, "UT-24", today=TODAY)
        trip_plans.replace_stop(p, 1, {"id": 9, "name": "Other", "location": "38.9,-110.4"}, {}, today=TODAY)
        rec = p["stops"][1]["outings"][0]
        self.assertTrue(rec["needs_route"])
        self.assertEqual(rec["places"][0]["name"], "Falls")                        # the places stay
        out = trip_plans.check_plan(p, {}, {}, today=TODAY)
        self.assertIn(("unknown", "Outing on Sun Oct 3 not routed yet"), _levels(out["stops"][1]))

    def test_an_outing_off_the_stays_days_is_reported(self):
        p = self.plan()
        p["stops"][1]["outings"] = [{"date": "2027-11-01", "places": []}]
        out = trip_plans.check_plan(p, {}, {}, today=TODAY)
        self.assertIn(("unknown", "An outing dated 2027-11-01 isn't a day spent here"), _levels(out["stops"][1]))


class TestEditApi(unittest.TestCase):
    """The plan-edit endpoints: contributors only, versioned, undoable."""

    ENTRIES = {1: {"id": 1, "name": "Camp 1", "location": "38.5,-110.0", "state": "UT"},
               2: {"id": 2, "name": "Camp 2", "location": "38.6,-110.1", "state": "UT"},
               3: {"id": 3, "name": "Far Camp", "location": "45.0,-90.0", "state": "WI"},
               4: {"id": 4, "name": "Aunt's", "kind": "family", "location": "38.5,-110.0"}}

    def setUp(self):
        self._orig = A._locations_by_id
        A._locations_by_id = lambda: dict(self.ENTRIES)
        self.path = os.path.join(A.TRIP_PLANS_DIR, "edit-plan.json")
        with open(self.path, "w") as f:
            json.dump(_plan(_stop(1, "2027-10-01", 1), _stop(2, "2027-10-02", 1)), f)
        self.addCleanup(lambda: setattr(A, "_locations_by_id", self._orig))

    def tearDown(self):
        import shutil
        shutil.rmtree(os.path.join(A.TRIP_PLANS_DIR, ".history"), ignore_errors=True)

    def load(self):
        with open(self.path) as f:
            return json.load(f)

    def test_replace_then_route_then_undo(self):
        c = _client("uploader")
        r = c.post("/api/plans/edit-plan/stops/1/campground", json={"campground_id": 2})
        self.assertEqual(r.status_code, 200, r.data)
        v = r.get_json()["version"]
        self.assertTrue(r.get_json()["can_undo"])
        self.assertEqual(self.load()["stops"][1]["campground_id"], 2)
        r = c.put("/api/plans/edit-plan/legs/1", json={"via": [], "miles": 20, "drive_hours": .5,
                                                       "route": "UT-24", "version": v})
        self.assertEqual(r.status_code, 200, r.data)
        self.assertEqual(self.load()["stops"][1]["miles"], 20)
        # A stale version (another tab) is refused, nothing written.
        r = c.put("/api/plans/edit-plan/legs/1", json={"via": [], "version": v})
        self.assertEqual(r.status_code, 409)
        self.assertEqual(self.load()["stops"][1]["miles"], 20)
        # Re-routing the flagged leg completed the swap, so ONE Undo takes the
        # whole swap back.
        self.assertEqual(c.post("/api/plans/edit-plan/undo", json={}).status_code, 200)
        self.assertEqual(self.load()["stops"][1]["campground_id"], 1)
        self.assertEqual(self.load()["stops"][1]["miles"], 200)
        self.assertEqual(c.post("/api/plans/edit-plan/undo", json={}).status_code, 400)

    def test_a_waypoint_change_is_its_own_undo_step(self):
        c = _client("admin")
        r = c.put("/api/plans/edit-plan/legs/0", json={"via": ["38.4,-110.2"], "miles": 210,
                                                       "drive_hours": 4.2, "route": "UT-24"})
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.get_json()["can_undo"])
        self.assertEqual(c.post("/api/plans/edit-plan/undo", json={}).status_code, 200)
        self.assertNotIn("via", self.load()["stops"][0])

    def test_booking_endpoint_saves_and_undoes(self):
        c = _client("uploader")
        r = c.put("/api/plans/edit-plan/stops/0/booking", json={"reserved": True, "user_note": "Gate <b>4471</b>"})
        self.assertEqual(r.status_code, 200, r.data)
        self.assertTrue(r.get_json()["can_undo"])
        self.assertEqual((self.load()["stops"][0]["reserved"], self.load()["stops"][0]["user_note"]),
                         (True, "Gate <b>4471</b>"))
        page = c.get("/plans/edit-plan").data
        self.assertIn(b"1 of 2 reserved", page)
        self.assertIn(b"Gate &lt;b&gt;4471&lt;/b&gt;", page)                # escaped, never markup
        self.assertNotIn(b"Gate <b>4471</b>", page)
        self.assertEqual(c.put("/api/plans/edit-plan/stops/0/booking", json={}).status_code, 400)
        self.assertEqual(c.put("/api/plans/edit-plan/stops/9/booking", json={"reserved": True}).status_code, 400)
        self.assertEqual(c.put("/api/plans/edit-plan/stops/0/booking",
                               json={"reserved": False, "version": "1"}).status_code, 409)
        # Both maps mark the reserved night: the plan page's markers and the
        # plan overlay on the campground map.
        self.assertIn(b"const RESERVED =", page)
        overlay = A._plan_map_overlay("edit-plan")
        self.assertEqual([s["reserved"] for s in overlay["stops"]], [True, False])
        self.assertEqual(c.post("/api/plans/edit-plan/undo", json={}).status_code, 200)
        self.assertNotIn("reserved", self.load()["stops"][0])
        self.assertEqual([s["reserved"] for s in A._plan_map_overlay("edit-plan")["stops"]], [False, False])

    def test_outing_endpoint_routes_undoes_and_escapes(self):
        with open(self.path) as f:
            p = json.load(f)
        p["stops"][1]["nights"] = 2
        with open(self.path, "w") as f:
            json.dump(p, f)
        c = _client("uploader")
        url = "/api/plans/edit-plan/stops/1/outings/2027-10-03"
        places = [{"name": "Arch <script>", "location": "38.62,-110.15", "minutes": 45,
                   "note": "Pay <b>here</b>", "url": "https://example.org/a"}]
        r = c.put(url, json={"places": places, "miles": 22, "drive_hours": .6, "route": "UT-24"})
        self.assertEqual(r.status_code, 200, r.data)
        self.assertEqual(self.load()["stops"][1]["outings"][0]["miles"], 22)
        page = c.get("/plans/edit-plan").data
        self.assertIn(b"Arch &lt;script&gt;", page)
        self.assertNotIn(b"Arch <script>", page)
        self.assertNotIn(b"Pay <b>here</b>", page)
        self.assertIn(b"22 mi round trip", page)
        self.assertEqual(c.put("/api/plans/edit-plan/stops/1/outings/2027-10-02",
                               json={"places": places}).status_code, 400)          # the arrival day
        # The car app follows the loop on that day, from and back to the campground.
        legs = [l for pl in A._car_plans() if pl["slug"] == "edit-plan" for l in pl["legs"]]
        loop = [l for l in legs if l.get("outing")]
        self.assertEqual(len(loop), 1)
        self.assertEqual((loop[0]["date"], loop[0]["from"], loop[0]["to"]), ("2027-10-03", [38.5, -110.0], [38.5, -110.0]))
        self.assertEqual(loop[0]["stops"][0]["minutes"], 45)
        self.assertEqual(c.post("/api/plans/edit-plan/undo", json={}).status_code, 200)
        self.assertNotIn("outings", self.load()["stops"][1])

    def test_a_planned_stop_on_a_leg_reaches_the_car_app(self):
        c = _client("admin")
        r = c.put("/api/plans/edit-plan/legs/1", json={"via": [
            {"name": "Museum", "location": "38.55,-110.05", "stop": True, "minutes": 60}],
            "miles": 30, "drive_hours": .8, "route": "UT-24"})
        self.assertEqual(r.status_code, 200, r.data)
        legs = [l for pl in A._car_plans() if pl["slug"] == "edit-plan" for l in pl["legs"]]
        self.assertEqual(legs[1]["stops"], [{"name": "Museum", "lat": 38.55, "lng": -110.05,
                                             "minutes": 60, "note": None}])
        self.assertEqual(legs[1]["via"], [[38.55, -110.05]])                       # routed through it
        self.assertIn(b"with 1 h at stops", c.get("/plans/edit-plan").data)

    def test_campground_map_overlay_carries_stops_and_outings(self):
        with open(self.path) as f:
            p = json.load(f)
        p["stops"][1]["nights"] = 2
        p["stops"][0]["via"] = [{"name": "Museum", "location": "38.55,-110.05", "stop": True,
                                 "minutes": 90, "url": "https://example.org/m"}]
        p["stops"][1]["outings"] = [{"date": "2027-10-03", "miles": 9, "drive_hours": .3,
                                     "places": [{"name": "Arch", "location": "38.62,-110.15", "stop": True}]}]
        with open(self.path, "w") as f:
            json.dump(p, f)
        ov = A._plan_map_overlay("edit-plan")
        self.assertEqual([(x["name"], x["when"], x["card"]) for x in ov["planned"]],
                         [("Museum", "Day 1", "stop-0"), ("Arch", "Outing Sun Oct 3", "stop-1")])
        self.assertEqual([{k: o[k] for k in ("label", "from", "places")} for o in ov["outings"]],
                         [{"label": "Sun Oct 3", "from": [38.5, -110.0], "places": [[38.62, -110.15]]}])
        self.assertEqual((ov["outings"][0]["stats"]["miles"], ov["outings"][0]["stats"]["outing"]), (9, True))
        # One day's figures per leg: the drives into both nights, then home.
        self.assertEqual(len(ov["legs"]), 3)

    def test_page_shows_the_flag_and_the_replaced_name(self):
        c = _client("admin")
        c.post("/api/plans/edit-plan/stops/1/campground", json={"campground_id": 2})
        r = c.get("/plans/edit-plan")
        self.assertIn(b"Drive into this stop not recalculated yet", r.data)
        self.assertIn(b"Replaced Camp 1", r.data)
        self.assertIn(b"8.5 h door to door or 6 h driving or 300 mi a day", r.data)   # the limits line
        self.assertIn(b"~4.7 h door to door", r.data)                   # the stop still routed (4 h)

    def test_bad_campgrounds_are_refused(self):
        c = _client("admin")
        for cg in (4, 999, "x", None):
            with self.subTest(cg=cg):
                r = c.post("/api/plans/edit-plan/stops/0/campground", json={"campground_id": cg})
                self.assertEqual(r.status_code, 400)
        self.assertEqual(c.post("/api/plans/missing/stops/0/campground",
                                json={"campground_id": 2}).status_code, 404)

    def test_candidates_nearest_first_family_and_far_ones_left_out(self):
        c = _client("uploader")
        rows = c.get("/api/plans/edit-plan/candidates?stop=0").get_json()
        self.assertEqual([r["id"] for r in rows], [2])          # not itself, not family, not 900 mi off
        rows = c.get("/api/plans/edit-plan/candidates?stop=0&q=far").get_json()
        self.assertEqual([r["id"] for r in rows], [3])          # by name, any distance

    def test_only_contributors_may_edit(self):
        share = A.app.test_client()
        share.get("/s/" + TOKEN)
        for label, c in (("viewer", _client("viewer")), ("camper", _client("camper")),
                         ("share link", share)):
            for method, url in (("post", "/api/plans/edit-plan/stops/0/campground"),
                                ("put", "/api/plans/edit-plan/legs/0"),
                                ("post", "/api/plans/edit-plan/undo"),
                                ("put", "/api/plans/edit-plan/stops/0/booking"),
                                ("get", "/api/plans/edit-plan/candidates?stop=0")):
                with self.subTest(who=label, url=url):
                    r = getattr(c, method)(url, json={"campground_id": 2, "via": [], "reserved": True}) if method != "get" else c.get(url)
                    self.assertEqual(r.status_code, 403)
        self.assertEqual(self.load()["stops"][0]["campground_id"], 1)
        self.assertNotIn("reserved", self.load()["stops"][0])



class TestRerouteFromTheMap(unittest.TestCase):
    """AWH 2026-12-13: "Put in plan" on the campground map finishes the swap
    there. /reroute lists the drives (and outing loops) the swap left without
    figures, with the points to route and the body to send back; home never
    appears, only the plan's public route anchor in its place."""

    ENTRIES = TestEditApi.ENTRIES
    HOME = (37.111, -79.222)            # made up

    def setUp(self):
        self._orig = (A._locations_by_id, A.HOME_FILE)
        A._locations_by_id = lambda: dict(self.ENTRIES)
        self.addCleanup(lambda: (setattr(A, "_locations_by_id", self._orig[0]),
                                 setattr(A, "HOME_FILE", self._orig[1])))
        tmp = tempfile.mkdtemp()
        A.HOME_FILE = os.path.join(tmp, "home.json")
        with open(A.HOME_FILE, "w") as f:
            json.dump({"home_lat": self.HOME[0], "home_long": self.HOME[1],
                       "home_altitude_meters": 100}, f)
        self.path = os.path.join(A.TRIP_PLANS_DIR, "reroute-plan.json")
        p = _plan(_stop(1, "2027-10-01", 1), _stop(2, "2027-10-02", 1, nights=2))
        p["route_anchor"] = "38.9,-77.3"
        p["stops"][1]["via"] = [{"name": "Pass", "location": "38.55,-110.05"},
                                {"name": "Museum", "location": "38.56,-110.06", "stop": True, "minutes": 60}]
        p["stops"][1]["outings"] = [{"date": "2027-10-03", "miles": 9, "drive_hours": .3,
                                     # stored as the server saves places (5 decimals)
                                     "places": [{"name": "Arch", "location": "38.62000,-110.15000", "stop": True}]}]
        with open(self.path, "w") as f:
            json.dump(p, f)

    def tearDown(self):
        import shutil
        shutil.rmtree(os.path.join(A.TRIP_PLANS_DIR, ".history"), ignore_errors=True)

    def test_nothing_to_do_before_a_swap(self):
        j = _client("uploader").get("/api/plans/reroute-plan/reroute").get_json()
        self.assertEqual((j["legs"], j["outings"]), ([], []))
        self.assertTrue(j["version"])

    def test_swap_lists_the_drives_in_and_out_and_the_outing(self):
        c = _client("uploader")
        self.assertEqual(c.post("/api/plans/reroute-plan/stops/1/campground",
                                json={"campground_id": 2}).status_code, 200)
        r = c.get("/api/plans/reroute-plan/reroute")
        self.assertEqual(r.status_code, 200)
        j = r.get_json()
        legs = {l["leg"]: l for l in j["legs"]}
        self.assertEqual(sorted(legs), [1, 2])                 # into night 1, and home
        self.assertEqual(legs[1]["points"], [[38.5, -110.0], [38.55, -110.05], [38.56, -110.06], [38.6, -110.1]])
        self.assertEqual(legs[1]["via"], [
            {"name": "Pass", "location": "38.55000,-110.05000"},
            {"name": "Museum", "location": "38.56000,-110.06000", "stop": True, "minutes": 60, "note": "", "url": ""}])
        self.assertEqual(legs[2]["points"], [[38.6, -110.1], [38.9, -77.3]])   # home leg ends at the anchor
        self.assertEqual(j["outings"], [{"stop": 1, "date": "2027-10-03",
                                         "places": [{"name": "Arch", "location": "38.62000,-110.15000",
                                                     "stop": True, "minutes": None, "note": "", "url": ""}],
                                         "points": [[38.6, -110.1], [38.62, -110.15], [38.6, -110.1]]}])
        self.assertNotIn(str(self.HOME[0]), r.get_data(as_text=True))
        # Sending each back with figures clears the flags: one Undo still takes the swap back.
        v = j["version"]
        for l in j["legs"]:
            v = c.put(f"/api/plans/reroute-plan/legs/{l['leg']}",
                      json={"via": l["via"], "miles": 50, "drive_hours": 1, "route": "I-70", "version": v}).get_json()["version"]
        for o in j["outings"]:
            r = c.put(f"/api/plans/reroute-plan/stops/{o['stop']}/outings/{o['date']}",
                      json={"places": o["places"], "miles": 8, "drive_hours": .2, "version": v})
            self.assertEqual(r.status_code, 200, r.data)
        j = c.get("/api/plans/reroute-plan/reroute").get_json()
        self.assertEqual((j["legs"], j["outings"]), ([], []))
        self.assertEqual(c.post("/api/plans/reroute-plan/undo", json={}).status_code, 200)
        with open(self.path) as f:
            self.assertEqual(json.load(f)["stops"][1]["campground_id"], 1)

    def test_without_home_the_home_legs_are_left_to_the_plan_page(self):
        os.remove(A.HOME_FILE)
        c = _client("uploader")
        c.post("/api/plans/reroute-plan/stops/0/campground", json={"campground_id": 2})
        legs = [l["leg"] for l in c.get("/api/plans/reroute-plan/reroute").get_json()["legs"]]
        self.assertEqual(legs, [1])                            # leg 0 starts at home: skipped

    def test_only_contributors(self):
        share = A.app.test_client()
        share.get("/s/" + TOKEN)
        for label, c in (("viewer", _client("viewer")), ("camper", _client("camper")), ("share link", share)):
            with self.subTest(who=label):
                self.assertEqual(c.get("/api/plans/reroute-plan/reroute").status_code, 403)
        self.assertEqual(_client("uploader").get("/api/plans/missing/reroute").status_code, 404)

    def test_the_map_finishes_the_swap_itself(self):
        html = _client("admin").get("/campgrounds/map?plan=reroute-plan").get_data(as_text=True)
        self.assertIn("/reroute`", html)
        self.assertIn("planOsrmRoute", html)
        self.assertNotIn("location.href = `/plans/", html)


if __name__ == "__main__":
    unittest.main()


class TestPlansMadeOnThePage(unittest.TestCase):
    """New plans, nights added/removed/resized, re-dating (AWH 2026-12-08)."""

    CG = {"id": 5, "name": "Lake Camp", "state": "VA", "location": "38.0,-78.5",
          "facilities": {"dump": True, "potable_water": True}}

    def camping(self):
        p = trip_plans.new_plan("Long weekend", "2027-05-28", {"route_anchor": "38.9,-77.3",
                                                               "start": {"from": "home"}}, today=TODAY)
        p["end"]["via"] = [{"name": "Front Royal", "location": "38.92,-78.19"}]
        return p

    def test_new_plan_and_slug(self):
        p = self.camping()
        self.assertEqual((p["depart"], p["return"], p["end"]["date"], p["end"]["day"]),
                         ("2027-05-28", "2027-05-28", "2027-05-28", 1))
        self.assertEqual(p["route_anchor"], "38.9,-77.3")
        self.assertEqual(p["stops"], [])
        self.assertEqual(trip_plans.new_slug("Long Weekend!", "2027-05-28", {"2027-long-weekend"}),
                         "2027-long-weekend-2")
        for title, d in (("", "2027-05-28"), ("X", "someday")):
            with self.subTest(title=title, d=d), self.assertRaises(trip_plans.PlanEditError):
                trip_plans.new_plan(title, d)

    def test_add_nights_redates_and_keeps_the_home_waypoints(self):
        p = self.camping()
        trip_plans.add_stop(p, None, self.CG, {}, today=TODAY)
        trip_plans.add_stop(p, None, dict(self.CG, id=6, name="River Camp"), {}, today=TODAY)
        trip_plans.set_stop_nights(p, 0, 2, today=TODAY)
        self.assertEqual([(s["name"], s["date"], s["day"], s["nights"]) for s in p["stops"]],
                         [("Lake Camp", "2027-05-28", 1, 2), ("River Camp", "2027-05-30", 3, 1)])
        self.assertEqual((p["end"]["date"], p["end"]["day"], p["return"]), ("2027-05-31", 4, "2027-05-31"))
        self.assertEqual(p["end"]["via"][0]["name"], "Front Royal")     # the drive home keeps its roads
        self.assertTrue(p["end"]["needs_route"] and p["stops"][1]["needs_route"])
        self.assertEqual((p["stops"][0]["dump"], p["stops"][0]["potable_water"]), (True, True))
        # Inserted first: everything after moves a day.
        trip_plans.add_stop(p, 0, dict(self.CG, id=7, name="First Camp"), {}, today=TODAY)
        self.assertEqual([s["date"] for s in p["stops"]], ["2027-05-28", "2027-05-29", "2027-05-31"])

    def test_remove_merges_the_drives_and_moves_outings_with_their_night(self):
        p = self.camping()
        for cid in (5, 6, 7):
            trip_plans.add_stop(p, None, dict(self.CG, id=cid), {}, today=TODAY)
        p["stops"][1]["via"] = [{"name": "A", "location": "38.1,-78.6"}]
        p["stops"][2]["via"] = [{"name": "B", "location": "38.2,-78.7"}]
        trip_plans.set_stop_nights(p, 2, 3, today=TODAY)
        trip_plans.set_outing(p, 2, "2027-05-31", [{"name": "Falls", "location": "38.3,-78.8"}], today=TODAY)
        trip_plans.remove_stop(p, 1, today=TODAY)
        self.assertEqual([v["name"] for v in p["stops"][1]["via"]], ["A", "B"])  # both drives' roads, in order
        self.assertTrue(p["stops"][1]["needs_route"])
        self.assertEqual(p["stops"][1]["date"], "2027-05-29")
        self.assertEqual(p["stops"][1]["outings"][0]["date"], "2027-05-30")       # same day of the stay
        self.assertEqual(trip_plans.check_plan(p, {}, {}, today=TODAY)["stops"][1]["outing_days"][0]["places"][0]["name"],
                         "Falls")

    def test_moving_a_reserved_night_warns(self):
        p = self.camping()
        for cid in (5, 6):
            trip_plans.add_stop(p, None, dict(self.CG, id=cid), {}, today=TODAY)
        trip_plans.set_stop_booking(p, 1, reserved=True)
        trip_plans.set_stop_nights(p, 0, 2, today=TODAY)
        self.assertEqual(p["stops"][1]["reserved_moved"], {"date": "2027-05-29", "nights": 1})
        by_id = {5: dict(self.CG), 6: dict(self.CG, id=6)}
        f = trip_plans.check_plan(p, by_id, {}, today=TODAY)["stops"][1]["findings"]
        self.assertTrue(any(x["level"] == "warn" and "Reserved for 1 night from 2027-05-29" in x["text"] for x in f), f)
        trip_plans.set_stop_booking(p, 1, reserved=True)                         # ticked again: answered
        self.assertNotIn("reserved_moved", p["stops"][1])
        trip_plans.set_plan_meta(p, depart="2027-06-04", today=TODAY)
        self.assertEqual((p["stops"][0]["date"], p["return"]), ("2027-06-04", "2027-06-07"))
        self.assertIn("reserved_moved", p["stops"][1])

    def test_bad_nights_and_positions(self):
        p = self.camping()
        trip_plans.add_stop(p, None, self.CG, {}, today=TODAY)
        for n in (0, 31, "2", True):
            with self.subTest(n=n), self.assertRaises(trip_plans.PlanEditError):
                trip_plans.set_stop_nights(p, 0, n, today=TODAY)
        for pos, entry in ((5, self.CG), (0, dict(self.CG, kind="family")), (0, {"id": 9, "name": "X"})):
            with self.subTest(pos=pos), self.assertRaises(trip_plans.PlanEditError):
                trip_plans.add_stop(p, pos, entry, {}, today=TODAY)
        with self.assertRaises(trip_plans.PlanEditError):
            trip_plans.remove_stop(p, 3, today=TODAY)


class TestPlansMadeOnThePageApi(unittest.TestCase):

    def setUp(self):
        self._orig = A._locations_by_id
        A._locations_by_id = lambda: {5: dict(TestPlansMadeOnThePage.CG)}
        self.addCleanup(lambda: setattr(A, "_locations_by_id", self._orig))

    def test_day_trip_and_camping_trip_end_to_end(self):
        self.assertEqual(_client("viewer").post("/api/plans", json={"title": "X", "depart": "2027-05-28"}).status_code, 403)
        self.assertEqual(_client("camper").post("/api/plans", json={"title": "X", "depart": "2027-05-28"}).status_code, 403)
        c = _client("uploader")
        self.assertEqual(c.post("/api/plans", json={"title": "", "depart": "2027-05-28"}).status_code, 400)
        r = c.post("/api/plans", json={"title": "Skyline Drive", "depart": "2027-05-28"})
        self.assertEqual(r.status_code, 201, r.data)
        slug = r.get_json()["slug"]
        self.assertEqual(slug, "2027-skyline-drive")
        page = c.get(f"/plans/{slug}")
        self.assertEqual(page.status_code, 200)
        self.assertIn(b"Day trip: from home and back", page.data)
        # A day trip: places on the one drive, from home and back.
        r = c.put(f"/api/plans/{slug}/legs/0", json={"via": [
            {"name": "Overlook", "location": "38.6,-78.3", "stop": True, "minutes": 60}],
            "miles": 150, "drive_hours": 3.0, "route": "US-211"})
        self.assertEqual(r.status_code, 200, r.data)
        self.assertIn(b"with 1 h at stops", c.get(f"/plans/{slug}").data)
        # Not without an anchor: the test plans have none, so the car gets no legs here;
        # with one it gets the loop from the anchor.
        p = json.load(open(os.path.join(A.TRIP_PLANS_DIR, slug + ".json")))
        p["route_anchor"] = "38.9,-77.3"
        json.dump(p, open(os.path.join(A.TRIP_PLANS_DIR, slug + ".json"), "w"))
        legs = [l for pl in A._car_plans() if pl["slug"] == slug for l in pl["legs"]]
        self.assertEqual([(l["from"], l["to"], l["stops"][0]["name"]) for l in legs],
                         [([38.9, -77.3], [38.9, -77.3], "Overlook")])
        # Now make it a camping trip.
        cands = c.get(f"/api/plans/{slug}/candidates?after=0&q=lake").get_json()
        self.assertEqual([x["id"] for x in cands], [5])
        self.assertEqual(c.post(f"/api/plans/{slug}/stops", json={"campground_id": 5}).status_code, 200)
        self.assertEqual(c.put(f"/api/plans/{slug}/stops/0/nights", json={"nights": 2}).status_code, 200)
        p = json.load(open(os.path.join(A.TRIP_PLANS_DIR, slug + ".json")))
        self.assertEqual((p["stops"][0]["date"], p["end"]["date"], p["return"]), ("2027-05-28", "2027-05-30", "2027-05-30"))
        self.assertEqual(p["end"]["via"][0]["name"], "Overlook")                 # now on the drive home
        self.assertEqual(c.put(f"/api/plans/{slug}", json={"title": "Skyline weekend"}).status_code, 200)
        self.assertIn(b"Skyline weekend", c.get("/plans").data)
        self.assertEqual(c.delete(f"/api/plans/{slug}/stops/0", json={}).status_code, 200)
        self.assertEqual(json.load(open(os.path.join(A.TRIP_PLANS_DIR, slug + ".json")))["stops"], [])
        self.assertEqual(c.delete(f"/api/plans/{slug}", json={}).status_code, 200)
        self.assertEqual(c.get(f"/plans/{slug}").status_code, 404)
        kept = os.listdir(os.path.join(A.TRIP_PLANS_DIR, ".deleted"))
        self.assertTrue(any(n.startswith(slug + ".") for n in kept))


class TestVariations(unittest.TestCase):
    """A trip planned more than one way (AWH 2026-12-18): each variation is a
    plan file of its own, tied to the others by the shared `trip` key."""

    def test_key_label_and_title(self):
        self.assertEqual(TP.trip_key("2027-moab", {}), "2027-moab")
        self.assertEqual(TP.trip_key("2027-moab-north", {"trip": "2027-moab"}), "2027-moab")
        self.assertEqual(TP.trip_key("x", {"trip": "../evil"}), "x")          # a bad key is ignored
        self.assertEqual(TP.variant_label("2027-moab", {}), "Original")
        self.assertEqual(TP.variant_label("2027-moab-n", {"trip": "2027-moab", "variant": "North"}), "North")
        self.assertEqual(TP.display_title({"title": "Moab", "variant": "North"}), "Moab — North")
        self.assertEqual(TP.display_title({"title": "Moab"}), "Moab")

    def test_new_variation_copies_everything_and_groups(self):
        base = _plan(_stop(1, "2027-10-01", 5))
        base["stops"][0]["reserved"] = True
        copy = TP.new_variation(base, "2027-moab", "Via Arches", [("2027-moab", base)],
                                today=date(2026, 12, 18))
        self.assertEqual((copy["trip"], copy["variant"], copy["created"]), ("2027-moab", "Via Arches", "2026-12-18"))
        self.assertTrue(copy["stops"][0]["reserved"])
        copy["stops"][0]["name"] = "changed"
        self.assertNotEqual(base["stops"][0].get("name"), "changed")        # a deep copy
        self.assertNotIn("trip", base)                                        # the original is untouched
        with self.assertRaises(TP.PlanEditError):
            TP.new_variation(base, "2027-moab", "  ", [])
        with self.assertRaises(TP.PlanEditError):
            TP.new_variation(base, "2027-moab", "original", [("2027-moab", base)])
        # A variation of a variation joins the same trip.
        again = TP.new_variation(copy, "2027-moab-via-arches", "Short", [])
        self.assertEqual(again["trip"], "2027-moab")
        self.assertEqual(TP.variation_slug("2027-moab", "Via Arches!", {"2027-moab-via-arches"}),
                         "2027-moab-via-arches-2")
        groups = TP.group_plans([("other", {"depart": "2027-11-01"}),
                                 ("2027-moab-via-arches", dict(copy, created="2026-12-18")),
                                 ("2027-moab", base)])
        self.assertEqual([(k, [s for s, _ in m]) for k, m in groups],
                         [("other", ["other"]), ("2027-moab", ["2027-moab", "2027-moab-via-arches"])])

    def test_car_choice(self):
        a, b, other = ({"created": "1"}, {"trip": "t", "variant": "B", "created": "2"}, {})
        groups = [("t", a), ("t-b", b), ("o", other)]
        self.assertEqual(TP.car_choice(TP.group_plans(groups)[0][1]), "t")       # the first plan by default
        self.assertEqual([s for s, _ in TP.car_plans(groups)], ["t", "o"])
        b["car"] = True
        self.assertEqual([s for s, _ in TP.car_plans(groups)], ["t-b", "o"])
        self.assertNotIn("car", TP.new_variation(b, "t-b", "C", groups))         # a copy never takes it

    def test_car_api(self):
        c = _client("uploader")
        slug = c.post("/api/plans", json={"title": "Car pick", "depart": "2027-06-01"}).get_json()["slug"]
        self.addCleanup(lambda: [os.remove(os.path.join(A.TRIP_PLANS_DIR, n))
                                 for n in os.listdir(A.TRIP_PLANS_DIR) if n.startswith(slug)])
        v = c.post(f"/api/plans/{slug}/variations", json={"name": "Long"}).get_json()["slug"]
        mine = lambda: sorted(p["slug"] for p in A._car_plans() if p["slug"].startswith(slug))
        self.assertEqual(mine(), [slug])
        self.assertIn(b'id="car-btn"', c.get(f"/plans/{v}").data)
        self.assertNotIn(b'id="car-btn"', c.get(f"/plans/{slug}").data)
        self.assertEqual(_client("viewer").put(f"/api/plans/{v}/car", json={}).status_code, 403)
        self.assertEqual(c.put(f"/api/plans/{v}/car", json={}).status_code, 200)
        self.assertEqual(mine(), [v])
        self.assertIn("in the car", c.get("/plans").data.decode())
        self.assertEqual(c.put(f"/api/plans/{slug}/car", json={}).status_code, 200)
        self.assertEqual(mine(), [slug])
        with open(os.path.join(A.TRIP_PLANS_DIR, v + ".json")) as f:
            self.assertNotIn("car", json.load(f))                                 # only one carries it

    def test_variant_label_rename(self):
        p = {"stops": [], "variant": "A"}
        TP.set_plan_meta(p, variant="B", sibling_labels=["Original"])
        self.assertEqual(p["variant"], "B")
        with self.assertRaises(TP.PlanEditError):
            TP.set_plan_meta(p, variant="original", sibling_labels=["Original"])

    def test_api_end_to_end(self):
        c = _client("uploader")
        slug = c.post("/api/plans", json={"title": "Moab loop", "depart": "2027-04-10"}).get_json()["slug"]
        self.addCleanup(lambda: [os.remove(os.path.join(A.TRIP_PLANS_DIR, n))
                                 for n in os.listdir(A.TRIP_PLANS_DIR) if n.startswith(slug)])
        self.assertEqual(_client("viewer").post(f"/api/plans/{slug}/variations", json={"name": "X"}).status_code, 403)
        self.assertEqual(c.post(f"/api/plans/{slug}/variations", json={"name": ""}).status_code, 400)
        r = c.post(f"/api/plans/{slug}/variations", json={"name": "Via Arches"})
        self.assertEqual(r.status_code, 201, r.data)
        v = r.get_json()["slug"]
        self.assertEqual(v, f"{slug}-via-arches")
        self.assertEqual(c.post(f"/api/plans/{v}/variations", json={"name": "via arches"}).status_code, 400)
        stored = json.load(open(os.path.join(A.TRIP_PLANS_DIR, v + ".json")))
        self.assertEqual((stored["trip"], stored["variant"]), (slug, "Via Arches"))
        # Each variation's page lists the trip's variations; the list groups them.
        page = c.get(f"/plans/{v}").data.decode()
        self.assertIn('class="plan-variants"', page)
        self.assertIn(f'href="/plans/{slug}"', page)
        self.assertIn("Original", page)
        listing = c.get("/plans").data.decode()
        self.assertIn("2 variations", listing)
        self.assertEqual(listing.count("Moab loop"), 1)
        # Edits stay with the variation they were made on.
        self.assertEqual(c.put(f"/api/plans/{v}", json={"depart": "2027-05-01"}).status_code, 200)
        self.assertEqual(json.load(open(os.path.join(A.TRIP_PLANS_DIR, slug + ".json")))["depart"], "2027-04-10")
        # Renaming the label: never to one the trip already has.
        self.assertEqual(c.put(f"/api/plans/{v}", json={"variant": "Original"}).status_code, 400)
        self.assertEqual(c.put(f"/api/plans/{v}", json={"variant": "Arches + Canyonlands"}).status_code, 200)
        self.assertIn("Moab loop — Arches + Canyonlands", A._plan_map_overlay(v)["title"])
        # Deleting one variation sends the page to another of the trip's.
        r = c.delete(f"/api/plans/{slug}", json={})
        self.assertEqual(r.get_json()["next"], f"/plans/{v}")
        self.assertEqual(c.delete(f"/api/plans/{v}", json={}).get_json()["next"], "/plans")
        self.assertNotIn("Moab loop", c.get("/plans").data.decode())


class TestPlanShareLink(unittest.TestCase):
    """A share link that shows one trip plan on the campground map (AWH 2026-12-08):
    the role's default-deny lock, but with home and family markers and the plan."""

    FAKE_HOME = [10.5, 20.5]                       # made up: never real coordinates
    FAKE_FAMILY = [{"id": 1, "label": "Aunt Test", "lat": 11.0, "lng": 21.0, "state": "ZZ"}]

    def setUp(self):
        saved = (A._map_config, A._locations_by_id)
        A._map_config = lambda: (list(self.FAKE_HOME), list(self.FAKE_FAMILY))
        A._locations_by_id = lambda: dict(TestEditApi.ENTRIES)
        self.addCleanup(lambda: (setattr(A, "_map_config", saved[0]), setattr(A, "_locations_by_id", saved[1])))
        path = os.path.join(A.TRIP_PLANS_DIR, "shared-plan.json")
        p = _plan(_stop(1, "2027-10-01", 1))
        p["title"] = "Fall Loop"
        p["stops"][0]["user_note"] = "Gate code 4471"
        with open(path, "w") as f:
            json.dump(p, f)
        self.addCleanup(lambda: os.path.exists(path) and os.remove(path))
        with open(A.SHARE_TOKENS_FILE) as f:
            self._tokens = f.read()
        self.addCleanup(self._restore_tokens)

    def _restore_tokens(self):
        with open(A.SHARE_TOKENS_FILE, "w") as f:
            f.write(self._tokens)

    def make_link(self):
        r = _client("admin").post("/api/share-links", json={"label": "Cousins", "plan": "shared-plan",
                                                            "campgrounds_only": False, "trips_only": True})
        self.assertEqual(r.status_code, 200, r.data)
        return r.get_json()

    def test_only_admins_make_one_and_only_for_a_real_plan(self):
        self.assertEqual(_client("uploader").post("/api/share-links", json={"plan": "shared-plan"}).status_code, 403)
        r = _client("admin").post("/api/share-links", json={"plan": "nope"})
        self.assertEqual(r.status_code, 400)
        link = self.make_link()
        self.assertEqual((link["plan"], link["trips_only"], link["campgrounds_only"], link["next"]),
                         ("shared-plan", False, False, "/campgrounds/map"))
        rows = _client("admin").get("/api/share-links").get_json()
        self.assertIn("Fall Loop", [x["plan_title"] for x in rows])
        # Its access is fixed: no flipping it into a full-access link.
        r = _client("admin").put("/api/share-links/" + link["token"], json={"campgrounds_only": False})
        self.assertEqual(r.status_code, 400)

    def test_the_guest_sees_the_plan_home_and_family_and_nothing_else(self):
        token = self.make_link()["token"]
        g = A.app.test_client()
        r = g.get("/s/" + token)
        self.assertEqual(r.status_code, 302)
        page = g.get("/campgrounds/map")
        self.assertEqual(page.status_code, 200)
        html = page.get_data(as_text=True)
        self.assertIn("const PLAN_SHARE = true;", html)
        self.assertIn('"slug": "shared-plan"', html)
        self.assertIn("Aunt Test", html)                                    # family markers
        self.assertIn("10.5", html)                                         # home
        self.assertIn("<h1><a href=\"/campgrounds/map\">Fall Loop</a></h1>", html)
        self.assertNotIn("Gate code 4471", html)                            # the user's own notes stay private
        self.assertNotIn('src="/static/plan-route-edit.js', html)                     # a guest can't edit the route
        self.assertIn('"edit": null', html)
        import re
        markup = re.sub(r"<script.*?</script>", "", html, flags=re.S)
        self.assertNotIn('href="/plans', markup)                            # no way to the plan pages
        self.assertIn("if (!PLAN_SHARE) window.cgPlanPopupExtra", html)     # and no editing from the map
        # Every other page sends the guest back to the map; every API refuses.
        for url in ("/", "/plans", "/plans/shared-plan", "/trips/1", "/campgrounds/availability"):
            with self.subTest(url=url):
                r = g.get(url)
                self.assertEqual(r.status_code, 302)
                self.assertIn("/campgrounds/map", r.headers["Location"])
        self.assertEqual(g.post("/api/plans/shared-plan/stops", json={"campground_id": 2}).status_code, 403)
        self.assertEqual(g.get("/api/plans/shared-plan/candidates?stop=0").status_code, 403)
        # An ordinary campgrounds-only guest still gets neither home nor family.
        with open(A.SHARE_TOKENS_FILE) as f:
            links = json.load(f)
        links["cgonlytoken00000000000000000000"] = {"label": "x", "next": "/campgrounds/map",
                                                    "campgrounds_only": True}
        with open(A.SHARE_TOKENS_FILE, "w") as f:
            json.dump(links, f)
        h = A.app.test_client()
        h.get("/s/cgonlytoken00000000000000000000")
        other = h.get("/campgrounds/map").get_data(as_text=True)
        self.assertNotIn("Aunt Test", other)
        self.assertIn("const PLAN_SHARE = false;", other)
        self.assertNotEqual(page.headers["ETag"], h.get("/campgrounds/map").headers["ETag"])

    def test_revoking_ends_it(self):
        token = self.make_link()["token"]
        g = A.app.test_client()
        g.get("/s/" + token)
        self.assertEqual(_client("admin").delete("/api/share-links/" + token).status_code, 200)
        self.assertEqual(g.get("/campgrounds/map").status_code, 302)        # back to the login page


class TestLegSummaries(unittest.TestCase):
    """Each driving day's figures, for the route's tooltips (AWH 2026-12-08)."""

    def test_one_per_leg_with_ekko_hours(self):
        p = _plan(_stop(1, "2027-10-01", 1), _stop(2, "2027-10-02", 1))
        p["stops"][0].update(miles=300, drive_hours=5.0)
        p["stops"][1].update(miles=200, drive_hours=3.0,
                             via=[{"name": "Museum", "location": "38.5,-110.0", "stop": True, "minutes": 90}])
        p["end"].update(miles=400, drive_hours=6.0, route="I-70 E")
        checked = trip_plans.check_plan(p, dict(TestEditApi.ENTRIES), {})
        legs = trip_plans.leg_summaries(p, checked)
        self.assertEqual(len(legs), 3)
        self.assertEqual((legs[0]["from"], legs[0]["miles"], legs[0]["wheel"]), ("Home", 300, trip_plans.wheel_hours(5.0)))
        self.assertEqual(legs[1]["stopMin"], 90)
        self.assertEqual(legs[1]["door"], trip_plans.door_to_door_hours(3.0, 90))
        self.assertEqual((legs[2]["to"], legs[2]["route"]), ("Home", "I-70 E"))
        self.assertTrue(legs[0]["title"].startswith("Day 1"))

    def test_a_day_trip_has_just_the_drive(self):
        p = _plan()
        p["end"].update(miles=120, drive_hours=2.0)
        legs = trip_plans.leg_summaries(p, trip_plans.check_plan(p, {}, {}))
        self.assertEqual([(x["from"], x["to"], x["miles"]) for x in legs], [("Home", "Home", 120)])


class TestQuickReverseGeocode(unittest.TestCase):
    """A waypoint clicked on a highway is named from one geocoder call: the
    POI fallbacks pause a second each and can take 10 s+ (AWH 2026-12-08)."""

    def test_quick_skips_the_fallbacks(self):
        import io, urllib.request
        body = json.dumps({"class": "highway", "type": "motorway", "name": "Interstate 40",
                           "namedetails": {"name": "Interstate 40"},
                           "address": {"town": "Testville", "ISO3166-2-lvl4": "US-ZZ"}}).encode()
        calls = []
        saved = (urllib.request.urlopen, A._nominatim_nearest_poi, A._overpass_nearest_named_poi)
        urllib.request.urlopen = lambda req, timeout=None: io.BytesIO(body)
        A._nominatim_nearest_poi = lambda *a: calls.append("poi")
        A._overpass_nearest_named_poi = lambda *a: calls.append("overpass")
        try:
            r = _client("admin").get("/api/reverse-geocode?lat=35.1&lng=-110.1&quick=1").get_json()
        finally:
            urllib.request.urlopen, A._nominatim_nearest_poi, A._overpass_nearest_named_poi = saved
        self.assertEqual((r["name"], r["locale"], r["state"]), ("Interstate 40", "Testville", "ZZ"))
        self.assertEqual(calls, [])


class TestGeocodeNearTheMap(unittest.TestCase):
    """The plan page's place search looks where the map is before looking
    worldwide: a store name typed near home matched stores states away."""

    def _run(self, answers, qs):
        import io, urllib.request
        urls, saved = [], urllib.request.urlopen
        def fake(req, timeout=None):
            urls.append(req.full_url)
            return io.BytesIO(json.dumps(answers[len(urls) - 1]).encode())
        urllib.request.urlopen = fake
        try:
            r = _client("admin").get("/api/geocode?q=Corner+Market" + qs)
        finally:
            urllib.request.urlopen = saved
        return r.get_json(), urls

    def test_searches_the_map_area_first(self):
        near = [{"display_name": "Corner Market, Testville", "lat": "35.1", "lon": "-110.1"}]
        rows, urls = self._run([near], "&near=-111,34.5,-109.5,36")
        self.assertEqual(len(urls), 1)
        self.assertIn("bounded=1", urls[0])
        self.assertIn("viewbox=-111.00000,34.50000,-109.50000,36.00000", urls[0])
        self.assertEqual(rows[0]["name"], "Corner Market, Testville")

    def test_widens_to_everywhere_when_the_area_has_nothing(self):
        far = [{"display_name": "Corner Market, Elsewhere", "lat": "40", "lon": "-90"}]
        rows, urls = self._run([[], far], "&near=-111,34.5,-109.5,36")
        self.assertEqual(len(urls), 2)
        self.assertNotIn("viewbox", urls[1])
        self.assertEqual(rows[0]["name"], "Corner Market, Elsewhere")

    def test_no_or_bad_area_is_one_worldwide_search(self):
        for qs in ("", "&near=1,2,3", "&near=10,0,5,1", "&near=a,b,c,d"):
            _, urls = self._run([[]], qs)
            self.assertEqual(len(urls), 1, qs)
            self.assertNotIn("viewbox", urls[0], qs)
