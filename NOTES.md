# Notes

- **What broke:** `normalize_city` matched lowercase `CITY_ALIASES` without lowercasing input, `min_years` took `nums[-1]` (max years) instead of the lowest number, and `dedupe` used case-sensitive keys so duplicates (`J301`-`J325`) remained.
- **What changed:** Lowercased the lookup in `normalize_city`, used `min(...)` in `min_years`, normalized `(company, title, city)` in `dedupe`, added `search()` sorted newest-first by `posted_on`, and served `GET /jobs` with FastAPI in `app.py`.
- **What I threw away / limits:** Skipped building a frontend UI and database (reads `data/jobs.json` in memory). Google Colab sessions cannot host a persistent API, so deployed the FastAPI service via GitHub + Render instead.
