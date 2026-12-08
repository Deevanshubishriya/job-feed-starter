from pathlib import Path
from typing import Optional
from fastapi import FastAPI, Query
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")
BASE_DIR = Path(__file__).resolve().parent
JOBS = load(BASE_DIR / "data" / "jobs.json")

@app.get("/")
def health():
    return {"status": "ok", "usage": "GET /jobs?city=Pune&q=analyst"}

@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
    fresher_only: bool = Query(default=True),
):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
