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
