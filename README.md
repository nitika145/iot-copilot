# IoT Copilot
### Industrial IoT Monitoringg, Device Health & 3D Digital Twin Platform

**A real-time Industrial IoT operations platform built to demonstrate telemetry ingestion, device monitoring, incident lifecycle management and digital twin visualization.**

[![3D Digital Twin](https://img.shields.io/badge/Live-3D%20Digital%20Twin-blue)](https://nitika145.github.io/iot-copilot/digital-twin/3d.html)
[![2D Dashboard](https://img.shields.io/badge/Live-2D%20Dashboard-green)](https://nitika145.github.io/iot-copilot/digital-twin/index.html)
[![Grafana](https://img.shields.io/badge/Monitoring-Grafana-orange)](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3)

---

## 3D Digital Twin – Live Project Preview

![IoT Copilot 3D Digital Twin](digital-twin-3d.webp)

**[Explore the Live 3D Digital Twin →](https://nitika145.github.io/iot-copilot/digital-twin/3d.html)**

The digital twin visualizes 10 simulated IoT devices, their live telemetry and operational health. Device status is represented through color-coded indicators, with selectable device details and simulator controls.

---

## 1. The Problem This Project Addresses

Industrial IoT environments generate continuous telemetry from connected equipment. Operations teams need to identify abnormal readings, detect disconnected devices and understand incidents without manually inspecting every device.

IoT Copilot demonstrates a practical monitoring workflow that brings together:

- MQTT-based telemetry ingestion.
- Rule-based anomaly detection.
- Device availability and health monitoring.
- Incident creation, tracking and resolution.
- REST API-based data access.
- 2D and 3D Digital Twin visualization.
- Grafana-based operational monitoring.

## 2. Solution Architecture

```mermaid
flowchart TD
    A[10 Simulated IoT Devices] --> B[Node.js Telemetry Simulator]
    B --> C[MQTT - HiveMQ Broker]
    C --> D[Node-RED Ingestion]
    D --> E[Telemetry Processing]
    E --> F[Anomaly Detection]
    E --> G[Device Health Tracker]
    F --> H[Incident Management]
    G --> H
    E --> I[REST API Layer]
    H --> I
    G --> I
    I --> J[2D Digital Twin]
    I --> K[3D Digital Twin]
    I --> L[Grafana Dashboard]
```

## 3. Key Technical Capabilities

### MQTT Telemetry Ingestion
- Simulates 10 connected IoT devices.
- Publishes temperature and humidity readings.
- Uses MQTT topics following a device-specific structure.
- Processes incoming messages through Node-RED.

### Rule-Based Anomaly Detection
- NORMAL: temperature below 40°C.
- WARNING: temperature from 40°C to below 45°C.
- CRITICAL: temperature at or above 45°C.
- Generates incidents for abnormal temperature readings.
- Prevents duplicate active incidents for the same device and incident type.

### Device Health Monitoring
Tracks device communication and calculates time since last telemetry.

| Device condition | Detection rule |
|---|---|
| ONLINE | Last message within 15 seconds |
| STALE | 16–30 seconds |
| OFFLINE | More than 30 seconds |

Device health incidents are generated for STALE and OFFLINE conditions and resolved when the device returns ONLINE.

### Incident Lifecycle Management
- Temperature anomaly detection.
- Device communication failure detection.
- Severity classification.
- Active incident tracking.
- Duplicate incident prevention.
- Automatic resolution when device health recovers.

### REST API Integration

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/iot-devices` | Retrieve device information |
| GET | `/iot-data` | Retrieve latest telemetry |
| GET | `/iot-incidents` | Retrieve incident records |
| GET | `/device-health` | Retrieve device health |
| GET | `/simulator-status` | Check simulator status |
| POST | `/start-simulator` | Start telemetry simulation |
| POST | `/stop-simulator` | Stop telemetry simulation |

### 3D Digital Twin
- 3D representation of 10 IoT devices.
- Live data integration through REST APIs.
- Color-coded ONLINE, STALE and OFFLINE states.
- Interactive device selection and details.
- Simulator START and STOP controls.
- Orbit controls for exploring the environment.

### Grafana Monitoring
- Temperature and humidity visualization.
- Device telemetry table.
- Device health monitoring.
- Status-based visual indicators.

**[View Grafana Dashboard](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3)**

## 4. Technology Stack

| Area | Technology |
|---|---|
| IoT Messaging | MQTT |
| MQTT Broker | HiveMQ Public Broker |
| Workflow & Backend | Node-RED |
| Programming | JavaScript |
| API Integration | REST APIs, JSON |
| Monitoring | Grafana |
| Data Source Integration | Grafana Infinity |
| Digital Twin | Three.js |
| Frontend | HTML, CSS, JavaScript |
| Hosting | Render, GitHub Pages |
| Version Control | Git, GitHub |

## 5. Operational Test Scenarios

The following scenarios have been tested in the project:

| Test scenario | Expected result |
|---|---|
| Normal telemetry | Device data updated |
| High temperature | WARNING or CRITICAL incident |
| Device stops sending data | STALE/OFFLINE status |
| Device goes offline | Critical health incident |
| Device reconnects | Health incident resolved |
| Simulator stopped | Telemetry generation stops |
| Simulator restarted | Telemetry generation resumes |

## 6. Repository Structure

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
├── digital-twin-3d.webp
└── README.md
```

## 7. Live Demonstrations

| Component | Link |
|---|---|
| 3D Digital Twin | [Open](https://nitika145.github.io/iot-copilot/digital-twin/3d.html) |
| 2D Digital Twin | [Open](https://nitika145.github.io/iot-copilot/digital-twin/index.html) |
| Grafana Monitoring | [Open](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3) |
| Source Code | [GitHub Repository](https://github.com/nitika145/iot-copilot) |

## 8. Engineering Considerations & Current Limitations

This is a portfolio demonstration using simulated telemetry, not a production deployment connected to physical industrial equipment.

Current implementation:
- Telemetry is simulated rather than collected from physical sensors.
- Runtime device and incident data are stored in Node-RED memory; persistent database storage is not yet implemented.
- A public MQTT broker is used for demonstration.
- Simulator control endpoints currently do not have authentication.
- Temperature anomaly detection uses deterministic rules, not an AI model.

These limitations are documented intentionally to distinguish implemented functionality from future enhancements.

## 9. Future Enhancements

- PostgreSQL for persistent telemetry and incident storage.
- Secure API authentication and authorization.
- Integration with physical IoT devices.
- Historical telemetry analysis and trend detection.
- AI-assisted incident summarization and troubleshooting.
- Predictive maintenance and alert prioritization.
- Automated operational reporting.

## 10. What This Project Demonstrates

This project brings together several practical engineering concepts:

- Industrial IoT telemetry and MQTT integration.
- Node-RED workflow development.
- REST API design and integration.
- Monitoring and observability with Grafana.
- Device health and incident lifecycle management.
- Real-time frontend integration.
- 3D visualization using Three.js.
- Deployment and source-code management using Render and GitHub.

**The objective:** Demonstrate how IoT data can be transformed into operational visibility, actionable alerts and an interactive digital representation of connected devices.

---

**Developed as an independent portfolio project to demonstrate Industrial IoT integration, application operations, monitoring and automation engineering.**
