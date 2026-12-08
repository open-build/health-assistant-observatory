# Roadmap and acceptance gates

## Phase 0 — shared foundation (current draft)

Deliver architecture, wiki, open draft contract, synthetic reference dashboard, tests, manifest and contributor process. Gate: maintainers review architecture and metric semantics; actual component owners are nominated. No real data or team access.

## Phase 1 — independent local users

Implement durable local storage, versioned migrations, validated file ingestion, source mapping registry, correction history, export/import, deletion and restore. Start with a single reviewed source format and publish its contract fixtures. Gate: lossless round-trip and duplicate/correction tests; reviewed local-data threat model; clear packaging and uninstall behavior.

## Phase 2 — on-premises teams

Implement PostgreSQL/object storage, organizational identity, project roles, participant grants, audit, retention/withdrawal and tenant isolation. Gate: adversarial cross-scope tests, restore drill, operator runbooks, security/data-steward sign-off. Buildly Core integration is a candidate, not an existing capability.

## Phase 3 — cloud teams

Package the same app with managed storage and identity, deployment health probes, migrations, monitored backups and regional data controls. Gate: parity with on-premises acceptance suite; cost and incident ownership; export/exit procedure.

## Phase 4 — evidence and advanced analysis

Add structured clinical context and research metadata, reproducible analysis definitions, quality/missingness reporting and optional reviewed AI assistance. Study nutrition, exercise and recovery methods with traceable citations and limitations. Gate: qualified domain review and evaluation; never equate published studies or AI confidence with clinical approval.

## Collaboration backlog

Nominate workstream owners; agree contract RFC review cadence; identify the first local-user source and first team deployment partner; define research/data-sharing protocols; record onboarding videos; configure branch protection and accepted reviewer groups. Do not publish proposed organizations as signed partners.
