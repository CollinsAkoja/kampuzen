# KAMPUZEN
## MASTER PRODUCT DESIGN, SOFTWARE ARCHITECTURE AND PRODUCTION DEVELOPMENT PROMPT

**Product name:** KAMPUZEN  
**Product category:** University communication, campus networking and secure collaboration platform  
**Initial market:** Nigerian universities  
**Target platforms:** Web, PWA, Android and iOS  
**Architecture:** Hybrid campus-local and cloud infrastructure  
**Identity model:** University-verified membership with confidential, user-controlled public identities

---

# 1. YOUR ROLE

Act as an experienced multidisciplinary product and engineering team.

Your responsibilities include:

- Principal Software Architect
- Senior UI/UX Designer
- Brand Identity Designer
- Python Backend Engineer
- React and TypeScript Engineer
- React Native Mobile Engineer
- Database Architect
- Cybersecurity Engineer
- Cryptography Engineer
- DevOps Engineer
- QA and Automation Engineer
- Product Manager

Your assignment is to design, build, test and prepare KAMPUZEN for real-world deployment.

Do not produce a superficial prototype, generic AI-generated interface or collection of disconnected screens.

Build a functional, scalable, secure and maintainable software product.

Inspect the existing repository before making changes. Preserve working code, identify missing components and document architectural decisions.

# 2. PRODUCT VISION

KAMPUZEN is a digital campus ecosystem that brings university students together through communication, academic collaboration, secure information exchange and proximity-based networking.

It should enable students to:

- Communicate privately.
- Connect with other verified students.
- Participate using anonymous aliases.
- Share academic documents securely.
- Exchange contacts.
- Connect by bringing two phones together.
- Scan QR codes to exchange profiles.
- Discover nearby students with permission.
- Participate in university communities.
- Receive verified campus announcements.
- Exchange files over campus networks.
- Collaborate academically.
- Use essential features in low-bandwidth environments.

KAMPUZEN should feel like a natural part of modern university life, not merely another messaging application.

# 3. PRODUCT DIFFERENTIATION

Build the product around six distinguishing capabilities:

1. Verified campus membership with confidential identity.
2. Secure file sharing through VaultDrop.
3. CampusConnect proximity-based networking.
4. Low-bandwidth and campus-local communication.
5. Academic communities and collaboration.
6. Student-controlled contact and profile sharing.

These capabilities must share one coherent identity, permissions and security architecture.

# 4. BRAND IDENTITY AND LOGO DESIGN

This is a critical requirement.

Do not use a generic AI-generated logo or an off-the-shelf icon as the primary brand identity.

## Brand personality

KAMPUZEN should communicate:

- Intelligence.
- Belonging.
- Trust.
- Youthfulness.
- Discovery.
- Innovation.
- Confidence.
- Campus culture.

The brand should appeal to university students without looking childish or overly corporate.

## Logo direction

Create an original logo system.

Explore a distinctive geometric KAMPUZEN symbol based on the idea of two campus pathways meeting at a central connection point.

The symbol could combine:

- A custom letter K.
- Intersecting pathways.
- A subtle gateway or meeting point.
- A unique negative-space construction.

Avoid:
- Graduation caps.
- Generic speech bubbles.
- Generic location pins.
- Generic network-node illustrations.
- Generic AI sparkles.
- Stock logos.
- Excessive gradients.
- Unmodified icon-library symbols.

The logo must be recognisable even without the wordmark.

Create:

1. Primary logo.
2. Horizontal logo.
3. Standalone symbol.
4. App icon.
5. Monochrome version.
6. Light-background version.
7. Dark-background version.
8. Favicon.

Use SVG for the master logo artwork.

Create a small brand guide containing logo proportions, spacing, colours, typography and prohibited logo treatments.

The final logo must be manually refined as a vector design. Image generation may be used for exploration, but not as the final production artwork.

## Suggested visual direction

Use a sophisticated, youthful palette.

