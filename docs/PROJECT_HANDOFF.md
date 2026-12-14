# KAMPUZEN project handoff

**Product:** KAMPUZEN  
**Market:** Nigerian universities  
**Platforms:** Web/PWA first; Android and iOS after native capability validation  
**Current phase:** Phase 0 — product, architecture, repository, and production planning  
**Current decision:** Do not approve production yet

## 1. Product definition

KAMPUZEN is a university communication, campus networking, and secure collaboration platform. It is intended to become part of daily university life rather than operate as a generic messaging application.

The product connects verified campus membership with user-controlled public identity. A student can be verified by an institution while appearing to other users through an alias, pseudonymous profile, or open identity. The platform should support communication, academic communities, trusted notices, low-bandwidth access, and consent-based contact exchange.

### Core product promise

A verified student should be able to join their university space, control how they appear publicly, find relevant academic communities, exchange a profile safely, receive trusted notices, and communicate without requiring a high-bandwidth connection.

### Main differentiators

1. Verified campus membership with confidential identity.
2. User-controlled aliases and profile disclosure.
3. Low-bandwidth and campus-aware communication.
4. Academic communities and collaboration.
5. Consent-based QR and proximity networking.
6. Secure file exchange as a later security-critical module.

## 2. What is already prepared

A local repository has been created at:

```text
/home/ubuntu/kampuzen
```

The repository currently contains:

- `apps/web/` for the React, TypeScript, Vite, and PWA client.
- `apps/mobile/` for the future React Native or Expo client.
- `backend/app/` with domain boundaries for authentication, identity, messaging, communities, VaultDrop, CampusConnect, universities, notifications, marketplace, administration, and sync.
- `backend/tests/` for backend tests.
- `packages/ui/` for shared accessible UI components.
- `packages/shared-types/` for shared domain and API types.
- `packages/design-tokens/` for the visual system.
- `infrastructure/docker/`, `infrastructure/campus-server/`, and `infrastructure/cloud/`.
- `docs/` for product, architecture, security, API, operations, and testing documentation.
- `scripts/` for repeatable development and release tasks.
- `.gitignore` for secrets, generated files, local databases, and build outputs.
- `.env.example` for future environment configuration.
- `README.md` with the initial product and development guidance.
- `docs/PROJECT_STATUS.md` with the current foundation status.

The local repository has one clean initial commit:

```text
7be6e3f chore: initialize KAMPUZEN project structure
```

There is currently no GitHub remote. GitHub is not connected in the session, so the repository has not been published.

## 3. Production-readiness decision

KAMPUZEN is not production-ready yet. The brief is a strong product direction, but it combines many large products into one programme:

- Social network and messaging platform.
- University verification system.
- Anonymous and pseudonymous identity platform.
- Encrypted file vault.
- NFC/BLE/QR proximity networking.
- Offline and campus-local infrastructure.
- Academic communities.
- Official campus noticeboard.
- Marketplace.
- Academic planner.
- Collaborative study rooms.
- University administration platform.

Each area requires its own design, tests, operations, support process, privacy treatment, and security review. A production launch should not attempt to deliver all of them together.

## 4. Recommended first release

Release 0 should be a focused web/PWA vertical slice. It should prove the main product loop before larger infrastructure and native features are added.

### Release 0 includes

- University and campus tenancy.
- Institution-specific verification.
- Controlled manual verification where no official university integration exists.
- Password authentication and password reset.
- MFA.
- Session revocation and device management.
- Account recovery and account deletion.
- Separate private identity and public profile domains.
- Alias creation and uniqueness rules.
- Open, pseudonymous, and anonymous-to-peers presentation modes.
- Privacy settings.
- One-to-one text messaging.
- Small-group text messaging.
- Message requests, blocking, reporting, and notifications.
- Course, department, faculty, and study communities.
- Moderators and membership permissions.
- Verified campus notices.
- Short-lived, revocable QR profile exchange.
- Responsive web/PWA experience.
- Draft persistence and low-bandwidth behaviour.
- Verification, moderation, notices, audit logs, and basic metrics for administrators.

### Defer until after the pilot

