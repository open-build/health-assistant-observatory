# AI self-review — issue #1

AI-assisted: scaffold adaptation, synthetic reference schema/data, reporting/UI, tests and documentation. Human understanding and approval remain pending.

Scope: prototype plus open architecture proposal; not a production health-data service. Main risks: draft metric semantics, narrow synthetic vocabulary, no authorization or durable storage, team profiles not yet implemented. The open exchange envelope is a proposal separate from the demo physical SQL schema; no ingestion endpoint claims to accept it.

Validation: 13 backend/contract tests cover source uniqueness, participant filtering, many-to-many fan-out, aggregation/units, dates, CSV parity, HTML fragments and contract provenance/timezone requirements. Wiki internal links, manifest and shell syntax checked. Robot/Docker acceptance results are recorded on the PR. Do not mark human checkboxes complete automatically.

Human review: assess metric grain and aggregation, role assignments, schema evolution and proposed deployment/privacy boundaries. Confirm intended collaboration wording with partner organizations before representing participation as formal endorsement.