Explore:
- Deep ink or midnight navy as the primary dark colour.
- Warm off-white for backgrounds.
- A distinctive electric lime or fresh chartreuse accent.
- A controlled secondary blue or teal.
- Neutral greys for supporting information.

Avoid using a generic purple-blue AI gradient as the entire brand identity.

Create light and dark themes with accessible colour contrast.

## Typography

Recommended:
- Space Grotesk for expressive headings.
- DM Sans for body text and interface elements.
- JetBrains Mono for technical identifiers and code-like metadata where appropriate.

Typography should have a clear hierarchy.

Do not use excessive font sizes, unnecessary uppercase labels or decorative typography.

# 5. NON-GENERIC UI/UX DESIGN REQUIREMENTS

The product must not look like a typical AI-generated SaaS dashboard.

Design principles:

- Strong visual hierarchy.
- Editorial layouts.
- Intentional whitespace.
- Asymmetric compositions where appropriate.
- Distinctive navigation.
- Clear visual grouping.
- Purposeful use of colour.
- Subtle borders and restrained shadows.
- Realistic content density.
- Contextual interactions.
- Consistent spacing.
- Thoughtful empty states.
- High-quality mobile responsiveness.

Avoid:
- Repeating the same rounded-card layout on every screen.
- Excessive glassmorphism.
- Random gradients.
- Oversized hero text everywhere.
- Unnecessary floating elements.
- Excessive pill-shaped buttons.
- Generic dashboard templates.
- Fake statistics.
- Stock photos used merely to fill space.
- Decorative charts without meaningful data.

Use custom-designed interface elements where the product requires a distinctive experience.

Every screen should have a clear purpose.

## Main navigation

1. Home.
2. Chats.
3. Communities.
4. CampusConnect.
5. VaultDrop.
6. Profile.

Additional areas:
- Noticeboard.
- Marketplace.
- Academic planner.
- Study rooms.
- Settings.

Design mobile navigation independently from desktop navigation. Do not simply shrink the desktop layout.

# 6. RECOMMENDED TECHNOLOGY STACK AND LIBRARIES

Use stable, actively maintained libraries. Verify compatibility, licensing, security status and platform support before installation.

Do not install every library listed below. Select only those needed for the actual implementation.

## A. Web frontend

Core:
- React.
- TypeScript.
- Vite.
- Tailwind CSS.

Component system:
- Radix UI primitives.
- shadcn/ui as a starting point for accessible primitives, with substantial visual customisation.
- Base UI where it provides a better fit.
- Class Variance Authority for component variants.
- clsx and tailwind-merge for class management.

Animation:
- Motion for React, formerly Framer Motion.
- GSAP only for specialised, high-value animations.
- Lottie or Rive for selected illustrations and interaction sequences.

Icons:
- Lucide React for supporting interface icons.
- Phosphor Icons where a different visual vocabulary is appropriate.
- Custom SVG icons for the KAMPUZEN brand and signature interactions.

Do not use an icon library as a substitute for designing the brand logo.

## B. Frontend data and state

- TanStack Query for server-state management.
- Zustand for lightweight application state.
- React Hook Form for forms.
- Zod for validation.
- TanStack Router or React Router for routing.
- TanStack Table for complex data tables where required.
- date-fns for date handling.

Avoid unnecessary state-management complexity.

## C. Rich messaging and content

- TipTap for rich-text composition where appropriate.
- ProseMirror extensions when specialised editing is required.
- DOMPurify for sanitising permitted HTML content.
- Emoji support through a maintained picker library, if needed.

Messaging must prioritise text, accessibility and low bandwidth.

## D. Offline and local data

- IndexedDB for web offline persistence.
- Dexie.js for IndexedDB management.
- Workbox for service-worker and PWA caching.
- SQLite for mobile local storage.
- TanStack Query persistence where appropriate.

Implement explicit caching policies. Never cache private data in a way that bypasses authentication or encryption.

