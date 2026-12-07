"""Car app data (Android Auto companion, AWH 2026-12-07).

Pinned here: `/api/car/data` answers only to an admin-issued per-phone key,
revalidates by ETag, never carries the home address or family locations, and
routes a plan's home legs from its public `route_anchor` (no anchor, no home
legs). The key API is admin-only.

Keys, accounts, plans and the home file are temporary; the campground and
roadside databases are the real ones (read only).

    python -m unittest tests.test_car_data -v
"""

import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import ekko_trips_app as A  # noqa: E402
from werkzeug.security import generate_password_hash  # noqa: E402

HOME = (38.123456, -77.654321)      # a made-up home that must never leak
ANCHOR = "38.9586,-77.3570"
_SAVED = {}


def _plan(anchor):
    p = {"title": "Car test", "depart": "2027-10-01", "return": "2027-10-04",
         "stops": [{"day": 1, "date": "2027-10-01", "campground_id": 999999999,
                    "name": "Camp A", "location": "35.0,-79.0", "nights": 2,
                    "via": [{"name": "v", "location": "36.0,-78.0"}]},
                   {"day": 3, "date": "2027-10-03", "campground_id": 999999998,
                    "name": "Camp B", "location": "33.0,-81.0", "nights": 1}],
         "end": {"date": "2027-10-04", "via": ["34.0,-80.0"]}}
    if anchor:
        p["route_anchor"] = anchor
    return p


def setUpModule():
    tmp = tempfile.mkdtemp()
    for name in ("USERS_FILE", "SHARE_TOKENS_FILE", "ACCESS_LOG_FILE",
                 "CAMPGROUND_VIEWS_FILE", "TRIP_PLANS_DIR", "DEVICE_KEYS_FILE", "HOME_FILE"):
        _SAVED[name] = getattr(A, name)
        setattr(A, name, os.path.join(tmp, name.lower()))
    os.makedirs(A.TRIP_PLANS_DIR)
    for slug, anchor in (("anchored", ANCHOR), ("bare", None)):
        with open(os.path.join(A.TRIP_PLANS_DIR, slug + ".json"), "w") as f:
            json.dump(_plan(anchor), f)
    with open(A.HOME_FILE, "w") as f:
        json.dump({"home_lat": HOME[0], "home_long": HOME[1], "home_altitude_meters": 100}, f)
    with open(A.DEVICE_KEYS_FILE, "w") as f:
        json.dump({"goodkey": {"label": "phone", "created": "2026-12-07T00:00:00"}}, f)
    h = generate_password_hash("x")
    with open(A.USERS_FILE, "w") as f:
        json.dump({"admin": {"password_hash": h, "is_admin": True},
                   "viewer": {"password_hash": h}}, f)


def tearDownModule():
    for name, value in _SAVED.items():
        setattr(A, name, value)


def _client(user=None):
    c = A.app.test_client()
    if user:
        with c.session_transaction() as sess:
            sess["_user_id"] = user
            sess["_fresh"] = True
    return c


def _get(key, **kw):
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    headers.update(kw.pop("headers", {}))
    return _client().get("/api/car/data", headers=headers, **kw)


