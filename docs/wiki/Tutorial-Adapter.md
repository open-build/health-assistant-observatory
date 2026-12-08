# Tutorial: proposing a source adapter

Audience: wearable, sports, clinical-data and research contributor teams. Reviewed: 2026-12-08. This is a design tutorial; a production adapter SDK is not yet implemented.

1. Open an issue naming the source, owner, supported format/version and permitted data use. Use synthetic records.
2. Build a field mapping: participant key, metric/method, original unit, interval/timezone, external record ID and quality.
3. Copy `examples/observation.json`; make a fictional source record and validate its intended mapping against `schemas/v0.1/observation.schema.json`.
4. Document conversions, missing fields, duplicate events, corrections, out-of-order timestamps and timezone transitions. Do not map incompatible measurement methods to the same metric code.
5. Propose contract tests: repeated imports create no duplicates; corrections retain history; unknown units are quarantined; one tenant's batch cannot reference another tenant's participant.
6. Submit mapping and fixtures for contract-steward and domain review before adding live credentials or downloading real records.
7. Implement only against a reviewed ingestion interface. Publish the adapter's supported contract versions and a change log with its tool release.

Completion means another team can reproduce the mapping using fictional input and understand every derived field. It does not mean the source is clinically validated or all source terms allow redistribution.
