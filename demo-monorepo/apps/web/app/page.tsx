"use client";

import { useState } from "react";
import { JobsClient } from "../../../packages/sdk/src/jobsClient";

const client = new JobsClient(process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8001", "demo-token");

export default function HomePage() {
  const [query, setQuery] = useState("python");
  const [jobs, setJobs] = useState<any[]>([]);

  const onSearch = async () => {
    const data = await client.search(query);
    setJobs(data.items);
  };

  return (
    <main style={{ padding: 24 }}>
      <h1>TalentOps Demo</h1>
      <input value={query} onChange={(e) => setQuery(e.target.value)} />
      <button onClick={onSearch}>Search</button>
      <ul>
        {jobs.map((job) => (
          <li key={job.id}>
            <a href={job.url}>{job.title}</a> — {job.company} ({job.score})
          </li>
        ))}
      </ul>
    </main>
  );
}
