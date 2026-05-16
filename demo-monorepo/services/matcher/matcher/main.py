from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Matcher Service")


class Job(BaseModel):
    id: str
    title: str
    company: str
    url: str
    description: str


class ScoreRequest(BaseModel):
    jobs: list[Job]
    profile_keywords: list[str]


@app.post("/score")
def score(payload: ScoreRequest) -> dict:
    keywords = [k.lower() for k in payload.profile_keywords]
    scored: list[dict] = []

    for job in payload.jobs:
        text = f"{job.title} {job.description}".lower()
        hits = sum(1 for kw in keywords if kw in text)
        score_value = min(1.0, hits / max(1, len(keywords)))
        scored.append({**job.model_dump(), "score": score_value})

    return {"items": scored}
