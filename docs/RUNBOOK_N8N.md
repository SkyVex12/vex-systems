# n8n Runbook

## Local start
1. Copy env:
   - set `OPENAI_API_KEY`
   - set `WEBHOOK_SHARED_SECRET` (used for signed callbacks)
2. Run:
   - `docker compose up --build`

n8n UI: http://localhost:5678

Credentials:
- user: `admin` (default)
- password: `admin` (default)

## Import workflows
Workflows are in:
- `apps/automations/workflows/`

In n8n:
- Workflows → Import from File
- Import:
  - `lead-intake.json`
  - `pilot-plan.json`
  - `followups.json`

## Connect credentials
These templates include placeholders:
- OpenAI credential: create an OpenAI credential in n8n and assign it to the HTTP Request nodes (or swap to the OpenAI node).

## Production advice
- Put n8n behind HTTPS
- Lock down CORS + origins in the API
- Use a real auth provider for the web app when you add a client portal
- Keep Postgres as the source of truth; treat n8n as orchestration only
