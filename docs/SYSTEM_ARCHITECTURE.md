# KAMPUZEN system architecture

**Status:** Phase 0 working baseline

## Architectural intent

KAMPUZEN uses a web/PWA-first client and a versioned FastAPI API. The design keeps private identity, public identity, and institution tenancy as separate boundaries from the beginning. Later campus-local infrastructure can be added behind the same API contracts without making the first web release depend on a campus gateway.

## Context

```text
Student browser / PWA
        |
        | HTTPS / JSON API (/api/v1)
        v
KAMPUZEN API (FastAPI)
  |-- Auth and sessions
  |-- Private identity
  |-- Public profiles and aliases
  |-- Communities and messaging
  |-- Notices and notifications
  |-- CampusConnect and QR exchange
  |-- Admin, audit, and sync boundaries
        |
        +--> PostgreSQL (tenant-scoped source of truth)
        +--> Redis (rate limits, ephemeral state, coordination)
        +--> S3-compatible storage (future files)
```

## Repository layers

- `apps/web`: React, TypeScript, Vite, and PWA client. It owns interaction, local drafts, safe cache policy, and responsive presentation.
- `backend/app`: FastAPI service boundaries. It owns authentication, authorization, tenant guards, validation, orchestration, and API contracts.
- `packages/ui`: shared accessible primitives and KAMPUZEN-specific components.
- `packages/shared-types`: types that can be shared between the web client and API contract tooling.
- `packages/design-tokens`: brand colors, typography, spacing, and states.
- `infrastructure`: repeatable local, campus, and cloud deployment definitions.
- `docs`: decisions, requirements, security models, and operating procedures.

## Core boundaries

### Tenant boundary

Every institution-scoped record carries a tenant context. Tenant context is established at the authenticated request boundary and preserved through background work. PostgreSQL row-level security and application guards remain an architecture decision to validate before production.

### Private identity boundary

Private identity contains verified name, institution evidence, authentication records, and legal account data. It is never returned by public profile endpoints. Access is limited to explicit verification, support, safety, or legal workflows and must be audited.

### Public identity boundary

Public identity contains alias, username, avatar, optional biography, and disclosure preferences. Users may change presentation mode without losing conversations or connections. “Anonymous” means anonymous to peers, not untraceable from the platform.

### API boundary

All external API routes are versioned under `/api/v1`. Responses will standardize pagination, errors, request IDs, idempotency, and authentication failures before feature breadth expands.

## Phase 0 runtime

The current runtime deliberately contains only two executable surfaces:

1. `apps/web`: a responsive, installable PWA shell with the KAMPUZEN visual direction.
2. `backend/app/main.py`: a FastAPI app exposing `GET /api/v1/health`.

This is a foundation check, not a production deployment. No database, Redis instance, authentication, or student data is wired yet.

## Phase 1 evolution

The next architecture increment should add configuration loading, PostgreSQL migrations, and the first tenant-aware entities: universities, campuses, users, private identities, public profiles, aliases, verification records, devices, sessions, and audit logs. Authentication and verification must be designed together with privacy controls and account deletion.

## Non-functional requirements

- Strict TypeScript and typed API contracts.
- Tenant isolation tests before real data.
- Secure defaults for caching and service-worker behaviour.
- Structured logs and request identifiers.
- Dependency, secret, and container scanning in CI.
- Documented retention, deletion, backup, and restore behaviour.
- No unreviewed cryptographic claims.

## Open decisions

- Select the package manager lockfile policy and workspace release policy.
- Choose application-level tenant guards, PostgreSQL row-level security, or both.
- Select authentication/session strategy and MFA provider.
- Select initial pilot university and verification evidence.
- Define the first deployment target and observability baseline.
