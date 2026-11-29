"""Hand-entered `added_pings`: stored on the trip record, merged into the track
on read, never written to the track cache, and kept whichever phone a day uses.

    python -m unittest tests.test_added_pings -v
"""

import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import trips
import ekko_trips_app as app_mod

# A generic stretch of I-70 in Kansas; nothing here is anyone's real location.
NOON = 1780000000          # some UTC instant; tz below fixes its local date
TZ = "America/Chicago"


def _p(tst, lat=38.9, lon=-98.0, tid=None, **kw):
    d = {"tst": tst, "lat": lat, "lon": lon, "tz": TZ}
    if tid:
        d["tid"] = tid
    d.update(kw)
    return d


class _TripsFile(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self._saved = (trips._DIR, trips.TRIPS_JSON)
        trips._DIR = self.tmp
        trips.TRIPS_JSON = os.path.join(self.tmp, "trip_data", "trips.json")
        os.makedirs(os.path.join(self.tmp, "trip_data"), exist_ok=True)
        with open(trips.TRIPS_JSON, "w") as f:
            json.dump([{"id": 1, "trip_note": "", "stays": [], "events": []}], f)

    def tearDown(self):
        trips._DIR, trips.TRIPS_JSON = self._saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _record(self):
        with open(trips.TRIPS_JSON) as f:
            return json.load(f)[0]


class TestStorage(_TripsFile):
    def test_merge_by_tst_and_sorted(self):
        trips.set_added_pings(1, [{"tst": 20, "lat": 1, "lon": 2},
                                  {"tst": 10, "lat": 3, "lon": 4}])
        out = trips.set_added_pings(1, [{"tst": 20, "lat": 5, "lon": 6, "x": 1}])
        self.assertEqual(out, [{"tst": 10, "lat": 3.0, "lon": 4.0},
                               {"tst": 20, "lat": 5.0, "lon": 6.0}])
        self.assertEqual(trips.get_added_pings(1), out)

    def test_clear_removes_the_key(self):
        trips.set_added_pings(1, [{"tst": 10, "lat": 1, "lon": 2}])
        self.assertEqual(trips.set_added_pings(1, [], replace=True), [])
        self.assertNotIn("added_pings", self._record())

    def test_malformed_input_changes_nothing(self):
        trips.set_added_pings(1, [{"tst": 10, "lat": 1, "lon": 2}])
        with self.assertRaises(ValueError):
            trips.set_added_pings(1, [{"tst": 11, "lat": 95, "lon": 2}])
        self.assertEqual(len(self._record()["added_pings"]), 1)

    def test_unknown_trip(self):
        self.assertIsNone(trips.set_added_pings(99, []))
        self.assertEqual(trips.get_added_pings(99), [])


class TestMerge(_TripsFile):
    def test_merged_copy_never_mutates_the_cache_list(self):
        trips.set_added_pings(1, [{"tst": NOON + 60, "lat": 38.9, "lon": -98.1}])
        cache = [_p(NOON, tid="alt"), _p(NOON + 120, tid="alt")]
        merged = app_mod._with_added_pings(1, cache)
        self.assertEqual(len(cache), 2)
        self.assertEqual([p["tst"] for p in merged], [NOON, NOON + 60, NOON + 120])
        added = merged[1]
        self.assertTrue(added["added"])
        self.assertEqual(added["tid"], "added")
        self.assertTrue(added.get("tz"))

    def test_list_replaces_pings_spliced_into_the_cache(self):
        trips.set_added_pings(1, [{"tst": NOON + 60, "lat": 38.9, "lon": -98.1}])
        cache = [_p(NOON, tid="alt"), _p(NOON + 60, tid="alt", manual=True)]
        merged = app_mod._with_added_pings(1, cache)
        self.assertEqual([p.get("added", False) for p in merged], [False, True])

    def test_no_added_pings_returns_input(self):
        cache = [_p(NOON, tid="alt")]
        self.assertIs(app_mod._with_added_pings(1, cache), cache)


class TestTidChoice(unittest.TestCase):
    """Added pings survive whichever phone the day uses."""

    def setUp(self):
        self.day = app_mod._local_date_of_ping(_p(NOON))
        self.points = [_p(NOON, tid="primary"), _p(NOON + 1, tid="alt"),
                       _p(NOON + 2, tid="added", added=True)]

    def test_kept_on_either_phone(self):
        for choice in ("primary", "alt", "override:alt"):
            got = app_mod._apply_tid_choice(self.points, {self.day: choice}, [],
                                            drop_pad_days=True)
            self.assertIn(NOON + 2, [p["tst"] for p in got], choice)
            self.assertEqual(len(got), 2)

    def test_pad_day_follows_the_pad_rule(self):
        got = app_mod._apply_tid_choice(self.points, {}, [], drop_pad_days=True)
        self.assertEqual(got, [])
        got = app_mod._apply_tid_choice(self.points, {}, [], drop_pad_days=False)
        self.assertEqual([p["tst"] for p in got], [NOON, NOON + 2])


if __name__ == "__main__":
    unittest.main()