class TestCarData(unittest.TestCase):

    def test_refused_without_a_valid_key(self):
        for key in (None, "", "wrong"):
            with self.subTest(key=key):
                r = _get(key)
                self.assertEqual(r.status_code, 401)
                self.assertNotIn(b"campgrounds", r.data)

    def test_payload_and_etag(self):
        r = _get("goodkey")
        self.assertEqual(r.status_code, 200)
        d = r.get_json()
        self.assertGreater(len(d["campgrounds"]), 1000)
        self.assertGreater(len(d["roadside"]), 10)
        c = d["campgrounds"][0]
        self.assertIn("lat", c)
        for field in ("location", "climate", "visit_count", "kind"):
            self.assertNotIn(field, c)
        again = _get("goodkey", headers={"If-None-Match": r.headers["ETag"]})
        self.assertEqual(again.status_code, 304)
        with open(A.DEVICE_KEYS_FILE) as f:
            self.assertTrue(json.load(f)["goodkey"]["last_used"].startswith("20"))

    def test_one_way_stops_carry_their_direction(self):
        stops = _get("goodkey").get_json()["roadside"]
        one_way = [s for s in stops if s.get("direction")]
        self.assertGreater(len(one_way), 50)
        for s in one_way:
            self.assertIn(s["direction"], ("N", "S", "E", "W"))
            self.assertTrue(isinstance(s["bearing"], int) and 0 <= s["bearing"] < 360, s["name"])
        # a park reachable from either way carries no direction
        self.assertTrue(any(s.get("direction") is None for s in stops))

    def test_no_home_or_family(self):
        body = _get("goodkey").get_data(as_text=True)
        self.assertNotIn(str(HOME[0]), body)
        self.assertNotIn(str(HOME[1]), body)
        family = [str(e.get("name")) for e in A._load_json(A.FAMILY_JSON)] if os.path.exists(A.FAMILY_JSON) else []
        names = {c["name"] for c in _get("goodkey").get_json()["campgrounds"]}
        self.assertFalse(names & set(n for n in family if n))

    def test_plan_legs_start_and_end_at_the_anchor(self):
        plans = {p["slug"]: p for p in _get("goodkey").get_json()["plans"]}
        legs = plans["anchored"]["legs"]
        self.assertEqual([l["name"] for l in legs], ["Camp A", "Camp B", "Home"])
        self.assertEqual(legs[0]["from"], [38.9586, -77.357])
        self.assertEqual(legs[0]["via"], [[36.0, -78.0]])
        self.assertEqual(legs[1]["from"], [35.0, -79.0])
        self.assertEqual(legs[2]["to"], [38.9586, -77.357])
        self.assertEqual(legs[2]["via"], [[34.0, -80.0]])
        bare = plans["bare"]["legs"]
        self.assertEqual([l["name"] for l in bare], ["Camp A", "Camp B"])
        self.assertIsNone(bare[0]["from"])


class TestDeviceKeyApi(unittest.TestCase):

    def test_admin_only(self):
        for who in (None, "viewer"):
            with self.subTest(who=who):
                c = _client(who)
                self.assertNotEqual(c.get("/api/device-keys").status_code, 200)
                self.assertNotEqual(c.post("/api/device-keys", json={"label": "x"}).status_code, 200)

    def test_create_use_revoke(self):
        c = _client("admin")
        key = c.post("/api/device-keys", json={"label": "new phone"}).get_json()["key"]
        self.assertIn("new phone", [k["label"] for k in c.get("/api/device-keys").get_json()])
        self.assertEqual(_get(key).status_code, 200)
        c.delete("/api/device-keys/" + key)
        self.assertEqual(_get(key).status_code, 401)


if __name__ == "__main__":
    unittest.main()


class TestRoadsideDirection(unittest.TestCase):
    """The roadside form's one-way choice (AWH 2026-12-07), on a temporary copy
    of roadside.json: stored only when set, and a measured bearing is dropped
    when the direction or the location changes."""

    def setUp(self):
        self._saved = A.ROADSIDE_JSON
        fd, A.ROADSIDE_JSON = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w") as f:
            json.dump({"stops": [{"id": 1, "name": "Test Rest Area", "latitude": 40.0,
                                  "longitude": -80.0, "direction": "E", "bearing": 95}]}, f)

    def tearDown(self):
        os.remove(A.ROADSIDE_JSON)
        A.ROADSIDE_JSON = self._saved

    def _raw(self):
        with open(A.ROADSIDE_JSON) as f:
            return {s["id"]: s for s in json.load(f)["stops"]}

    def test_create_and_edit(self):
        c = _client("admin")
        r = c.post("/api/roadside", json={"name": "Park", "location": "41.0,-81.0", "direction": ""})
        self.assertEqual(r.status_code, 200)
        self.assertNotIn("direction", self._raw()[r.get_json()["id"]])
        r = c.post("/api/roadside", json={"name": "WB stop", "location": "41.0,-81.0", "direction": "w"})
        self.assertEqual(self._raw()[r.get_json()["id"]]["direction"], "W")
        # an edit that leaves direction and place alone keeps the measured bearing
        c.put("/api/roadside/1", json={"name": "Renamed", "location": "40.0,-80.0", "direction": "E"})
        self.assertEqual(self._raw()[1]["bearing"], 95)
        # moving the stop drops it; so does changing or clearing the direction
        c.put("/api/roadside/1", json={"location": "40.001,-80.0"})
        self.assertNotIn("bearing", self._raw()[1])
        c.put("/api/roadside/1", json={"direction": ""})
        self.assertNotIn("direction", self._raw()[1])