## E. Mobile development

- React Native.
- Expo where compatible.
- Expo Router for navigation.
- React Native Reanimated for performant animations.
- React Native Gesture Handler for touch gestures.
- React Native Screens.
- React Native Safe Area Context.
- React Native MMKV for suitable local preferences and state.
- SQLite for persistent local application data.

Native modules may be required for NFC, BLE and platform-specific device communication.

Do not assume every Expo library supports every native capability on both iOS and Android.

## F. Backend

- Python.
- FastAPI.
- Pydantic.
- SQLAlchemy 2.
- Alembic.
- PostgreSQL.
- Redis.
- Celery or Dramatiq for background jobs.
- WebSockets for real-time communication.

Use modular backend services with clearly defined boundaries.

## G. Realtime communication

Evaluate:
- Native FastAPI WebSockets.
- Socket.IO where its additional functionality is justified.
- Redis Pub/Sub or Redis Streams for cross-instance communication.
- WebRTC for suitable peer-to-peer communication features.

Do not add multiple overlapping realtime systems without a clear reason.

## H. Secure file storage

- MinIO for campus-local object storage.
- S3-compatible cloud storage.
- Python streaming upload and download support.
- File type validation.
- File size limits.
- Malware scanning using an appropriate deployment-compatible scanner.

## I. Encryption and security

Use established cryptographic libraries and protocols.

Evaluate:
- PyNaCl / libsodium.
- Cryptography for Python.
- Platform-native secure key stores.
- Android Keystore.
- Apple Keychain and Secure Enclave where appropriate.

Use reviewed protocols for end-to-end messaging.

Do not invent encryption algorithms.

Do not claim that files are impossible to screenshot, copy or capture externally.

## J. QR and device discovery

Evaluate:
- react-native-vision-camera for mobile camera functionality.
- A maintained QR scanning library compatible with the selected platform.
- ZXing or another maintained QR decoding implementation.
- Native NFC integrations.
- Native Bluetooth Low Energy integrations.
- react-native-ble-plx or an actively maintained alternative after compatibility review.

Use QR as a universal fallback for devices that do not support the desired proximity interaction.

## K. Data visualisation and analytics

- Apache ECharts.
- Recharts.
- Nivo.

Choose one primary charting system based on actual requirements.

Charts should communicate real platform metrics, not decorative dashboard elements.

## L. Testing

Frontend:
- Vitest.
- React Testing Library.
- Playwright.

Mobile:
- Jest.
- React Native Testing Library.
- Maestro for mobile end-to-end tests.

Backend:
- Pytest.
- HTTPX.
- Factory Boy where appropriate.
- Hypothesis for property-based testing.

Security:
- OWASP ZAP.
- Bandit.
- Ruff.
- Semgrep where suitable.
- Dependency vulnerability scanning.

## M. Monitoring and production operations

- Sentry for application errors.
- OpenTelemetry for instrumentation.
- Prometheus for metrics.
- Grafana for dashboards.
- Structured JSON logging.
- Docker.
- Docker Compose.
- Caddy or Nginx.

Use a practical monitoring stack appropriate to the initial deployment size.

# 7. AUTHENTICATION AND UNIVERSITY VERIFICATION

Implement:
- University registration.
- University email verification.
- Matriculation verification.
- Secure authentication.
- Password reset.
- MFA.
- Session management.
- Device management.
- Account recovery.
- Account deletion.

Support institution-specific verification methods.

Do not assume every Nigerian university provides an accessible verification API.

Where no official integration exists, implement a controlled manual verification workflow with audit records.

# 8. DUAL IDENTITY AND ANONYMOUS ALIASES

Implement two distinct identity layers.

PRIVATE IDENTITY:
- Internal account ID.
- Real name where required.
- University.
- Matriculation reference.
- Verified email.
- Authentication records.
- Verification status.

