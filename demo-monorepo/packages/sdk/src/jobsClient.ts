import type { JobsResponse } from "../../types/src/contracts";

export class JobsClient {
  constructor(private readonly baseUrl: string, private readonly token: string) {}

  async search(query: string): Promise<JobsResponse> {
    const response = await fetch(`${this.baseUrl}/v1/jobs?q=${encodeURIComponent(query)}`, {
      headers: {
        Authorization: `Bearer ${this.token}`,
      },
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    return (await response.json()) as JobsResponse;
  }
}
