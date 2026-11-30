---
name: reference-dev-box-env
description: "On AWH's dev box the app virtualenv is ~/.virtualenvs/ekko (not ekko_trips_venv/); system python3 has no Flask"
metadata:
  node_type: memory
  type: reference
  originSessionId: 59aaa8af-7952-4c7a-b74f-3aca8a68a4be
  modified: 2026-11-30T23:06:39.525Z
---

On AWH's dev machine the app's virtualenv is `~/.virtualenvs/ekko`, not the `ekko_trips_venv/` CLAUDE.md names. The system `python3` has no Flask, so app tests (`tests.test_trip_plans` and others that import `ekko_trips_app`) need `~/.virtualenvs/ekko/bin/python -m unittest ...`. AWH normally sources that environment and `.env` (GITHUB_PAT) before starting Claude Code. If a session starts without them (2026-11-30), call the venv's python by path and `set -a; . ./.env; set +a` before `git push`.