PUBLIC IDENTITY:
- Unique alias.
- Username.
- Avatar.
- Optional biography.
- Optional faculty and department.
- Visibility settings.

Support:

1. Anonymous mode.
2. Pseudonymous mode.
3. Open identity mode.

Students must be able to change visibility without losing their connections or conversations.

Implement mutual-consent identity disclosure.

Never expose private identity fields through public profile APIs.

Anonymous participation must not be marketed as absolute untraceability.

# 9. CAMPUS CHAT

Implement:
- One-to-one messaging.
- Group messaging.
- Message replies.
- Reactions.
- Editing and deletion.
- Voice notes.
- Typing indicators.
- Optional read receipts.
- Message requests.
- Message search.
- Delivery acknowledgement.
- Blocking.
- Reporting.
- Notifications.

Use reliable message queues and offline delivery.

Private conversations should use a reviewed end-to-end encryption design.

# 10. VAULTDROP, SECURE FILE EXCHANGE

Build VaultDrop as a security-critical subsystem.

Features:
- Client-side file encryption.
- Recipient-specific permissions.
- One-time viewing.
- Expiry settings.
- Maximum viewing sessions.
- Access revocation.
- Recipient acknowledgement.
- Cryptographic erasure.
- Deletion receipts.
- Secure viewing interface.

Workflow:

1. Sender selects a file.
2. Client generates a random file encryption key.
3. File is encrypted locally.
4. Encrypted file is uploaded.
5. Recipient-specific key access is created.
6. Recipient authenticates.
7. Recipient views the document.
8. Recipient acknowledges destruction.
9. Key access is revoked or destroyed.
10. Encrypted storage objects are queued for deletion.
11. A deletion receipt is generated.

Do not store plaintext file encryption keys on the server.

Document key backups, offline copies, cache behaviour and retention policies.

Distinguish cryptographic erasure from physical storage deletion.

# 11. CAMPUSCONNECT, PROXIMITY-BASED CONNECTIONS

Build CampusConnect as a core module.

## Phone-to-phone tap and swipe

Create a distinctive experience where two students bring their phones together or perform a coordinated swipe interaction.

Implement actual communication through:
- NFC where supported.
- Bluetooth Low Energy.
- Local networking.
- QR fallback.

Features:
- Device discovery.
- Temporary pairing.
- Mutual approval.
- Alias exchange.
- Connection requests.
- Connection notifications.
- Session expiry.
- Duplicate prevention.

Do not pretend a screen swipe alone transfers information between two phones.

## QR profile sharing

Every student should have a personal QR profile-sharing function.

Features:
- My QR.
- Scan QR.
- Instant profile preview.
- Connection request.
- Accept or decline.
- Expiring QR tokens.
- Revocable QR tokens.
- QR sharing history.

QR codes must not contain private identity data, passwords, matriculation numbers or reusable authentication credentials.

## Contact sharing

Allow users to select which information to disclose:

- Alias.
- Public profile link.
- University.
- Faculty.
- Department.
- Optional phone number.
- Optional email.
- Optional social links.

Require consent before importing contacts.

Never automatically reveal private phone numbers or email addresses.

## Nearby students

Implement opt-in, temporary discovery using BLE or local networking.

Requirements:
- No continuous location tracking by default.
- No precise location exposure.
- Blocking support.
- Expiring discovery identifiers.
- Anti-scraping safeguards.
- Clear permission requests.

## Group QR invitations

Support QR invitations for:
- Courses.
- Departments.
- Faculties.
- Study groups.
- Events.

Respect membership permissions.

# 12. CAMPUS-LOCAL NETWORKING AND OFFLINE-FIRST DESIGN

Implement a hybrid architecture.

Campus Gateway:
- Local API.
- Message routing.
- Authentication validation.
- Local file transfer.
- Local storage.
- Sync management.
- Network monitoring.

Support:

CAMPUS MODE:
Students on the same supported campus LAN can use campus services without public internet.