The following should not block the first web/PWA release:

- Voice notes.
- Client-side encrypted VaultDrop files.
- One-time document viewing and deletion receipts.
- NFC and BLE proximity exchange.
- Nearby-student discovery.
- Campus-local gateway deployment.
- Cross-site offline synchronization.
- Marketplace and payments.
- Academic planner.
- Collaborative study rooms.
- Voice and video sessions.
- Native mobile store releases.

These features can be added after a pilot demonstrates real usage and after their technical and security risks are validated.

## 5. Product decisions that must be made

### Identity terminology

Define “anonymous” precisely. The recommended model is:

- The platform knows the verified account identity.
- Other users see an alias or pseudonymous profile.
- The platform may disclose account identity only under a documented legal, safety, or moderation process.
- The product must never promise absolute untraceability.

The same terminology must be used in the interface, privacy policy, moderation rules, threat model, and marketing.

### Web versus mobile launch

The recommended launch sequence is web/PWA first, followed by native mobile validation. Native release should not be promised until camera, QR, secure storage, background behaviour, BLE, NFC, and OS permission flows are tested on target devices.

### Campus-local deployment

Campus mode requires more than a local server. It needs a gateway trust model, secure update process, network topology, local data policy, cloud sync policy, monitoring model, failure handling, and a support owner. Pilot one known campus network before making this a general platform capability.

### VaultDrop claims

VaultDrop must distinguish client-side encryption, cryptographic key destruction, object deletion, backup copies, device caches, screenshots, exports, and physical storage deletion. No interface or marketing copy should claim that a recipient cannot copy or capture a document.

## 6. Recommended technology baseline

The project should select one tool for each concern rather than install every candidate named in the brief.

| Area | Recommended baseline | Rule |
|---|---|---|
| Web | React, TypeScript, Vite, Tailwind CSS | Use strict TypeScript |
| UI primitives | Radix UI, selectively; custom KAMPUZEN components | Do not ship an unmodified dashboard theme |
| Variants | `clsx`, `tailwind-merge`, `class-variance-authority` | Use a consistent component pattern |
| Routing | TanStack Router or React Router | Choose one, not both |
| Server state | TanStack Query | Do not duplicate server state in global stores |
| Local state | Zustand where needed | Keep it small |
| Forms | React Hook Form + Zod | Validate at form and API boundaries |
| Dates | `date-fns` | Store timestamps consistently in UTC |
| Icons | Lucide React plus custom SVG assets | Icon libraries do not replace the logo |
| Motion | Motion for React, selectively | Add GSAP only for a proven specialised need |
| PWA | Workbox + IndexedDB/Dexie | Define private-data cache rules explicitly |
| Backend | Python, FastAPI, Pydantic | Version the API |
| Database | PostgreSQL, SQLAlchemy 2, Alembic | Use migrations and tenant isolation |
| Cache/queue | Redis | Use for rate limiting, ephemeral state, and coordination |
| Background jobs | Celery or Dramatiq | Choose one |
| Realtime | FastAPI WebSockets + Redis coordination | Do not add Socket.IO without a documented reason |
| Files | S3-compatible object storage | Put storage behind an interface |
| Campus storage | MinIO only for a defined campus deployment | Do not make it a default dependency |
| Malware scanning | ClamAV or approved equivalent | Scan untrusted uploads |
| Frontend tests | Vitest, React Testing Library, Playwright | Unit, component, and browser coverage |
| Backend tests | Pytest, HTTPX | Add Hypothesis where property tests help |
| Mobile tests | Jest, React Native Testing Library, Maestro | Add after mobile capability validation |
| Quality | Ruff, strict TypeScript, dependency scan, secret scan | Run in CI |
| Error tracking | Sentry | Add before pilot |
| Observability | Structured logs first; OpenTelemetry/Prometheus/Grafana as needed | Avoid an unoperable tool stack |

### Dependencies to avoid installing together without justification

- Motion and GSAP.
- Native WebSockets and Socket.IO.
- Celery and Dramatiq.
- ECharts, Recharts, and Nivo.
- Multiple icon libraries.
- Multiple routers.
- TipTap and a separate general-purpose HTML editor without a content model.
- BLE/NFC libraries before a device and OS compatibility spike.
- WebRTC before a defined voice/video requirement.

