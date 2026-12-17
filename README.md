# Hospital IoT Digital Twin

Simulated equipment telemetry, deterministic fault injection, threshold alerts and optional MQTT pipeline.

[![Tests](https://github.com/Devil-506/Hospital-IoT-Digital-Twin/actions/workflows/tests.yml/badge.svg)](https://github.com/Devil-506/Hospital-IoT-Digital-Twin/actions/workflows/tests.yml)

## Can a telemetry replay expose a simulated equipment fault?

The replay injected 360 fault samples into 1,440 synthetic readings. Thresholds caught all 360 with no false fault samples in this scenario. Battery warnings are counted separately. Physical sensor noise and network loss could change these results.

[Validation results](docs/validation.json) · [Experiment code](validation.py) · [Core implementation](main.py)

![Telemetry replay with temperature readings and highlighted alerts](docs/dashboard.png)

## Run the dashboard

From the repository root, use Python 3.11 or 3.12 in a virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dashboard.txt
python -m streamlit run dashboard.py
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. Open the local URL printed by Streamlit and select **Run telemetry replay**. The dashboard uses synthetic inputs and needs no credentials.

## How it works

```mermaid
flowchart LR
    N0["Equipment simulator"]
    N1["Telemetry and alert rules"]
    N2["Replay dashboard"]
    N3["CSV and evidence"]
    N0 --> N1 --> N2 --> N3
```

Simulator → MQTT topic hospital/{ward}/{device}/telemetry → Node-RED debug and alerts. Run docker compose up --build, then open http://localhost:1880 and import flows.json if necessary. Anonymous MQTT is confined to a local sandbox with loopback port mappings; never expose it to the internet. Grafana/InfluxDB integration is not implemented.

## Compare your run with the published results

Open **Engineering evidence** to inspect the saved measurements. Select **Run extended validation** to calculate a fresh set under the same conditions. The table shows both runs and their signed differences. Select **Export measurements CSV** to save the comparison. Measurements may vary by machine and library version.

## Reproduce the validation

Replay 1,440 simulated readings across three devices; compare deterministic injected faults with observed alerts, including late-life battery flags. The report evaluates alert logic only, not real fault detection, network delivery or clinical alarm performance.

```bash
python -m unittest -v
python -m unittest dashboard_checks -v
python validation.py
```

The [saved report](docs/validation.json) comes from a local run with Python 3.12.14 on x86-64 Linux. Results can vary with hardware and library versions. The screenshot shows the interactive demo, which can use different settings from the validation script.

## Local MQTT transport integration

Runs an isolated Mosquitto broker, subscribes before publishing, sends 24 synthetic telemetry samples at QoS 1, verifies exact payloads and records elapsed time. Run with docker compose up -d broker and python mqtt_integration.py. This tests actual message delivery on a local broker, not clinical hardware or live hospital telemetry.

## Scope and development

This educational prototype was developed with AI assistance. It has no clinical validation and should never guide patient care or safety-critical decisions. See the [security notes](SECURITY.md).

To run the dashboard in Docker, build with `docker build -f Dockerfile.dashboard -t medtech-dashboard .` and start with `docker run --rm -p 127.0.0.1:8501:8501 medtech-dashboard`. Open http://127.0.0.1:8501.