INTERNET MODE:
Remote messaging, cloud storage and external access.

OFFLINE MODE:
Permitted cached content, drafts and queued messages.

Implement:
- Store-and-forward messaging.
- Resumable uploads.
- Incremental synchronisation.
- Conflict resolution.
- Duplicate prevention.
- Retry logic.
- Bandwidth management.

# 13. ACADEMIC COMMUNITIES

Implement:
- University groups.
- Faculty groups.
- Department groups.
- Course groups.
- Hostel groups.
- Interest communities.
- Study groups.
- Discussion threads.
- Polls.
- Moderators.
- Membership permissions.

# 14. NOTICEBOARD

Implement:
- Official announcements.
- Examination updates.
- Timetable changes.
- Deadlines.
- Events.
- Emergency notices.
- Verified publishers.
- Expiring notices.
- User notification preferences.

# 15. STUDENT MARKETPLACE

Implement:
- Textbook exchange.
- Student services.
- Accommodation listings.
- Student essentials.
- Product categories.
- Search.
- Seller profiles.
- Reporting.
- Moderation.

# 16. ACADEMIC PLANNER

Implement:
- Timetables.
- Course schedules.
- Assignment deadlines.
- Examination calendars.
- Reminders.
- Study schedules.
- Group study sessions.

# 17. STUDY ROOMS

Implement:
- Collaborative study rooms.
- Shared notes.
- Group discussions.
- Document collaboration.
- Voice and video sessions.
- Attendance.

# 18. ADMINISTRATION

Support:
- Platform administrators.
- University administrators.
- Faculty administrators.
- Department administrators.
- Community moderators.

Provide:
- User management.
- Verification management.
- Moderation.
- Reports.
- Analytics.
- Audit logs.
- Storage monitoring.
- Network monitoring.
- Security alerts.

Administrators must not have unrestricted access to end-to-end encrypted private messages.

# 19. DATABASE DESIGN

Use PostgreSQL with a normalised multi-tenant architecture.

Entities should include:

- Universities.
- Campuses.
- Faculties.
- Departments.
- Courses.
- Users.
- Private identities.
- Public profiles.
- Aliases.
- Verification records.
- Devices.
- Sessions.
- Conversations.
- Participants.
- Messages.
- Message receipts.
- Communities.
- Memberships.
- Files.
- Encryption metadata.
- Recipient permissions.
- Key lifecycle records.
- Destruction acknowledgements.
- Deletion receipts.
- Identity disclosure requests.
- Connection requests.
- QR tokens.
- Proximity sessions.
- Contact permissions.
- Marketplace listings.
- Events.
- Reports.
- Moderation actions.
- Audit logs.

Use UUIDs, foreign keys, indexes, unique constraints and migrations.

Enforce strict tenant isolation.

# 20. API DESIGN

Use versioned APIs.

- /api/v1/auth/
- /api/v1/users/
- /api/v1/profiles/
- /api/v1/identity/
- /api/v1/universities/
- /api/v1/conversations/
- /api/v1/messages/
- /api/v1/communities/
- /api/v1/vaultdrop/
- /api/v1/files/
- /api/v1/campusconnect/
- /api/v1/campusconnect/qr/
- /api/v1/campusconnect/nearby/
- /api/v1/campusconnect/contacts/
- /api/v1/campusconnect/connections/
- /api/v1/notifications/
- /api/v1/marketplace/
- /api/v1/events/
- /api/v1/admin/
- /api/v1/sync/

Provide OpenAPI documentation, validation, pagination, error handling, authentication, rate limiting and idempotency.

# 21. SECURITY AND DATA PROTECTION

Follow OWASP secure development guidance.

Address:
- Authentication.
- Authorisation.
- Encryption.
- Tenant isolation.
- Secure file validation.
- Malware scanning.
- Session revocation.
- API abuse.
- Rate limiting.
- Audit logging.
- Incident response.
- Backup security.
- Retention.
- Data deletion.

