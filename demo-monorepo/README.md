# TalentOps Monorepo Demo

Purpose-built monorepo for Cursor enterprise demos (navigation, refactor, context management).

## Stack
- `apps/web`: Next.js App Router frontend
- `apps/api`: FastAPI backend
- `services/matcher`: Python scoring service used by API
- `packages/types`: Shared TypeScript contracts
- `packages/sdk`: Shared fetch client for web
- `infra`: Docker Compose for local API + matcher

## Quick Start
```bash
# from demo-monorepo/
python -m venv .venv && source .venv/bin/activate
pip install -r apps/api/requirements.txt -r services/matcher/requirements.txt
uvicorn apps.api.app.main:app --reload --port 8001
```

## Demo guide
See `docs/demo-playbook.md`.
