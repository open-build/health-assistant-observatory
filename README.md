# Health Assistant Observatory

Open-source reporting for health, performance and recovery across human body systems. A Health Assistant ecosystem project collaborating with Open Build, Buildly and DrunR, with participation pathways for researchers, health-science universities, startups and athletic organizations.

**Status: 0.1 synthetic-data prototype and architecture proposal.** Real data imports, durable storage, team access and on-prem/cloud production deployment are planned. Do not load sensitive data into this prototype.

## What we are building

Observatory brings health, performance and recovery information into an open reporting model: wearable measurements, appointments and clinician notes, training sessions, recovery metrics, health advice and supporting research. A star-schema approach connects observations to participants, time, sources, metrics, context and human body systems, while preserving provenance, units and measurement definitions. The goal is to make reports reproducible and comparable without flattening different measurements into misleading scores.

The intended deployment options are a local installation for an independent user, an on-premises installation for an organization, and cloud hosting for teams. The current prototype demonstrates reporting with synthetic data; persistence, real-source integrations and team deployment remain roadmap work.

## The ecosystem and collaborators

- **[Health Assistant](https://github.com/open-build/health-assistant-web)** is the wider ecosystem for personal health tracking and conversations with care providers. Observatory is its reporting and analysis project, with open contracts intended to support future integrations across tools.
- **[Open Build](https://www.open.build)** supports the project through its developer community and collaboration around research, data and open-source development. The repository lives in the Open Build organization.
- **[Buildly](https://www.buildly.io)** provides the Forge development approach, [Marketplace](https://collab.buildly.io/marketplace/) ecosystem and [ForgeAppTemplate](https://github.com/Buildly-Marketplace/ForgeAppTemplate) foundation. [Product Labs](https://productlabs.app) is our backlog and build system of record.
- **DrunR** is a collaboration stakeholder bringing the performance, sports and recovery use cases into the product's scope. Source adapters and application integrations are planned, not yet implemented.

We welcome contributions from health-science universities, health startups, researchers, sporting and athletic teams, and other organizations. Participation can include code, schema design, domain review, synthetic fixtures, documentation and research methods. Specific institutional partnerships and workstream owners will be documented when agreed; contributing code does not grant access to participant data.

## How we build

Each independently deployable tool keeps its Python backend, server-rendered HTML/HTMX frontend, tests, operations files and implementation documentation in one repository. Observatory starts as a modular monolith with open, versioned exchange contracts. Shared schema changes use RFCs, compatibility fixtures and technical/domain review so different teams can build adapters and reports against the same definitions.

Our workflow connects three records:

1. **[Product Labs product and backlog](https://labs.buildly.io/products/923bd189-f1c2-4070-9696-fa3f32b77121/edit):** outcomes, priorities, owners, acceptance criteria and build decisions. Eight foundation work items have been created; their IDs are recorded in [the Product Labs integration guide](docs/wiki/Product-Labs.md).
2. **GitHub issues and pull requests:** implementation, tests, review evidence and releases, linked to the relevant Product Labs item. AI-assisted contributions disclose that assistance and require human review.
3. **The central wiki:** shared architecture, contracts, deployment guidance, contributor onboarding and instructional material, maintained through reviewed changes in this repository.

The project includes a server-side Python adapter for the issue-submission protocol documented by [ForgeAppHelp](https://github.com/Buildly-Marketplace/ForgeAppHelp). Product Labs issue creation and retrieval have been verified. Automatic synchronization and a public assistant UI are not implemented. Local reporting does not require a Product Labs account or network connection.

### Open models and future analysis

The broader Health Assistant direction includes open-source and open-weight model options, local execution where practical, and optional bring-your-own-token access to paid providers. We plan to explore [Open Build's BabbleBeaver](https://github.com/open-build/BabbleBeaver) integration for that choice of providers. Observatory does not yet run or integrate an AI model.

Future analysis should help explore nutrition, exercise, recovery and general health methods using traceable research, reproducible calculations and qualified review. Model output, research evidence and clinical approval must remain distinct. Code, model weights and datasets each have their own licenses and access conditions.

## Roadmap

| Phase | Planned outcome | Acceptance focus |
|---|---|---|
| **0 — shared foundation (current)** | Synthetic dashboard, draft open schema, architecture and contribution process | Human review of architecture and metric semantics; nominate maintainers |
| **1 — independent local users** | Durable storage, migrations, validated imports, correction history, export and restore | Round-trip, deduplication and restore tests; reviewed local-data handling |
| **2 — on-premises teams** | Shared storage, organizational identity, scoped access, audit and retention | Tenant-isolation tests, restore drills and operator runbooks |
| **3 — cloud teams** | Deployment packaging, monitored backups and regional controls | Parity with on-premises checks, operational ownership and data-exit procedures |
| **4 — evidence and analysis** | Structured research context, reproducible analyses and optional reviewed AI assistance | Citation provenance, quality/missingness reporting and qualified domain evaluation |

See [the detailed roadmap and acceptance gates](docs/wiki/Roadmap.md). This is a staged plan rather than a dated delivery commitment. Product Labs tracks the actionable work and dependencies.

## Central wiki and learning library

Start with [the collaboration wiki source](docs/wiki/Home.md). Reviewed Markdown in `docs/wiki/` is the canonical documentation source; publication to GitHub Wiki requires its initial setup and a reviewed default-branch release. Other tool repositories should link to these shared standards rather than maintain competing copies.

The wiki is organized around:

- [Architecture](docs/wiki/Architecture.md), [open data contracts](docs/wiki/Data-Contracts.md) and [deployment profiles](docs/wiki/Deployment-Profiles.md).
- [Cross-team contribution guidelines](docs/wiki/Contributing.md), [governance](docs/wiki/Governance.md) and [Product Labs traceability](docs/wiki/Product-Labs.md).
- Instructional posts for [a first local report](docs/wiki/Tutorial-First-Report.md) and [proposing an adapter](docs/wiki/Tutorial-Adapter.md).
- A [learning library](docs/wiki/Learning-Index.md) planned to include captioned video walkthroughs, text equivalents and team onboarding. Current video material consists of outlines, not published recordings.

**Join the build:** visit the [Open Build GitHub organization](https://github.com/open-build) and request an invitation from the maintainers by opening an issue in this repository. Include your GitHub handle, interests and the work item you would like to help with. Membership is granted by organization maintainers; public issue discussion and pull requests are welcome while your request is reviewed.

Browse the [GitHub work queue](https://github.com/open-build/health-assistant-observatory/issues) or the [Labs-to-GitHub item mapping](docs/wiki/Product-Labs.md#remote-item-mapping). GitHub trackers intentionally contain a short description and a Labs link; detailed features, issues and punchlists belong in Product Labs.

To contribute, select a Product Labs work item or propose one, identify the affected contracts and teams, and open a focused PR with tests and documentation. Architecture and schema changes start with an RFC. Use synthetic examples in public issues, demos and recordings; open-source software does not make personal health data public.

## Run locally

For a direct, temporary connection to Health Assistant, see [Pull iPhone readings over Wi-Fi](docs/wiki/iPhone-WiFi.md). The separate local viewer supports in-memory snapshots.


```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
OBSERVATORY_PYTHON="$PWD/.venv/bin/python" ./ops/startup.sh start python --port 8082
# Open http://127.0.0.1:8082/
./ops/startup.sh stop python
```

Docker: `./ops/startup.sh start docker --port 8082`. Python backend, server-rendered HTML/HTMX, vendored HTMX 2.0.11, no npm or CDN dependency.

## Implemented reference slice

- Star-schema SQLite fixtures: participants, dates, sources, metrics, contexts and body systems.
- Body-system bridge without duplicate counts; explicit units and metric aggregation.
- Participant, source, metric, domain, system and date filters; CSV export and JSON report endpoint.
- Separate synthetic training-note context; proposed document/evidence model.
- Open draft JSON Schema and example envelope, plus multi-team architecture/governance docs.

The in-memory database is rebuilt for each request. Examples contain only fictional records. Means are sample means; source streams remain separate. No physiological conclusions are inferred.

## Tests and Forge workflow

```sh
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s tests/unit
./scripts/test-e2e-python.sh
./scripts/screenshots-python.sh
# Docker-first Marketplace contract:
./scripts/test-e2e-docker.sh
./scripts/screenshots-docker.sh
```

Robot scripts install their own browser testing dependencies. `BUILDLY.yaml`, `ops/startup.sh`, CI, screenshots and `.ai/` policies follow [ForgeAppTemplate](https://github.com/Buildly-Marketplace/ForgeAppTemplate). Link Product Labs work items to issues and reviewed PRs; disclose AI assistance and leave human confirmation to the reviewer. Optional Buster workflows are documented upstream; no Product Labs account is required to run the local prototype.

MIT, retaining upstream attribution. Data and third-party model licenses remain separate.
