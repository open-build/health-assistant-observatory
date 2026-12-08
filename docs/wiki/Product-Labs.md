# Product Labs: backlog and build record

Product Labs (https://productlabs.app, formerly labs.buildly.io) is the canonical backlog and build system of record for Observatory. Organization: `aa522e97-0e3c-4241-9f2b-a0ea82abb7f4`. Product: [`923bd189-f1c2-4070-9696-fa3f32b77121`](https://labs.buildly.io/products/923bd189-f1c2-4070-9696-fa3f32b77121/edit). An organization ID must never substitute for the product ID.

## Record ownership

| Record | Canonical location | Required links |
|---|---|---|
| Outcomes, priorities, owners, acceptance criteria, milestones | Product Labs | GitHub issues/PRs and relevant wiki pages |
| Implementation, tests, reviews and releases | GitHub | Product Labs product and item IDs |
| Shared architecture, contracts, tutorials and contribution policy | Central wiki, reviewed in this repository | Product Labs decisions and implementation PRs |
| Detailed implementation decisions | Repository ADRs | Product Labs decision summary and affected contracts |

For each feature, create or select a Product Labs item before implementation. Include outcome, scope, accountable owner, contributing teams, dependencies, acceptance criteria, contract versions and documentation impact. Link the item from the GitHub issue and PR. Record review decisions, validation evidence, release version and remaining work back in Product Labs before marking it complete. Cross-repository initiatives use one parent item and a linked child item per tool; do not duplicate independent backlogs in each organization.

Product Labs is required for coordinated project work, but is not a runtime dependency for local reports. If unavailable, keep a clearly marked pending-sync record in the GitHub issue with the intended product/item mapping and reconcile it before closing the work. Never silently treat an unsynchronized item as complete.

## Bootstrap backlog

1. Foundation: review architecture, schema grain and synthetic reporting prototype; GitHub issue #1 and PR #2.
2. Open contracts: approve vocabulary, units, provenance, corrections and compatibility fixtures.
3. Local persistence: migrations, explicit import, deduplication, export and backup/restore acceptance tests.
4. Team deployment: tenant isolation, identity, authorization, audit, retention and restore tests.
5. Source adapters: one reviewed mapping and synthetic fixture set per source.
6. Research and evidence: citation provenance, evidence grading and qualified review workflow.
7. Contributor education: publish central wiki, captioned walkthrough videos and cross-repo onboarding.
8. Product Labs integration: establish product ID, verify API contracts, link backlog and evaluate the help assistant.

## ForgeAppHelp integration

Upstream: https://github.com/Buildly-Marketplace/ForgeAppHelp, reviewed revision `e6472ab94d48e7db78442e6f1565f32fb5601e2f`.

The repository provides a Python adapter in `src/productlabs.py` for the documented issue submission protocol, preserving the Python/HTMX stack. This is protocol compatibility, not installation of the TypeScript SDK or a completed conversational assistant. It sends `X-Product-ID` and `X-API-Key` to the upstream documented HTTPS issue endpoint. Credentials are supplied by the caller from server-side secrets; they must never reach templates, browser storage, public repositories or logs. No automatic screenshots, logs, health data, notes or network capture are attached.

The adapter is not connected to a public submission route. Before exposing a team UI, add authentication, authorization, CSRF protection, rate limits, explicit payload preview and consent. Use a dedicated product-scoped credential where supported. Do not forward the organization-wide credential to deployed clients. Do not automatically retry submissions: a timeout can occur after the server has already created an item.

## Connection status

Authenticated issue listing and creation succeeded on December 8, 2026 using the supplied product ID. The live API returns created IDs in `data.uuid`; the Python adapter supports this envelope as well as the upstream SDK's flat response shape. Swagger still redirects to browser sign-in. The public assistant UI and broader task/status synchronization remain unimplemented. Credentials were supplied in memory and not committed.

## Remote item mapping

| Workstream | Product Labs issue UUID | GitHub tracker |
|---|---|---|
| Foundation architecture and reporting prototype | `f54da636-2ae6-4172-b951-98dbbfc0731c` | [Issue #1](https://github.com/open-build/health-assistant-observatory/issues/1) |
| Open data contracts and vocabulary | `b64f8a3c-6f45-47ee-ba6e-ed79fe1fc7d1` | [Issue #3](https://github.com/open-build/health-assistant-observatory/issues/3) |
| Local persistence and independent-user deployment | `cc9d4410-cf03-46d0-a550-f03a4ec665d2` | [Issue #4](https://github.com/open-build/health-assistant-observatory/issues/4) |
| Team deployment on premises and in cloud | `ee96ffe0-33d4-4d18-ae13-db03fd31b8e9` | [Issue #5](https://github.com/open-build/health-assistant-observatory/issues/5) |
| Source adapter contribution framework | `bea3b614-9280-46a4-8ffc-61579887308b` | [Issue #6](https://github.com/open-build/health-assistant-observatory/issues/6) |
| Research and evidence review workflow | `7c30d315-5164-49f5-940d-e63a68f5f94b` | [Issue #7](https://github.com/open-build/health-assistant-observatory/issues/7) |
| Central wiki and contributor education | `3551a7ae-0054-46e4-bac5-8f0296eb02ba` | [Issue #8](https://github.com/open-build/health-assistant-observatory/issues/8) |
| Product Labs and ForgeAppHelp integration | `1f23f634-166e-4e68-9d05-6c2ef49038c4` | [Issue #9](https://github.com/open-build/health-assistant-observatory/issues/9) |

## Lightweight GitHub tracking

For each Labs feature, issue or punchlist item selected for development, create one GitHub issue with the same title, a one-sentence description, the Labs link and its stable item ID and type. Reuse an existing tracker when the ID already appears; do not create duplicates. Keep scope, acceptance criteria, priorities and punchlist detail in Labs. GitHub carries implementation PR links and review evidence. Use verified item-specific links when available; current trackers use the verified product URL plus the issue UUID.

The initial eight records are Labs issues representing feature workstreams; separate feature and punchlist records have not been provisioned. This mapping is maintained manually; automatic synchronization is not implemented.
