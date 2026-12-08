# Governance and collaboration

This is a proposed governance charter for Health Assistant Observatory, an open-source Health Assistant ecosystem project collaborating with Open Build, Buildly and DrunR, and inviting health-science universities, startups, sporting teams and other organizations.

## Decision rights

- **Repository maintainers:** releases, technical quality, contributor onboarding and issue triage.
- **Contract stewards:** schema stability, vocabulary ownership and compatibility.
- **Domain reviewers:** measurement definitions, aggregation and the distinction between evidence and recommendations.
- **Data stewards:** data-use scope, retention, consent/withdrawal requirements and research protocol constraints.
- **Deployment operators:** identity integration, key/secret handling, backups and incident response.

These are roles to fill, not assertions that staff are appointed. Record nominations and accepted responsibilities in an issue. No organization receives unilateral access to participant data by contributing code.

## Data rights and research

Open-source code does not make health data open. Contributors retain the ability to review and reuse code under MIT; datasets carry separate permissions, licenses and participant obligations. Only deliberately public synthetic fixtures are stored here. Real data exchange requires an approved purpose, scoped access and documented retention/withdrawal behavior.

Research participation and athletic/employment evaluation need separate governance. A coach, researcher or developer role must not imply clinical authority or access to all participants. Aggregate reporting must address small-cohort disclosure and re-identification before release; aggregation alone is not anonymization.

## Decisions and disputes

Use public RFCs for architecture and schema changes, with affected consumer teams notified and a stated review window. Document minority concerns and final rationale in an ADR. Data-policy disputes remain blocked for sensitive-data rollout until the responsible stewards resolve them. Use synthetic data to continue technical work independently.

## Licensing

The reference application retains ForgeAppTemplate's MIT license and attribution. Dependencies retain their own licenses, including the vendored HTMX license. No contributor agreement, trademark permission, university affiliation or data license is implied. Any proposed license change requires an explicit maintainer decision.
