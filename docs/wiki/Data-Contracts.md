# Open data contracts

Contract version: **0.1.0 draft**. Machine-readable observation contract: `schemas/v0.1/observation.schema.json`. Reference physical model: `src/schema.sql`. Fixture: `examples/observation.json`. This is an open project vocabulary, not a claim of FHIR, OMOP or other standards conformance.

## Fact grain and glossary

| Entity | Grain / meaning |
|---|---|
| Observation | One value for one participant, metric, source record and interval; never a mixed-unit catch-all |
| Participant | Pseudonymous subject key. Direct identity belongs in a separate protected system, not report dimensions |
| Date | Calendar day derived under a documented attribution/timezone rule |
| Source | Device, application, lab, clinician system or self-report source, including version/protocol |
| Metric | Stable semantic code, unit, definition, domain, method and permitted aggregation |
| Body system | Descriptive classification; many-to-many with metrics; not a diagnosis |
| Context | Rest, sleep, session, exercise, recovery phase, encounter or other measurement context |
| Document | One note/advice record with author role, source and date; text is not a numeric observation |
| Evidence | One cited research/guideline item with type, review status and limitations |

Reference dimensions are `dim_participant`, `dim_date`, `dim_source`, `dim_metric`, `dim_body_system`, `dim_context`. `fact_observation` links their surrogate/stable keys. `bridge_metric_system` maps metrics to multiple systems. `fact_document` and `fact_evidence` preserve separate grains, connected through `bridge_document_evidence`.

## Rules for adapters and ingestion

- Timestamp strings include a timezone. Store normalized UTC instants plus the original timezone/offset in provenance. Define whether sleep is attributed to the start day or wake day; the demo uses wake day.
- Interval end must not precede start. Validate this semantically after JSON Schema validation.
- Preserve original value and unit, source record ID, source version, adapter version, observed method and ingestion timestamp. Every unit conversion records the conversion/version; do not silently map non-equivalent measurements.
- Use source + participant + external record + metric as the idempotency key. Multiple sensors may legitimately observe the same instant; do not deduplicate only on timestamp.
- Corrections append a revision linked to the prior record; deletion/withdrawal propagates to derived reports according to the participant's applicable policy. Revision/correction workflows are planned, not implemented by the demo schema.
- Missing is missing, never zero. Store explicit quality (`measured`, `estimated`, `self_reported`, `synthetic`) and eventually missingness reason and uncertainty. Do not convert a qualitative note into a measured value.
- Physiological plausibility checks must be metric-specific and expert-reviewed. They flag records, not silently discard unusual values.
- Patient-generated advice, clinician-authored instructions, AI summaries and research evidence must remain distinct. Publication or model confidence does not confer clinical approval.

## Aggregation contract

Metric definitions specify sample grain, compatible units and method, weighting and allowable operations. The reference demo has daily sample means and sums of non-overlapping running sessions. A sample mean is not a time-weighted mean, and nightly sleep means are not total sleep. No aggregation across participants or devices is provided by default.

Never sum across a body-system bridge. Use an existence filter or de-duplicated fact keys. Do not average HRV methods such as RMSSD and SDNN together. A cross-source comparison must show both sources and methods, not manufacture a combined score.

## Team scope (proposed)

A team production schema introduces tenant/project scopes and consent/grant references. Unique constraints and foreign keys must include scope where required, and policy must apply before aggregation, not just hide rows in the UI. Keep organization membership separate from participant identity. Teams and universities need explicit approved study/project scope; joining an organization does not grant access to its participants' records.

## Evolution and interoperability

Use semantic versions. Backward-compatible optional fields are minor changes; changed metric meaning, unit, required fields or fact grain require a major contract version. Never reuse a metric code with a new meaning. Support a declared version matrix and publish migration examples and changelogs. Adapters declare accepted input and emitted contract versions.

Each schema PR includes: rationale, synthetic examples, validation tests, consumer compatibility assessment, migration plan and data-governance review. Domain maintainers review measurement semantics. Standards mappings (FHIR Observation/DocumentReference, UCUM units, LOINC, OMOP or wearable vendor formats) require explicit mapping tables and license/conformance review before any compatibility claim.
