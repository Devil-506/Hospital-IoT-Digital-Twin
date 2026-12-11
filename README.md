# Hospital IoT Digital Twin

Simulated equipment telemetry, deterministic fault injection, threshold alerts and optional MQTT pipeline.

**Status:** Educational engineering prototype using synthetic data only. AI-assisted implementation; review before claiming independent authorship. Not clinically validated or suitable for patient care or safety-critical deployment.

## Quick start

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

## Architecture and methods

Simulator → MQTT topic hospital/{ward}/{device}/telemetry → Node-RED debug and alerts. Run docker compose up --build, then open http://localhost:1880 and import flows.json if necessary. Anonymous MQTT is confined to a local sandbox with loopback port mappings; never expose it to the internet. Grafana/InfluxDB integration is not implemented.

## Validation

Automated checks in test_main.py; CI uses Python 3.11. Synthetic experiments are not evidence of clinical performance.

## Next steps

Validate on appropriately licensed real-world data or hardware, document failure modes and verify security and performance. Never commit patient data or secrets.


## Interactive dashboard — Equipment telemetry simulator

Simulate a ward, explore telemetry trends and alerts, and export an auditable synthetic event history. The dashboard is a replay simulator, not a live MQTT subscriber.

```bash
python -m pip install -r requirements-dashboard.txt
python -m streamlit run dashboard.py
```

Open the local URL printed by Streamlit (normally http://127.0.0.1:8501). Light/dark themes are available in Streamlit settings. No credentials or patient data are required. The dashboard uses the same computational functions as the CLI.

Run dashboard checks with `python -m unittest dashboard_checks -v`. CI runs both core and dashboard tests. No hosted deployment or clinical validation is claimed.

[![Tests](https://github.com/Devil-506/Hospital-IoT-Digital-Twin/actions/workflows/tests.yml/badge.svg)](https://github.com/Devil-506/Hospital-IoT-Digital-Twin/actions/workflows/tests.yml)


## V3 — Reproducible engineering evidence

Replay 1,440 simulated readings across three devices; compare deterministic injected faults with observed alerts, including late-life battery flags. The report evaluates alert logic only, not real fault detection, network delivery or clinical alarm performance.

Run `python validation.py` after installing the core requirements. The Tests workflow also uploads the generated JSON and installed dependency versions as the **engineering-evidence** artifact. Results are computed, not hard-coded; artifacts expire after 30 days.

### Local dashboard container

```bash
docker build -f Dockerfile.dashboard -t medtech-dashboard .
docker run --rm -p 127.0.0.1:8501:8501 medtech-dashboard
```

Open http://127.0.0.1:8501. A manually triggered container smoke-test workflow is included. No public deployment is implied. See [security notes](SECURITY.md).


## V4 — Equipment operations console

Select equipment → replay telemetry → inspect alerts

```mermaid
flowchart LR
    N0["Equipment simulator"]
    N1["Telemetry and alert rules"]
    N2["Replay dashboard"]
    N3["CSV and evidence"]
    N0 --> N1 --> N2 --> N3
```

Project-specific accent, native light/dark mode, interactive engineering evidence and JSON export. The [Browser demonstration workflow](https://github.com/Devil-506/Hospital-IoT-Digital-Twin/actions/workflows/browser.yml) generates real desktop and mobile screenshots by executing the main demo. Download the application-screenshots artifact from a successful run. Browser smoke checks are not a full usability audit.


## V5 — Local MQTT transport integration

Runs an isolated Mosquitto broker, subscribes before publishing, sends 24 synthetic telemetry samples at QoS 1, verifies exact payloads and records elapsed time. Run with docker compose up -d broker and python mqtt_integration.py. This tests actual message delivery on a local broker, not clinical hardware or live hospital telemetry.
