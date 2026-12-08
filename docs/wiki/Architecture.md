# Architecture

Status: proposed, with a synthetic local reference slice implemented under issue #1.

## Design principles

- One deployable tool per repository: Python application, HTML/HTMX templates, tests, operations and tool-specific docs together.
- Open, versioned data contracts connect tools; database internals are not a shared integration API.
- Individuals can run a complete local installation. On-premises and cloud installations use the same application and contracts with different storage, identity and operations profiles.
- Preserve provenance before analysis. A measurement, an inferred estimate, advice and a research finding are different types of information.
- Raw text, participant identities and permissions must not become accidental analytics dimensions visible to everyone.

## Logical boundaries

```mermaid
flowchart LR
  Sources[Wearables / clinical exports / training logs / journals] --> Adapters[Source adapters]
  Adapters --> Intake[Validation + quarantine + provenance]
  Intake --> Warehouse[Dimensional observation store]
  Intake --> Documents[Documents and evidence store]
  Warehouse --> Reports[Reporting service]
  Documents --> Reports
  Reports --> UI[Server-rendered HTML + HTMX]
  Reports --> Exports[Versioned APIs and exports]
  Identity[Identity / consent / policy enforcement] -.-> Intake
  Identity -.-> Reports
```

| Boundary | Responsibility | Initial placement |
|---|---|---|
| Adapter | Map a source's payload to versioned canonical records; preserve identifiers and original units | Proposed adapter interface in Observatory; separate repo only for an independently deployable tool |
| Intake | Validate contract, record lineage, reject/quarantine invalid batches, idempotency | Planned; no upload or live connector in prototype |
| Warehouse | Numeric observations with dimensions and documented aggregation | SQLite synthetic reference implemented |
| Documents/evidence | Notes, advice, citations, authorship, review state | Tables defined; synthetic training note displayed; evidence workflow planned |
| Reporting | Filter, aggregate compatible samples, retain source and participant boundaries | Implemented for synthetic records |
| UI | Accessible HTML with HTMX fragments; no npm requirement | Implemented |
| Policy | Enforce tenant/project/participant scope before query or export | Planned, prerequisite to shared deployments |

Keep the first production tool modular within one Python app. Split a component into a new tool repository when it has independent ownership, deployment or release requirements; do not start with distributed microservices merely to give teams separate folders.

## Current implementation

Flask + Jinja serves full pages and HTMX fragments. Waitress serves the local application. SQLite initializes deterministic synthetic data per request; no data persists and no real data can be uploaded. Six metric definitions demonstrate health, performance and recovery. Reports group by metric and source, within one selected participant. A metric-to-body-system bridge is queried through `EXISTS` to avoid fan-out.

The current app has no login, tenant isolation, consent enforcement, encryption-at-rest implementation, background jobs or live integrations. It must not be represented as production-ready for sensitive data.

## Proposed production path

1. Introduce versioned intake and migrations with an explicit storage abstraction.
2. Local: SQLite and local document storage, local identity/unlock design reviewed against the threat model.
3. Team: PostgreSQL and scoped object storage, identity via an organizational provider or Buildly Core integration; policy enforced server-side on all reads, writes and exports.
4. Background ingestion workers only when source volume requires them. Jobs must carry tenant and consent scope, schema version and idempotency keys.
5. Optional AI services, including BabbleBeaver, consume authorized excerpts through explicit contracts. AI-generated claims remain attributed, versioned and reviewable; they do not overwrite measurements.

Deployment does not change schema semantics. Local users should be able to export portable records and import them into an authorized team deployment without losing units, timestamps, corrections or lineage. This migration path requires tests before release.
