---
name: reference-overpass-ban-dev-box
description: overpass-api.de permanently bans the dev box (seen 2026-12-09); the app's nearby-places/reverse-geocode Overpass calls and the audit OSM scripts fail from here, not necessarily on PA
metadata:
  type: reference
---
Checked 2026-12-09 (phase 7 OR p3-941): `curl https://overpass-api.de/api/status` from the dev box answers `{"error": "Your queries are permanently banned from overpass-api.de ... Do not contact administrators or Fossgis about this ban!"}`.

**Why it matters:** `ekko_trips_app.py` (`/api/nearby-places`, the reverse-geocode POI fallback) and audit scripts (`audit/local_gap_osm.py`, `audit/local_gap_unmatched.py`) call overpass-api.de directly. From this machine they fail; the live app on PA calls from PA's IP and was not checked.

**How to apply:** don't retry or route around the ban, and never contact the operators (the ban says so). Verifier briefs should treat Overpass as unavailable here. If PA's calls start failing too, raise switching the app to another public instance or a self-hosted one with AWH. Related: [[reference-dev-box-env]].
