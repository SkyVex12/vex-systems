# Architecture

This repo is structured to evolve from a Vex Systems into a company sales site (and later: client portal / SaaS).

## Components

### `apps/web` (Next.js)
- Marketing pages + interactive UI (chat, resume builder, future portal)
- Emits business events to the API (`/v1/events`)
- Uses a stable API contract (FastAPI OpenAPI)

### `apps/api` (FastAPI)
The trust boundary and source of truth:
- Validates input (Pydantic)
- Stores persistent state (Postgres/SQLite)
- Exposes stable endpoints:
  - `/health`
  - `/trial` (legacy)
  - `/v1/resume/trial`
  - `/v1/leads/upsert`
  - `/v1/events`
  - `/v1/automations/callback` (audit log)

### `apps/automations` (n8n)
Workflow orchestrator (integrations and automation), not the database:
- Receives webhooks (lead intake, pilot plan, followups)
- Calls OpenAI + external tools (email, CRM, Slack)
- Logs results back to the API (`/v1/automations/callback`)

### Database
- Postgres in Docker for local dev (recommended)
- API uses `DATABASE_URL` (defaults to Postgres in docker-compose)

## Event-driven "Sales OS"
Anything meaningful becomes an event (stored in `events`):
- `lead.created`
- `chat.started`
- `proposal.requested`
- `resume.trial.generated`
- `payment.completed`

Automations trigger from events and lead state, not from fragile front-end logic.
