# Vex Systems → Company Site Starter (Next.js + FastAPI + n8n)

This monorepo is structured to evolve from a Vex Systems into a future company sales site (and later: a client portal / SaaS).

## Structure
- `apps/web` — Next.js marketing site + UI
- `apps/api` — FastAPI backend (source of truth)
- `apps/automations` — n8n workflow templates (orchestration)
- `infra/migrations` — minimal SQL schema
- `docs` — architecture + runbooks

## Quick start (local)
1) Set env vars (at minimum):
- `OPENAI_API_KEY`
- `WEBHOOK_SHARED_SECRET` (optional but recommended)

2) Run:
```bash
docker compose up --build
```

- Web: http://localhost:3000
- API: http://localhost:8000/docs
- n8n: http://localhost:5678

## API endpoints
- `GET /health`
- `POST /trial` (legacy)
- `POST /v1/resume/trial`
- `POST /v1/leads/upsert`
- `POST /v1/events`
- `POST /v1/automations/callback`

## Docs
- `docs/ARCHITECTURE.md`
- `docs/RUNBOOK_N8N.md`
