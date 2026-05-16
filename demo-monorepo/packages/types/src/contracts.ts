export interface JobRecord {
  id: string;
  title: string;
  company: string;
  url: string;
  description: string;
  score?: number;
}

export interface JobsResponse {
  items: JobRecord[];
  count: number;
}