## 7. Architecture boundaries

### Private identity

Stores verified name, university, matriculation reference where required, verified email, authentication records, verification status, and legal account data. It must not be returned by public profile endpoints.

### Public identity

Stores alias, username, avatar, optional biography, optional faculty and department, and visibility settings. It must be independently permissioned and auditable.

### Authentication

The authentication design must define session storage, refresh-token rotation if tokens are used, MFA, device registration, password reset, recovery, revocation, logout-all-devices, suspicious-login detection, and account deletion.

### Messaging

Messaging must define delivery states, ordering, idempotency, retries, offline queue behaviour, blocking, reporting, deletion, retention, notifications, and the reviewed end-to-end encryption protocol if E2EE is included.

### Tenancy

All institution-scoped records must carry a tenant context. The project must decide whether to enforce row-level security in PostgreSQL, application-level tenant guards, or both. Background jobs must preserve tenant context.

### QR exchange

QR codes must contain short-lived, revocable, purpose-specific tokens. They must not contain passwords, matriculation numbers, private identity data, or reusable authentication credentials. Replay prevention, rate limits, preview fields, and audit events must be specified.

### File storage

The file subsystem must define file limits, allowed types, malware scanning, encryption, key wrapping, cache controls, retention, deletion, backup handling, recipient permissions, and audit events before it is used for real documents.

### Offline sync

The sync design must name a source of truth and define queue ordering, retries, duplicate prevention, conflict resolution, authentication expiry, partial failures, bandwidth limits, and recovery after interrupted uploads.

## 8. Security and privacy gates

The product must not handle real student data until the following are complete:

- Data inventory and classification.
- Data-flow diagram.
- Threat model for auth, identity disclosure, messaging, QR, uploads, and admin tools.
- Key-management and recovery design.
- Tenant-isolation tests.
- Rate limiting and abuse model.
- Account deletion and retention policy.
- Manual verification procedure.
- Incident response plan.
- Backup encryption and restore test.
- Dependency and container vulnerability scan.
- Secret scanning.
- Independent review of E2EE and VaultDrop before security claims are made.
- Privacy review covering the Nigerian Data Protection Act and applicable international requirements.

Assign owners for privacy, security, verification, moderation, university relations, support, and production operations.

## 9. Development milestones

### Phase 0 — foundation

Complete repository setup, product requirements, system architecture, data model, threat model, brand direction, design tokens, API conventions, environment strategy, and project governance.

### Phase 1 — verified identity

Build university onboarding, verification, authentication, MFA, sessions, recovery, account deletion, aliases, profiles, and privacy controls.

### Phase 2 — core communication

Build one-to-one messaging, group messaging, message requests, moderation, notifications, and academic communities.

### Phase 3 — trusted campus information

Build verified notices, publisher roles, expiry, notification preferences, and audit records.

### Phase 4 — QR and pilot operations

Build QR profile exchange, connection requests, consent controls, support tooling, pilot analytics, and operational playbooks.

### Phase 5 — secure files and native validation

Design and review VaultDrop. Validate mobile camera, QR, secure storage, permissions, BLE, and NFC on target devices before committing to a full native feature set.

### Phase 6 — campus-local and expansion modules

Pilot the campus gateway and offline synchronization. Add marketplace, planner, study rooms, and other modules only after the core product has demonstrated demand.

## 10. Project management gates

### Gate 0 — repository baseline

The repository, branch strategy, manifests, lockfiles, CI, environment template, license decision, and local setup must work on a clean machine.

### Gate 1 — architecture approval

Identity, tenancy, authentication, messaging, storage, sync, and deployment decisions must be recorded and approved.

### Gate 2 — vertical slice

A test student must be able to register, complete verification, create an alias, change privacy settings, exchange a QR profile, join a community, and send text messages.

### Gate 3 — security and quality

Automated tests must pass for tenant isolation, permissions, privacy, rate limits, QR expiry, blocking, account deletion, and failure states. Secrets must be outside source control.

