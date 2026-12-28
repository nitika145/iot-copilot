# IoT Copilot | Industrial IoT Monitoring & Incident Management

An end-to-end Industrial IoT monitoring solution demonstrating real-time device telemetry ingestion, MQTT communication, Node-RED automation, anomaly detection, device health monitoring, incident management, REST API integration and Grafana visualization.

IoT Copilot simulates an industrial device environment and provides operational visibility into device performance, connectivity and potential failures.

## Dashboard Preview

**Live Grafana Dashboard:**  
[View IoT Copilot Dashboard](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3)

**Node-RED Application:**  
https://iot-copilot-2agh.onrender.com

## Key Features

### 1. Real-Time IoT Telemetry
- Simulates 10 IoT devices.
- Publishes device readings through MQTT.
- Uses HiveMQ public MQTT broker.
- Collects temperature, humidity, device status and timestamps.
- Processes incoming telemetry using Node-RED.

### 2. Rule-Based Anomaly Detection
- Monitors device temperature.
- Identifies abnormal operating conditions.
- Generates severity-based incidents.

| Condition | Severity |
|---|---|
| Temperature below 40°C | NORMAL |
| Temperature 40–44.9°C | WARNING |
| Temperature 45°C or above | CRITICAL |

### 3. Device Health Monitoring

Tracks device communication using last-seen timestamps.

| Condition | Health status |
|---|---|
| Last message within 15 seconds | ONLINE |
| No message for 16–30 seconds | STALE |
| No message for more than 30 seconds | OFFLINE |

### 4. Automated Incident Management
- Generates incidents for temperature anomalies.
- Detects disconnected devices.
- Creates CRITICAL incidents for OFFLINE devices.
- Generates WARNING incidents for STALE devices.
- Prevents duplicate active health incidents per device.
- Automatically resolves health incidents when devices reconnect.

### 5. REST API Integration

The application exposes REST endpoints for external applications and dashboards.

| Endpoint | Description |
|---|---|
| `GET /iot-devices` | Device information |
| `GET /iot-data` | Latest device telemetry |
| `GET /iot-incidents` | Incident records |
| `GET /device-health` | Device health and last-seen status |

### 6. Grafana Visualization
- Real-time device monitoring.
- Temperature and humidity visualization.
- Device health table.
- ONLINE, STALE and OFFLINE status indicators.
- REST API integration using Grafana Infinity data source.

## System Architecture

```mermaid
flowchart TD
    A[10 Simulated IoT Devices]
    B[MQTT - HiveMQ]
    C[Node-RED MQTT Ingestion]
    D[Telemetry Processing]
    E[Device Health Tracker]
    F[Temperature Anomaly Detection]
    G[Incident Management]
    H[REST APIs]
    I[Grafana Cloud Dashboard]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    E --> G
    F --> G
    D --> H
    E --> H
    G --> H
    H --> I
```

## Technology Stack

| Category | Technologies |
|---|---|
| IoT Communication | MQTT |
| MQTT Broker | HiveMQ |
| Workflow Automation | Node-RED |
| Data Processing | JavaScript, JSON |
| API Integration | REST APIs |
| Monitoring & Visualization | Grafana Cloud |
| Data Source Integration | Infinity Plugin |
| Hosting | Render |
| Version Control | Git, GitHub |

## Project Deployment

The project uses a cloud-hosted Node-RED application and Grafana Cloud dashboard.

- Node-RED application hosted on Render.
- MQTT communication through HiveMQ.
- Monitoring and visualization through Grafana Cloud.
- REST APIs expose telemetry, incidents and device health.

## Testing and Validation

The following scenarios have been tested:

- Successful telemetry ingestion from 10 simulated devices.
- Temperature anomaly detection at WARNING and CRITICAL thresholds.
- Detection of devices that stop transmitting telemetry.
- Automatic transition between ONLINE and OFFLINE states.
- Device recovery and automatic incident resolution.
- Duplicate incident prevention.
- REST API validation.
- Grafana dashboard integration.

## Current Project Status

**Implemented:** MQTT telemetry ingestion, Node-RED processing, rule-based anomaly detection, incident management, device health monitoring, REST APIs and Grafana visualization.

**Planned Enhancements:**
- Python-based backend integration using FastAPI.
- Docker-based deployment.
- AI-assisted incident analysis using open-source language models.
- Predictive maintenance and advanced anomaly detection.
- Persistent database storage.

## Important Notes

This is an open-source learning and demonstration project using simulated telemetry. It is not yet a production-grade industrial control system.

The public MQTT broker is shared infrastructure. Device readings are simulated, and the current Node-RED context storage is not a substitute for persistent production database storage.

## Author

Developed as an Industrial IoT and Production Operations portfolio project to demonstrate practical skills in IoT integration, monitoring, automation, troubleshooting and incident management.
