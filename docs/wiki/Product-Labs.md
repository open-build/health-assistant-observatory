# Product Labs: backlog and build record

Product Labs (https://productlabs.app, formerly labs.buildly.io) is the canonical backlog and build system of record for Observatory. Organization: `aa522e97-0e3c-4241-9f2b-a0ea82abb7f4`. The product ID remains to be discovered or created; an organization ID must never substitute for it.

## Record ownership

| Record | Canonical location | Required links |
|---|---|---|
| Outcomes, priorities, owners, acceptance criteria, milestones | Product Labs | GitHub issues/PRs and relevant wiki pages |
| Implementation, tests, reviews and releases | GitHub | Product Labs product and item IDs |
| Shared architecture, contracts, tutorials and contribution policy | Central wiki, reviewed in this repository | Product Labs decisions and implementation PRs |
| Detailed implementation decisions | Repository ADRs | Product Labs decision summary and affected contracts |

For each feature, create or select a Product Labs item before implementation. Include outcome, scope, accountable owner, contributing teams, dependencies, acceptance criteria, contract versions and documentation impact. Link the item from the GitHub issue and PR. Record review decisions, validation evidence, release version and remaining work back in Product Labs before marking it complete. Cross-repository initiatives use one parent item and a linked child item per tool; do not duplicate independent backlogs in each organization.

Product Labs is required for coordinated project work, but is not a runtime dependency for local reports. If unavailable, keep a clearly marked pending-sync record in the GitHub issue with the intended product/item mapping and reconcile it before closing the work. Never silently treat an unsynchronized item as complete.

## Bootstrap backlog (pending remote creation)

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

The supplied Swagger URL redirects to browser sign-in, including with the API key header. No Product Labs product or work item has been created, and live submission is not verified. A direct OpenAPI document or authenticated documentation access and a product ID are needed to finish provisioning and verify response schemas. The adapter uses the endpoint documented by ForgeAppHelp on the former domain; redirects are deliberately rejected to prevent forwarding credentials to another host. Confirm the supported production API host before enabling it.
