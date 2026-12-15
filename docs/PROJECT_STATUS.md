# KAMPUZEN project status

**Last updated:** 2026-12-14

## Current phase

Phase 0 — product, architecture, repository, and production planning.

## Completed in this repository

- Public GitHub repository initialized.
- Root pnpm workspace with `apps/*` and `packages/*` members.
- React, TypeScript, Vite, and PWA web shell in `apps/web`.
- FastAPI application with `GET /api/v1/health` in `backend/app`.
- Vitest and Pytest coverage for the shell and the health contract.
- GitHub Actions CI for type checks, tests, and the production build.
- System architecture and Phase 0 roadmap documents under `docs/`.
- Product brief and handoff preserved under `docs/`.
- Password recovery, revocable sessions, device labels, account deletion, and audit events implemented behind tested API routes.
- Production-readiness boundary recorded: no real student data yet.

## Validation evidence

The Phase 0 shell was verified locally before committing: strict TypeScript
type check passed, Vitest passed, the Vite production build succeeded with
the service worker and manifest emitted, Pytest passed, and a running
Uvicorn instance returned `{"status":"ok","service":"kampuzen-api",...}`
from `/api/v1/health`.

## Immediate next steps

1. Add linting, formatting, dependency scanning, and secret scanning to CI.
2. Add account-security UI for active sessions, device revocation, recovery, deletion, and audit-aware notices.
3. Replace SQLite development defaults with a documented PostgreSQL local profile while keeping isolated tests fast.
4. Write tenant-isolation tests against the database layer before feature breadth expands.
5. Produce the threat model and design-system documents.
6. Begin message requests and one-to-one messaging only after the identity controls are usable in the client.

## Not complete

The repository is a foundation, not a production platform. There is no
database, authentication, university verification, messaging, encryption,
offline sync, moderation, deployment, monitoring, or legal review yet.
The web shell is a single static page and the API exposes only a health
endpoint.

## Working rule

Each meaningful change should update the relevant documentation, include test evidence where applicable, and be committed to GitHub with a focused commit message.
