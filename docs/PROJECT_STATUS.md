# KAMPUZEN project status

**Last updated:** 2026-12-15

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
- Account-security client experience now covers active device sessions, individual revocation, sign-out-all-sessions, privacy-aware recovery requests, current-password account deletion, and explicit deletion explanations.
- Verification client rendering now distinguishes pending, approved, rejected, and resubmission-required records without inventing state transitions.
- Message-request backend slice now supports same-university recipient lookup by active public alias, pending-request limits, duplicate prevention, inbox/sent listing, recipient-only accept/decline/block actions, and audit events.
- Production-readiness boundary recorded: no real student data yet.

## Validation evidence

The Phase 0 shell was verified locally before committing: strict TypeScript
type check passed, Vitest passed, the Vite production build succeeded with
the service worker and manifest emitted, Pytest passed, and a running
Uvicorn instance returned `{"status":"ok","service":"kampuzen-api",...}`
from `/api/v1/health`.

## Immediate next steps

1. Add linting, formatting, dependency scanning, and secret scanning to CI.
2. Replace SQLite development defaults with a documented PostgreSQL local profile while keeping isolated tests fast.
3. Write tenant-isolation tests against the database layer before feature breadth expands.
4. Produce the threat model and design-system documents.
5. Add the message-request client flow, then implement one-to-one conversations with permissions, reporting, and abuse controls before decorative chat UI.

## Not complete

The repository is a foundation, not a production platform. There is no
production database, real university verification integration, one-to-one
conversation messaging,
encryption, offline sync, moderation workflow, deployment, monitoring, or
legal review yet. The identity and account-security slices are functional in
the local/API development boundary; recovery email delivery is intentionally
not connected to an email provider yet.

## Working rule

Each meaningful change should update the relevant documentation, include test evidence where applicable, and be committed to GitHub with a focused commit message.
