# Contributing across teams and repositories

## Common workflow

1. Choose or create a Product Labs item with outcome, scope, owner and acceptance criteria, then link its product/item IDs from the GitHub issue. Follow [the system-of-record policy](Product-Labs.md), including pending-sync handling when access is unavailable.
2. For shared schemas, deployment boundaries or data use, propose an RFC before implementation. Document alternatives and affected consumers.
3. Create a focused branch and draft PR referencing the issue. Include AI assistance disclosure, tests, docs and migration impact.
4. Run unit/contract tests and the Forge Robot suite. Generate required Marketplace screenshots from synthetic fixtures.
5. Request reviews from the component maintainer and relevant domain/data steward. A contributor cannot substitute AI self-review for human confirmation.
6. Merge after required checks and human review. Publish release notes and update the central wiki for shared changes.

## Team workstreams

| Workstream | Deliverables | Required counterpart |
|---|---|---|
| Data contracts | Schemas, vocabulary, examples, compatibility suite | Reporting + domain reviewer |
| Source adapters | Source mapping, fixtures, provenance, idempotency | Contract steward + source owner |
| Reporting/UI | Accessible reports, aggregation definitions, export parity | Domain reviewer + data policy owner |
| Platform | Local/on-prem/cloud packaging, migrations, restore | Security and operations reviewers |
| Research/evidence | Citation metadata, review procedures, limitations | Qualified research/domain reviewer |
| Education | Wiki tutorials, recordings, onboarding | Technical maintainer |

Ownership is by component, not by employer. Open Build, Buildly and DrunR are collaboration stakeholders identified by the project owner. Universities, startups and athletic organizations are intended contributor groups; do not list unnamed organizations as committed partners or invent individual maintainers.

## Cross-repository rules

Each independently deployable tool has one repository containing backend, HTMX frontend, `BUILDLY.yaml`, startup script, tests and operations docs. Shared schemas have one canonical release source. Consumers pin contract versions and run compatibility fixtures. A cross-repo change includes a dependency checklist and consumer PR links; release producers before consumers only when backward compatibility is demonstrated.

Use `schemas/`, `src/`, `tests/`, `docs/wiki/`, `devdocs/` and `ops/` consistently. `devdocs/` stores implementation records, feature briefs and reviews; the central wiki provides the contributor/user entry point. The template's `.ai/` and `ops/standards/` policies remain applicable. Do not check real records, secrets or private partner data into any repository.

## Reviews and maintainers

Bootstrap ownership starts with the repository owner. Component owners, review groups and escalation contacts must be nominated by the participating organizations and accepted publicly. Until then, CODEOWNERS should not name invented teams. Require two perspectives for contract/semantic changes: implementer-independent technical review and a domain/data steward review. Configure branch protections once actual reviewer accounts are assigned.

Report vulnerabilities privately using the repository security reporting channel when configured; otherwise contact the repository owner privately. Do not disclose personal data or exploitable details in public issues.
