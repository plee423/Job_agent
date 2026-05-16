# Cursor Demo Playbook (Adobe)

## Demo #1: Large Codebase Navigation

Prompts:
- Where is auth enforced?
  - Path: `apps/api/app/core/auth.py` and dependency use in `routes_jobs.py`.
- Trace request lifecycle for `/v1/jobs`.
  - Router -> `JobsService.search_jobs` -> `JobsRepository.fetch_remote_jobs` + `MatcherClient.score_jobs` -> matcher service `/score`.
- Which services consume the shared job interface?
  - `packages/types/src/contracts.ts` consumed by `packages/sdk` and `apps/web`.

## Demo #2: Multi-file Refactor

Suggested exercise:
1. Rename `JobRecord` -> `JobListing` in `packages/types`.
2. Update all consumers in `packages/sdk` and `apps/web`.
3. Migrate API route `/v1/jobs` -> `/v2/jobs/search` while keeping compatibility shim.
4. Add structured logging in `apps/api/app/services/jobs_service.py`.
5. Generate tests for auth and route lifecycle.

## Demo #3: Context Management

Bad prompt example:
- "Look at everything and improve the app."

Good prompt example:
- "In `apps/api/app/services/jobs_service.py`, add JSON logging around matcher call latency and preserve method signature."

Model switching narrative:
- Fast model for file lookup and symbol tracing.
- Strong reasoning model for architecture changes.
- Discuss latency vs depth, and hallucination risk rising with broad prompts.
