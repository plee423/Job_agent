class JobsRepository:
    def fetch_remote_jobs(self, query: str) -> list[dict]:
        sample = [
            {
                "id": "job_1",
                "title": "Senior Python Engineer",
                "company": "Northstar",
                "url": "https://example.com/jobs/1",
                "description": "Build FastAPI services on AWS.",
            },
            {
                "id": "job_2",
                "title": "Backend Developer",
                "company": "Acme",
                "url": "https://example.com/jobs/2",
                "description": "Maintain Node APIs and data pipelines.",
            },
        ]
        return [j for j in sample if query.lower() in j["title"].lower() or query.lower() in j["description"].lower()]
