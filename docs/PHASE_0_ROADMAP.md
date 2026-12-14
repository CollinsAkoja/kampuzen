# Phase 0 roadmap

## Objective

Turn the product brief into a buildable, testable foundation without pretending that production capabilities already exist.

## Milestones

### 0.1 Repository baseline — complete

- Public GitHub repository.
- Root workspace metadata.
- Web/PWA and backend boundaries.
- README, handoff, product brief, and project status.

### 0.2 Runtime shell — complete

- React + TypeScript + Vite web shell.
- PWA manifest and auto-update service-worker configuration.
- Responsive KAMPUZEN visual direction.
- FastAPI application with `/api/v1/health`.
- Smoke tests for web and backend health.

### 0.3 Architecture baseline — current

- System context and repository boundaries documented.
- Private identity, public identity, and tenant boundaries recorded.
- Release 0 scope separated from deferred modules.
- Open decisions recorded for the next increment.

### 0.4 Engineering controls — next

- Lockfile and reproducible install policy.
- CI for web build, web tests, Python tests, linting, and type checks.
- Secret scanning and dependency scanning.
- API error, request-ID, and configuration conventions.

### 0.5 First domain model — next

- PostgreSQL and migration strategy.
- University, campus, user, identity, alias, verification, device, session, and audit entities.
- Tenant isolation test strategy.

## Definition of done for Phase 0

Phase 0 is complete when a clean checkout installs deterministically, the web shell builds, the API health test passes, the architecture and security boundaries are documented, CI runs the baseline checks, and the next vertical slice has explicit acceptance criteria.
