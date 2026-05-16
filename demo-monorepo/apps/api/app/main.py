from fastapi import FastAPI

from .api.routes_jobs import router as jobs_router

app = FastAPI(title="TalentOps API", version="0.1.0")
app.include_router(jobs_router, prefix="/v1")


@app.get("/health")
def health() -> dict:
    return {"ok": True}
