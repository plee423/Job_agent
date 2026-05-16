from .matcher_client import MatcherClient
from .repository import JobsRepository


class JobsService:
    def __init__(self) -> None:
        self.repo = JobsRepository()
        self.matcher = MatcherClient()

    def search_jobs(self, query: str, user_id: str) -> list[dict]:
        jobs = self.repo.fetch_remote_jobs(query=query)
        scored = self.matcher.score_jobs(jobs=jobs, profile_keywords=["python", "fastapi", "aws"])
        return [item for item in scored if item["score"] >= 0.5]
