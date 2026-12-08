# Deployment profiles

The goal is one codebase and portable data contracts across independent local use, private on-premises teams and cloud teams. Only the local synthetic-data prototype is implemented today.

| Capability | Local individual | On-premises team | Cloud team |
|---|---|---|---|
| Application | Python + HTMX, loopback | Same container image behind organizational ingress | Same image behind managed ingress |
| Proposed storage | SQLite + local files | PostgreSQL + approved local object store | PostgreSQL + regional object store |
| Identity | Local user/unlock model | OIDC/SSO, project roles | OIDC/SSO, tenant/project roles |
| Data control | User-selected imports/exports | Organization policy + participant grants | Region, residency and participant grants |
| Operations | Local backup/restore | Admin-owned keys, backup, audit, patching | Managed backup, audit, incident response, residency |
| Current status | Synthetic demo runs | Architecture only | Architecture only |

## Run the implemented local prototype

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
OBSERVATORY_PYTHON="$PWD/.venv/bin/python" ./ops/startup.sh start python --port 8082
./ops/startup.sh status python
./ops/startup.sh stop python
```

Or `./ops/startup.sh start docker --port 8082`. Docker binds only to host loopback by default; inside its network the application listens on port 8000 for the test runner. No real data is loaded or stored. The in-memory synthetic store is rebuilt for each request.

## Team deployment acceptance gates

Before enabling real team data: implement and independently review identity, tenant isolation, participant grants, row-level scope, export authorization, audit trails, encryption/key handling, secret rotation, retention/deletion, backup restore and incident response. Test cross-tenant negative cases and withdrawn access for asynchronous jobs and caches. Have qualified reviewers assess applicable organizational/research obligations. No compliance certification is claimed.

Deployments require a migration/rollback plan, health/readiness probes, resource limits, dependency updates, versioned images and restore drills. Cloud and on-premises packaging must use the same acceptance suite. Kubernetes/Helm is an optional later packaging choice, not an implemented dependency.

## Offline and local-first behavior

The demo serves HTMX and styles locally and makes no external data requests. Future adapters should explicitly declare which operations require network access. Optional AI must declare destination and payload scope; disabling AI must preserve core reports. Sharing a local dataset with a team is an explicit export/import or sync decision, not an automatic background upload.
