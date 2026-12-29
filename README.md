
# IoT Copilot | Industrial IoT Monitoring & 3D Digital Twin Platform

An end-to-end Industrial IoT operations platform demonstrating MQTT telemetry ingestion, real-time device monitoring, rule-based anomaly detection, incident lifecycle management, REST API integration, and an interactive 3D Digital Twin with simulator controls.

[![3D Digital Twin](https://img.shields.io/badge/Live-3D%20Digital%20Twin-blue)](https://nitika145.github.io/iot-copilot/digital-twin/3d.html)
[![2D Dashboard](https://img.shields.io/badge/Live-2D%20Dashboard-green)](https://nitika145.github.io/iot-copilot/digital-twin/index.html)
[![Grafana](https://img.shields.io/badge/Monitoring-Grafana-orange)](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3)
[![GitHub](https://img.shields.io/badge/Source-GitHub-black)](https://github.com/nitika145/iot-copilot)

---

## 1. Project Overview

IoT Copilot is an independent open-source Industrial IoT operations prototype.

It simulates 10 industrial devices and demonstrates how telemetry can be collected, processed, monitored, and visualized through a connected operations platform.

Node-RED handles MQTT ingestion, telemetry processing, device health monitoring, anomaly detection, and incident management.

Grafana and browser-based Digital Twin interfaces provide operational visibility.

The 3D Digital Twin also provides Start and Stop controls for the telemetry simulator through backend REST APIs.

## 2. Live Demonstrations

| Component | Live URL |
|---|---|
| 3D Digital Twin | [Open 3D Environment](https://nitika145.github.io/iot-copilot/digital-twin/3d.html) |
| 2D Digital Twin | [Open 2D Dashboard](https://nitika145.github.io/iot-copilot/digital-twin/index.html) |
| Grafana Dashboard | [Open Grafana](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3) |
| Node-RED Backend | [Open Backend](https://iot-copilot-2agh.onrender.com) |
| GitHub Repository | [View Source Code](https://github.com/nitika145/iot-copilot) |

Note: The backend may take time to wake up after an idle period.

## 3. System Architecture

```mermaid
flowchart TD
    A[10 Simulated IoT Devices]
    B[HiveMQ MQTT Broker]
    C[Node-RED Ingestion]
    D[Telemetry Processing]
    E[Temperature Anomaly Detection]
    F[Device Health Engine]
    G[Incident Lifecycle Management]
    H[REST API Layer]
    I[Grafana]
    J[2D Digital Twin]
    K[3D Digital Twin]
    L[Simulator Control APIs]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    E --> G
    F --> G
    D --> H
    G --> H
    H --> I
    H --> J
    H --> K
    K --> L
    L --> C
```

## 4. Core Engineering Capabilities

### A. MQTT Telemetry Ingestion

- Simulates 10 virtual IoT devices.
- Uses the HiveMQ public MQTT broker.
- Subscribes to `iot/devices/#`.
- Processes JSON telemetry messages using Node-RED.
- Maintains the latest telemetry record for each device.

### B. Rule-Based Anomaly Detection

Temperature monitoring uses configurable thresholds:

| Temperature | Classification |
|---|---|
| Below 40°C | NORMAL |
| 40–44.9°C | WARNING |
| 45°C and above | CRITICAL |

The system generates incidents when temperature thresholds are exceeded.

### C. Device Health Monitoring

Device health is evaluated using the last-seen timestamp.

| Last-seen interval | Status |
|---|---|
| 0–15 seconds | ONLINE |
| 16–30 seconds | STALE |
| More than 30 seconds | OFFLINE |

The system calculates the time since the last received telemetry message.

### D. Incident Lifecycle Management

Implemented capabilities:

- Temperature-related incidents.
- Device health incidents.
- WARNING and CRITICAL severity levels.
- Duplicate active incident prevention.
- Automatic incident resolution when devices recover.
- Resolved timestamps.

**Operational scenario:** When a device stops reporting, its health status changes to OFFLINE and a CRITICAL incident is generated. When telemetry resumes, the device returns ONLINE and the incident is resolved.

### E. REST API Integration

| Endpoint | Method | Purpose |
|---|---|---|
| `/iot-devices` | GET | Retrieve device information |
| `/iot-data` | GET | Retrieve latest telemetry |
| `/iot-incidents` | GET | Retrieve incident records |
| `/device-health` | GET | Retrieve device health |
| `/simulator-status` | GET | Check simulator status |
| `/start-simulator` | POST | Start telemetry simulation |
| `/stop-simulator` | POST | Stop telemetry simulation |

These APIs connect the backend with Grafana and Digital Twin interfaces.

### F. Interactive 2D Digital Twin

- Device overview.
- Live temperature and humidity.
- Device health visualization.
- Device selection and inspection.
- Backend API integration.

### G. Interactive 3D Digital Twin

Built using Three.js.

Features:

- 3D industrial environment.
- Ten virtual device models.
- Central IoT Gateway.
- Status-based device colours.
- Live telemetry and health information.
- Interactive camera rotation and zoom.
- Device selection and inspection.
- Automatic API refresh.
- Start Simulator control.
- Stop Simulator control.
- Live simulator status indicator.

**Operational control workflow:**

1. User selects START in the 3D Digital Twin.
2. Frontend calls the `/start-simulator` REST API.
3. Node-RED enables the simulator publishing flag.
4. Simulated telemetry resumes through MQTT.
5. The Digital Twin refreshes device information.

The STOP operation disables simulator publishing. The MQTT subscriber remains active to receive other messages.

## 5. Technology Stack

| Layer | Technologies |
|---|---|
| IoT Messaging | MQTT, HiveMQ |
| Backend Processing | Node-RED, JavaScript |
| Data Integration | REST APIs, JSON |
| Monitoring | Grafana |
| Frontend | HTML, CSS, JavaScript |
| 3D Visualization | Three.js |
| Hosting | Render, GitHub Pages |
| Version Control | Git, GitHub |

## 6. Operational Testing

| Test Scenario | Expected Result |
|---|---|
| Valid telemetry received | Latest device data updated |
| Invalid device payload | Invalid data handled by validation |
| High temperature | WARNING or CRITICAL incident |
| Device stops reporting | STALE / OFFLINE |
| Device becomes OFFLINE | CRITICAL health incident |
| Device recovers | Incident resolved |
| Repeated health evaluation | No duplicate active incident |
| Start Simulator API | Telemetry publishing enabled |
| Stop Simulator API | Telemetry publishing disabled |
| Simulator Status API | Current simulator state returned |

## 7. Repository Structure

```text
iot-copilot/
│
├── digital-twin/
│   ├── index.html
│   └── 3d.html
│
├── node-red/
│   ├── flows.json
│   ├── settings.js
│   ├── Dockerfile
│   └── README.md
│
└── README.md
```

## 8. Current Implementation and Roadmap

### Implemented

- MQTT-based telemetry ingestion.
- 10-device simulation.
- Node-RED processing workflows.
- Device health monitoring.
- Rule-based anomaly detection.
- Incident lifecycle management.
- REST API integration.
- Grafana monitoring.
- 2D Digital Twin.
- 3D Digital Twin using Three.js.
- Backend simulator Start/Stop controls.
- Simulator status monitoring.
- GitHub-based source control and deployment workflow.

### Planned Enhancements

- AI-assisted incident analysis.
- Persistent database integration.
- Automated API and workflow tests.
- Animated MQTT network communication.
- Visual WARNING and CRITICAL alerts in 3D.
- Authentication and production-grade deployment hardening.

## 9. Architecture Considerations and Limitations

This is a demonstration prototype using simulated telemetry, in-memory backend data, and a public MQTT broker.

- Device readings are simulated, not collected from physical industrial equipment.
- In-memory data is not persistent across backend restarts.
- The public MQTT broker is intended for demonstration use.
- Simulator control endpoints currently do not have authentication and should not be exposed as production controls.
- Production deployment would require secure broker configuration, authenticated APIs, persistent storage, fault tolerance, and monitoring.

## 10. Professional Relevance

This project demonstrates practical engineering skills relevant to:

- Industrial IoT Integration.
- Application and Production Support.
- MQTT and REST API Integration.
- Monitoring and Observability.
- Node-RED Workflow Automation.
- Device Health and Incident Management.
- Cloud-Hosted Application Operations.
- 2D and 3D Digital Twin Development.
- Operational troubleshooting and automation.

---

**Developed as an independent open-source engineering portfolio project.**

GitHub: https://github.com/nitika145/iot-copilot