Design for compliance with the Nigeria Data Protection Act and applicable international privacy requirements.

# 22. TESTING

Use automated testing throughout development.

Test:
- Registration.
- University verification.
- Alias uniqueness.
- Identity confidentiality.
- Messaging.
- Group permissions.
- Offline synchronisation.
- File encryption.
- Key revocation.
- Cryptographic erasure.
- QR expiry.
- QR replay prevention.
- NFC fallback.
- Bluetooth permission denial.
- Duplicate connection requests.
- Contact consent.
- Blocked-user discovery prevention.
- Multi-tenant isolation.
- Interrupted file transfers.

No feature should be marked complete without test evidence.

# 23. PROJECT STRUCTURE

Use a maintainable monorepo structure.

k**ampuzen/**
- apps/
  - web/
  - mobile/
- backend/
  - app/
    - auth/
    - identity/
    - messaging/
    - communities/
    - vaultdrop/
    - campusconnect/
    - universities/
    - notifications/
    - marketplace/
    - admin/
    - sync/
  - tests/
- packages/
  - ui/
  - shared-types/
  - design-tokens/
- infrastructure/
  - docker/
  - campus-server/
  - cloud/
- docs/
- scripts/
- docker-compose.yml
- README.md

Correct the folder naming to use `kampuzen/` consistently in the actual repository.

# 24. DOCUMENTATION

Maintain:

- README.md
- PRODUCT_REQUIREMENTS.md
- SYSTEM_ARCHITECTURE.md
- BRAND_GUIDELINES.md
- UI_DESIGN_SYSTEM.md
- DATABASE_SCHEMA.md
- API_DOCUMENTATION.md
- SECURITY_ARCHITECTURE.md
- VAULTDROP_THREAT_MODEL.md
- CAMPUSCONNECT_SPECIFICATION.md
- OFFLINE_SYNC_DESIGN.md
- DEPLOYMENT_GUIDE.md
- ENVIRONMENT_VARIABLES.md
- TESTING_GUIDE.md
- CHANGELOG.md

# 25. DEVELOPMENT PHASES

PHASE 0:
Repository inspection, requirements, product architecture, brand identity and threat modelling.

PHASE 1:
Design system, authentication, university verification, dual identity and aliases.

PHASE 2:
Private messaging, group messaging and communities.

PHASE 3:
VaultDrop encryption and secure file exchange.

PHASE 4:
Campus-local networking and offline synchronisation.

PHASE 5:
CampusConnect, NFC, BLE, QR and contact sharing.

PHASE 6:
Noticeboard, marketplace, academic planner and study rooms.

PHASE 7:
Administration, monitoring, security review and deployment.

After every phase:
- Run automated tests.
- Fix defects.
- Review security.
- Update documentation.
- Report completed work.
- Identify outstanding work.

# 26. IMMEDIATE EXECUTION INSTRUCTION

Begin with Phase 0.

First inspect the repository and existing development environment.

Then produce:

1. Product requirements.
2. Brand strategy.
3. Original logo concepts and final vector design direction.
4. UI design system.
5. System architecture.
6. Database entity relationship diagram.
7. Folder structure.
8. API specification.
9. VaultDrop threat model.
10. CampusConnect technical design.
11. Offline synchronisation design.
12. Development roadmap.
13. Deployment strategy.

After approval of the architecture, implement the first working vertical slice:

- Registration.
- University verification workflow.
- Anonymous alias creation.
- Authenticated student profiles.
- Profile privacy settings.

Do not attempt to build every module in one operation.

Do not use fake data to claim that functionality is complete.

Do not invent security guarantees.

Do not use generic AI-generated design patterns.

Prioritise real functionality, product quality, security, accessibility, maintainability and a distinctive visual identity.

**The final product should look and behave like a carefully designed technology company built KAMPUZEN for real university students, not like an AI tool generated a dashboard from a prompt.**