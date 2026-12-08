# Health Assistant Observatory — collaboration wiki

An open-source reporting foundation for health, performance and recovery across human body systems. Python backend and HTMX frontend live together in each tool repository.

**Status:** architecture proposal and working synthetic-data prototype. Team hosting, real-data ingestion, authorization and clinical use are not implemented.

## Start here

- [Product Labs backlog and build record](Product-Labs.md): authoritative planning, traceability and ForgeAppHelp integration

- [Architecture](Architecture.md): service boundaries and deployment-independent contracts
- [Open data contracts](Data-Contracts.md): fact grain, units, provenance, evolution and glossary
- [Deployment profiles](Deployment-Profiles.md): individual, on-premises and cloud
- [Contributing across teams](Contributing.md): ownership, RFCs, reviews and releases
- [Governance and collaboration](Governance.md): participant rights and organization roles
- [Tutorial: first local report](Tutorial-First-Report.md)
- [Tutorial: proposing a data adapter](Tutorial-Adapter.md)
- [Videos and instructional posts](Learning-Index.md)
- [Roadmap and acceptance gates](Roadmap.md)

## Documentation policy

This is the central ecosystem wiki. Reviewed source lives in `docs/wiki/` of `open-build/health-assistant-observatory`; other tool repositories link here for shared standards and keep implementation-specific runbooks with their code. Do not maintain competing copies of shared schemas or contribution policy.

Wiki pages are Markdown, portable between GitHub Wiki, repository browsing and an on-premises documentation host. Relative `.md` links are canonical in source; the wiki publication script rewrites them for GitHub Wiki. Shared schema releases are versioned alongside this repository initially. If independent adoption warrants it, a dedicated contract repository is an RFC decision, not a prerequisite.

Tutorial authors include prerequisites, exact commands, expected results, synthetic fixtures, troubleshooting, supported versions and a review date. Videos must have captions and a text equivalent. No real patient or athlete records belong in tutorials, issues, recordings or test fixtures.

Maintainers publish approved pages from the default branch; contributors use PRs. Documentation-only changes do not bypass technical or data-governance review when they change contracts.
