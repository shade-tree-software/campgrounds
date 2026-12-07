---
name: feedback-no-real-private-coords-in-repo
description: tests/fixtures/commits must use made-up coordinates and names, never a real family/home location
metadata:
  type: feedback
---
Never copy a real family or home location (coordinates, address, relative's name) into anything tracked: tests, fixtures, docs, commit messages. Use made-up values (e.g. 41.5,-95.5, "Aunt").

**Why:** 2026-12-07 a test for the family-stop privacy fix used the Madison relative's real house pin; the push was blocked as a leak and the unpushed commit had to be amended. The repo is public; see [[project-app-is-private-family-only]].

**How to apply:** before any push, grep `git diff origin/master..HEAD` for family.json / home.json coordinates and names.
