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
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import trip_plans  # noqa: E402
import ekko_trips_app as A  # noqa: E402
from werkzeug.security import generate_password_hash  # noqa: E402


def _stop(day, d, cg_id, nights=1, dump=True, water=True, miles=200, hours=4.0):
    return {"day": day, "date": d, "campground_id": cg_id, "name": f"Camp {cg_id}",
            "state": "UT", "location": "38.5,-110.0", "nights": nights,
            "miles": miles, "drive_hours": hours, "dump": dump, "potable_water": water}


def _plan(*stops):
    return {"title": "Test", "constraints": {"max_miles_per_day": 300,
                                             "max_drive_hours_per_day": 6},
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
        out = self.check(_plan(_stop(1, "2027-10-01", 1, miles=310, hours=6.5)), [e])
        texts = [t for _, t in _levels(out["stops"][0])]
        self.assertEqual(len(texts), 2)
        self.assertTrue(all("daily limit" in t for t in texts))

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

    def test_not_on_the_campgrounds_only_allowlist(self):
        self.assertFalse({"plans_list", "plan_detail"} & A.CAMPGROUNDS_ONLY_ENDPOINTS)


if __name__ == "__main__":
    unittest.main()
