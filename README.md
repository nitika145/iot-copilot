# IoT Copilot | Industrial IoT Monitoring & 3D Digital Twin Platform

**An end-to-end Industrial IoT operations platform demonstrating device telemetry ingestion, MQTT messaging, real-time monitoring, rule-based anomaly detection, incident lifecycle management, REST API integration and interactive 3D visualization.**

[![Live 3D Digital Twin](https://img.shields.io/badge/Live-3D%20Digital%20Twin-blue)](https://nitika145.github.io/iot-copilot/digital-twin/3d.html)
[![2D Digital Twin](https://img.shields.io/badge/Live-2D%20Dashboard-green)](https://nitika145.github.io/iot-copilot/digital-twin/index.html)
[![Grafana](https://img.shields.io/badge/Monitoring-Grafana-orange)](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3)
[![GitHub](https://img.shields.io/badge/Source-GitHub-black)](https://github.com/nitika145/iot-copilot)

---

## 1. Project at a Glance

IoT Copilot is an open-source Industrial IoT operations prototype designed to demonstrate how connected device data can be collected, processed, monitored and translated into actionable operational information.

The platform simulates 10 industrial devices and processes telemetry through an MQTT-based ingestion pipeline. Node-RED handles data processing, device health evaluation and incident generation. REST APIs expose operational information to Grafana and browser-based digital twin interfaces.

### Key capabilities

| Capability | Implementation |
|---|---|
| Device simulation | 10 virtual IoT devices |
| Messaging | MQTT using HiveMQ |
| Data processing | Node-RED |
| Anomaly detection | Rule-based temperature monitoring |
| Device monitoring | ONLINE / STALE / OFFLINE |
| Incident management | Creation, deduplication and resolution |
| API integration | REST endpoints |
| Operational dashboards | Grafana |
| Digital Twin | Interactive 2D and 3D interfaces |
| Deployment | Render and GitHub Pages |

## 2. Live Demonstrations

| Component | Live link |
|---|---|
| 3D Industrial Digital Twin | [Open 3D Environment](https://nitika145.github.io/iot-copilot/digital-twin/3d.html) |
| 2D Device Monitoring | [Open 2D Dashboard](https://nitika145.github.io/iot-copilot/digital-twin/index.html) |
| Grafana Monitoring | [Open Grafana Dashboard](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3) |
| Backend API | [Open Node-RED Application](https://iot-copilot-2agh.onrender.com) |
| Source Code | [GitHub Repository](https://github.com/nitika145/iot-copilot) |

*Note: The backend may take time to wake up after an idle period.*

## 3. System Architecture

```mermaid
flowchart TD
    A[10 Simulated IoT Devices]
    B[HiveMQ MQTT Broker]
    C[Node-RED Ingestion Layer]
    D[Telemetry Validation and Processing]
    E[Temperature Anomaly Engine]
    F[Device Health Engine]
    G[Incident Lifecycle Management]
    H[REST API Layer]
    I[Grafana Dashboard]
    J[2D Digital Twin]
    K[3D Digital Twin - Three.js]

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
```

## 4. Engineering Highlights

### A. MQTT-Based Telemetry Ingestion

- Implemented MQTT communication using the public HiveMQ broker.
- Subscribed to device telemetry using the `iot/devices/#` topic.
- Processed incoming JSON messages through Node-RED.
- Validated device identifiers and telemetry values.
- Maintained the latest telemetry record for each device.

### B. Rule-Based Anomaly Detection

Implemented temperature threshold evaluation:

| Temperature | Classification |
|---|---|
| Below 40°C | NORMAL |
| 40–44.9°C | WARNING |
| 45°C and above | CRITICAL |

The system generates operational incidents when abnormal temperature conditions are detected.

### C. Device Health and Availability Monitoring

Implemented last-seen-based device health evaluation.

| Last-seen interval | Device state |
|---|---|
| 0–15 seconds | ONLINE |
| 16–30 seconds | STALE |
| More than 30 seconds | OFFLINE |

The health engine dynamically calculates device status and tracks the time since the last received message.

### D. Incident Lifecycle Management

Implemented an incident management workflow covering:

- Temperature-related alerts.
- Device health incidents.
- WARNING and CRITICAL severity levels.
- Duplicate active incident prevention.
- Incident resolution when a device recovers.
- Resolved timestamps for device recovery events.

**Operational scenario demonstrated:** A device stops sending telemetry, its health status changes to OFFLINE, a CRITICAL incident is generated, and the incident is resolved when the device returns ONLINE.

### E. REST API Integration

Operational information is exposed through REST endpoints.

| Endpoint | Function |
|---|---|
| `/iot-devices` | Device information |
| `/iot-data` | Latest device telemetry |
| `/iot-incidents` | Incident records |
| `/device-health` | Current device health |

These APIs provide a common integration layer for dashboards and digital twin applications.

### F. Interactive Digital Twin

Developed browser-based industrial visualization interfaces.

**2D interface**
- Device overview and health status.
- Temperature and humidity information.
- Device selection and inspection.
- Live backend API integration.

**3D interface**
- Industrial environment built using Three.js.
- Ten virtual device models.
- Central IoT Gateway visualization.
- Status-based device colours.
- Live telemetry and health information.
- Interactive camera controls and device selection.
- Automatic data refresh.

## 5. Technology Stack

| Layer | Technologies |
|---|---|
| IoT Messaging | MQTT, HiveMQ |
| Workflow and Backend Processing | Node-RED, JavaScript |
| Data Integration | REST APIs, JSON |
| Monitoring | Grafana |
| Frontend | HTML, CSS, JavaScript |
| 3D Visualization | Three.js |
| Hosting | Render, GitHub Pages |
| Source Control | Git, GitHub |

## 6. Operational Testing

The project includes functional validation of important operational scenarios:

| Test scenario | Expected behaviour |
|---|---|
| Valid telemetry received | Latest device data updated |
| Invalid device payload | Rejected by validation |
| High temperature | WARNING or CRITICAL incident |
| Device stops reporting | Health changes to STALE / OFFLINE |
| Device becomes OFFLINE | CRITICAL health incident |
| Device recovers | Health incident resolved |
| Repeated health evaluation | No duplicate active incident |

## 7. Repository Structure

```text
iot-copilot/
│
├── digital-twin/
│   ├── index.html
│   └── 3d.html
│
├── README.md
└── [Additional project files]
```

## 8. Current Scope and Engineering Roadmap

**Implemented**
- MQTT telemetry ingestion.
- Node-RED processing workflows.
- Device health monitoring.
- Rule-based anomaly detection.
- Incident lifecycle handling.
- REST API integration.
- Grafana dashboard.
- 2D and 3D Digital Twin.

**Planned enhancements**
- Animated MQTT data flow in the 3D environment.
- Visual WARNING and CRITICAL incident alerts.
- AI-assisted incident analysis.
- Persistent database integration.
- Automated API and workflow tests.
- Production-grade authentication and deployment hardening.

## 9. Architecture Considerations

This is a demonstration prototype using simulated telemetry, in-memory backend data and a public MQTT broker.

It is not yet a production deployment. Persistent storage, authentication, broker security, fault tolerance and production monitoring are areas for future engineering improvements.

## 10. Professional Relevance

This project demonstrates practical engineering concepts relevant to:

- Industrial IoT Integration
- Application and Production Support
- MQTT and REST API Integration
- Monitoring and Observability
- Device Health and Incident Management
- Node-RED Workflow Automation
- Cloud-Hosted Application Operations
- Digital Twin Visualization

---

**Developed as an independent open-source engineering portfolio project.**

GitHub: https://github.com/nitika145/iot-copilot
