# Health Assistant Observatory

Open-source reporting for health, performance and recovery across human body systems. A Health Assistant ecosystem project collaborating with Open Build, Buildly and DrunR, with participation pathways for researchers, health-science universities, startups and athletic organizations.

**Status: 0.1 synthetic-data prototype and architecture proposal.** Real data imports, durable storage, team access and on-prem/cloud production deployment are planned. Do not load sensitive data into this prototype.

## Central wiki

Start with [the collaboration wiki](docs/wiki/Home.md): architecture, open schemas, local/on-prem/cloud profiles, contributor guidelines, tutorials, video outlines and roadmap. Reviewed Markdown in this repository is the source of truth for the GitHub Wiki. Other tool repositories should link to these shared standards.

## Run locally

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
.venv/bin/python -m unittest discover -s tests/unit
./scripts/test-e2e-python.sh
./scripts/screenshots-python.sh
# Docker-first Marketplace contract:
./scripts/test-e2e-docker.sh
./scripts/screenshots-docker.sh
```

Robot scripts install their own browser testing dependencies. `BUILDLY.yaml`, `ops/startup.sh`, CI, screenshots and `.ai/` policies follow [ForgeAppTemplate](https://github.com/Buildly-Marketplace/ForgeAppTemplate). Use issues and reviewed PRs; disclose AI assistance and leave human confirmation to the reviewer. Optional Buster workflows are documented upstream; no Labs account is required.

MIT, retaining upstream attribution. Data and third-party model licenses remain separate.
