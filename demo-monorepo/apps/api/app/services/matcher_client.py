import os

import httpx


class MatcherClient:
    def __init__(self) -> None:
        self.base_url = os.getenv("MATCHER_URL", "http://localhost:8010")

    def score_jobs(self, jobs: list[dict], profile_keywords: list[str]) -> list[dict]:
        with httpx.Client(timeout=5.0) as client:
            response = client.post(
                f"{self.base_url}/score",
                json={"jobs": jobs, "profile_keywords": profile_keywords},
            )
            response.raise_for_status()
            return response.json()["items"]
