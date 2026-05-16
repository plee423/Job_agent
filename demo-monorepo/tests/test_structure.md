# Suggested test targets

- `apps/api/app/core/auth.py`: token missing/invalid returns 401
- `apps/api/app/api/routes_jobs.py`: `/v1/jobs` returns count + items
- `services/matcher/matcher/main.py`: score output contains deterministic score
