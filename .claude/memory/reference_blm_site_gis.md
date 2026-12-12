---
name: reference_blm_site_gis
description: BLM per-campsite points + site GeoPDFs: count and place a BLM campground's sites when the page only gives a combined total
metadata:
  type: reference
---
Two BLM sources that settled Oregon phase-7 splits (2026-12-12), both plain curl:

- **Recreation-site GIS:** `https://gis.blm.gov/arcgis/rest/services/recreation/BLM_Natl_Recreation/MapServer`, layer 3, one point per campsite, plus campground points. It counted Gerber North 14 / South 17 (BLM page said 50 combined, unexplained) and the horse camp exactly 7.
- **Campground GeoPDFs:** `blm.gov/sites/default/files/docs/2022-12/orwa-<name>-map.pdf` (OR/WA, Dec 2022 set), georeferenced (GPTS/LPTS); placed every Crooked River site within ~3.5 m of imagery. Not every campground has one (Gerber 404'd).

Related: [[project_phase7_verification]], [[reference_ridb_gap_pipeline]].
