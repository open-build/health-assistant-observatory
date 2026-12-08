# Tutorial: your first local report

Audience: independent users and new contributors. Reviewed: 2026-12-08. Version: 0.1 prototype. Prerequisites: Python 3.10+, Git, an available loopback port.

1. Clone `https://github.com/open-build/health-assistant-observatory` and check out the foundation PR branch while the prototype is under review.
2. Follow the Python startup commands in [Deployment profiles](Deployment-Profiles.md).
3. Open `http://127.0.0.1:8082/`. Confirm the **SYNTHETIC DATA** label.
4. Select participant A and the cardiovascular body system, then **Apply filters**. Expect 28 observations across resting heart rate and HRV. The HRV metric also maps to the autonomic system; that mapping does not duplicate its observations.
5. Choose recovery as the domain and clear the body-system filter. Expect 42 observations. Change the date range and verify the count changes.
6. Select **View participant notes**. These are all notes for that participant; the observation date/metric filters do not apply to this context view.
7. Export the filtered CSV. Check participant, unit, source record and quality columns. Missing dates do not create zero-valued rows.
8. Stop with `./ops/startup.sh stop python`.

Troubleshooting: if the port is occupied, choose a different `--port`. If Flask/Waitress is missing, install requirements in the venv and pass `OBSERVATORY_PYTHON` as shown. A blank report may be a valid empty slice; demo dates are November 1–14, 2026. All data resets because this prototype uses in-memory fixtures.