### Gate 4 — pilot readiness

One university must have a named onboarding owner, verification process, notice publisher, moderation rota, support route, and rollback plan.

### Gate 5 — production approval

Monitoring, SLOs, incident response, privacy notice, terms, consent records, retention, backup restore, deployment rollback, and release sign-off must be complete.

## 11. What you need to do now

### Immediate owner decisions

1. Confirm that Release 0 is web/PWA first.
2. Select the first pilot university or campus.
3. Identify the university verification source: official integration, approved email domain, manual review, or a combination.
4. Decide whether the initial public repository should use a license. Public visibility alone does not grant reuse rights.
5. Choose the first product name and repository name: recommended repository name is `kampuzen`.
6. Decide who owns privacy, security, moderation, university relations, and production support.
7. Approve the Release 0 feature list and move deferred modules into a later roadmap.

### Access and materials to provide

1. Enable and authorize the GitHub connector in Manus.
2. Confirm the GitHub account or organization that should own the repository.
3. Confirm that the repository should be public.
4. Provide the first university branding or identity requirements if any exist.
5. Provide the target university email domains and verification rules.
6. Provide any existing code, designs, logos, user research, legal documents, or deployment accounts.
7. Identify the initial cloud or hosting target.
8. Identify the target devices and operating-system versions for future mobile testing.

### Business and compliance work

1. Speak with the target university about approval, verification, official notices, data processing, and support.
2. Define terms of service, privacy notice, retention rules, account deletion, moderation rules, and appeal handling.
3. Confirm whether marketplace, messaging, or file-sharing features create additional legal or payment obligations.
4. Define how abuse, impersonation, harassment, fraud, and emergency notices will be handled.
5. Decide the pilot success measures: verified registrations, weekly active students, community participation, message delivery, notice engagement, reports, and support volume.

## 12. What the engineering team needs to do next

1. Connect the repository to GitHub and push the initial commit.
2. Add a root workspace configuration and choose the package manager.
3. Initialize the web application with strict TypeScript and the selected router.
4. Initialize the FastAPI backend with health checks, configuration loading, versioned routing, and database migration support.
5. Add PostgreSQL and Redis to local development infrastructure.
6. Create the first database migrations for universities, campuses, users, private identities, public profiles, aliases, verification records, devices, sessions, and audit logs.
7. Add CI for formatting, linting, type checks, unit tests, API tests, dependency scanning, secret scanning, and migration validation.
8. Create API conventions for pagination, errors, authentication, rate limits, idempotency, and request identifiers.
9. Produce the first architecture and threat-model documents.
10. Implement the identity vertical slice before building the marketplace, planner, study rooms, or native proximity features.

## 13. Current blocker: GitHub

The GitHub connector has been checked repeatedly. Its current state is:

```text
GitHub connector: available
Enabled: false
```

The local repository is ready, but it cannot be pushed or made public until the connector is enabled and authorized in Manus settings.

Once enabled, the repository action should be:

```bash
git remote add origin <public-kampuzen-repository-url>
git push -u origin main
```

The intended public repository is:

```text
kampuzen
```

The GitHub account or organization owner must be confirmed before creation. A public repository should also receive a license decision, `SECURITY.md`, contribution guidance, and branch protection before outside contributions are accepted.

## 14. Definition of ready for first pilot

KAMPUZEN is ready for a controlled pilot when a clean environment can deploy the same version repeatedly; a verified test student can complete the Release 0 journey; tenant and identity boundaries have automated tests; account deletion and backup restore have been tested; rate limiting and moderation workflows operate; monitoring and error reporting are active; the privacy and support processes are approved; and a named university team is ready to onboard and support students.

Until those conditions are met, KAMPUZEN should be described as a foundation build, not a production platform.

## Related files

- [Initial repository README](/home/ubuntu/kampuzen/README.md)
- [Production-readiness review](/home/ubuntu/KAMPUZEN_PRODUCTION_READINESS_REVIEW.md)
- [Project status](/home/ubuntu/kampuzen/docs/PROJECT_STATUS.md)
- [Original product brief](/home/ubuntu/upload/pasted_content.txt)
