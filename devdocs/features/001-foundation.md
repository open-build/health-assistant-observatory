# Foundation — issue #1

Work item: https://github.com/open-build/health-assistant-observatory/issues/1
Status: draft implementation for review. Created: 2026-12-08.

The user authorized a new open-source Python/HTMX repository based on ForgeAppTemplate, confirmed the name and owner, and requested multi-organization architecture and centralized documentation. This draft implements synthetic reporting and proposes the shared architecture; no production data/security rollout or merge is authorized by this record.

Acceptance: one repo for the tool, retained Forge operations/testing/manifest; explicit metric/unit/provenance grain; body-system filtering without fan-out; participant-specific reports and exports; central wiki, open draft observation schema, deployment profiles and contributor guidance.

AI assistance: scaffolding, reference SQL/data, report handlers, templates, tests and documentation drafts. Human architecture/domain/security review is pending, not asserted. No auth, encryption or live integration was implemented. The schema is a new synthetic prototype, not a migration of existing records.

Validation records belong in the draft PR and `devdocs/reviews/001-foundation.md`.
