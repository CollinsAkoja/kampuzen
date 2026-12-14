# KAMPUZEN

KAMPUZEN is a university communication, campus networking, and secure collaboration platform for Nigerian universities.

The product is being built web/PWA first, with native mobile validation after the first usable vertical slice. It combines verified campus membership with user-controlled public identity, academic communities, trusted campus notices, low-bandwidth communication, and consent-based profile exchange.

> **Current status:** Phase 0 — repository and product foundation. KAMPUZEN is not production-ready and must not be used with real student data yet.

## Product promise

A verified student should be able to join their university space, control how they appear publicly, find relevant academic communities, exchange a profile safely, receive trusted notices, and communicate without requiring a high-bandwidth connection.

## Release 0 focus

The first release is intentionally narrow. We will prove the core product loop before building the larger platform:

- University and campus tenancy
- Institution-specific or manually reviewed verification
- Password authentication, MFA, recovery, and account deletion
- Separate private identity and public profile domains
- Alias creation and privacy settings
- One-to-one and small-group text messaging
- Academic communities and moderation
- Verified campus notices
- Expiring, revocable QR profile exchange
- Responsive web/PWA experience with low-bandwidth behaviour

VaultDrop secure files, NFC/BLE discovery, campus-local gateways, marketplace, planner, study rooms, and native mobile store releases are later roadmap items.

## Repository layout

```text
kampuzen/
├── apps/
│   ├── web/                 # React + TypeScript + Vite web/PWA client
│   └── mobile/              # Future React Native/Expo client
├── backend/
│   ├── app/                 # FastAPI domain modules
│   └── tests/               # Backend tests
├── packages/
│   ├── ui/                  # Shared accessible UI components
│   ├── shared-types/        # Shared domain and API types
│   └── design-tokens/       # KAMPUZEN visual system
├── infrastructure/         # Docker, campus-server, and cloud deployment work
├── docs/                    # Product, architecture, security, and operations docs
└── scripts/                 # Repeatable development and release tasks
```

## Development principles

1. Build a coherent product, not disconnected screens.
2. Keep private identity separate from public identity at every API boundary.
3. Treat tenant isolation, privacy, moderation, and account deletion as core functionality.
4. Do not claim security properties that have not been implemented and reviewed.
5. Do not use real student data before the security and privacy gates are complete.
6. Every completed feature needs automated test evidence and documentation.
7. Keep the repository buildable on a clean machine.

## Roadmap

- **Phase 0:** Foundation, requirements, architecture, brand direction, threat model, and repository governance
- **Phase 1:** Verified identity, authentication, aliases, profiles, and privacy controls
- **Phase 2:** Messaging, communities, moderation, and notifications
- **Phase 3:** Trusted campus notices and pilot operations
- **Phase 4:** QR profile exchange and connection workflows
- **Phase 5:** Security-reviewed VaultDrop and native capability validation
- **Phase 6:** Campus-local/offline infrastructure and expansion modules

See [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md) for the active work log and [`docs/PRODUCT_BRIEF.md`](docs/PRODUCT_BRIEF.md) for the supplied product direction.

## Local development

The implementation stack is being selected deliberately. The current baseline is React, TypeScript, Vite, and PWA tooling for the web client, with FastAPI, Pydantic, PostgreSQL, and Redis for the backend. Dependencies will be added when the first vertical slice is designed and implemented rather than installing the entire future stack at once.

## Contributions and security

Contribution guidance, security reporting, licensing, and production deployment policy will be added before accepting outside contributions. Public repository visibility does not by itself grant reuse rights; no open-source license has been selected yet.
