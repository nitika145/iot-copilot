# IoT Copilot | Real-Time IoT Monitoring & AI-Assisted Operations

An end-to-end Industrial IoT monitoring project demonstrating multi-device telemetry ingestion, MQTT communication, Node-RED workflow automation, rule-based anomaly detection, REST API integration, and Grafana visualization.

The project combines IoT integration, data processing, and operational monitoring to demonstrate practical Industrial IoT engineering capabilities.

## Live Dashboard

**[View Public Grafana Dashboard](https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3)**

## Key Features

- **Multi-Device Monitoring:** Simulates 10 independent IoT sensor devices.
- **MQTT Communication:** Publishes sensor telemetry through an MQTT broker.
- **Workflow Automation:** Processes incoming device messages using Node-RED.
- **Anomaly Detection:** Identifies abnormal temperature conditions using configurable rules.
- **Device Health Monitoring:** Tracks device status and latest telemetry.
- **REST API Integration:** Exposes device information and sensor readings through HTTP endpoints.
- **Grafana Visualization:** Displays temperature, humidity, and multi-device monitoring metrics.
- **Data Processing:** Implements JavaScript-based device data processing and storage.
- **AI Extension Roadmap:** Plans for open-source LLM integration and AI-assisted incident analysis.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | JavaScript, Python |
| IoT Communication | MQTT, HiveMQ |
| Workflow Automation | Node-RED |
| Monitoring | Grafana Cloud |
| API Integration | REST APIs, JSON |
| Data Processing | Node-RED Function Nodes |
| Hosting | Render |
| Version Control | Git, GitHub |

## System Architecture

**Telemetry Pipeline**

IoT Device Simulator → MQTT Broker → Node-RED → Data Processing → Rule-Based Anomaly Detection → REST APIs → Grafana Dashboard

## Live Demonstration

- **Node-RED Application:** https://iot-copilot-2agh.onrender.com
- **Device API:** https://iot-copilot-2agh.onrender.com/iot-devices
- **Sensor Data API:** https://iot-copilot-2agh.onrender.com/iot-data
- **Public Grafana Dashboard:** https://loyalkingfisher822.grafana.net/public-dashboards/feb34315520a4e18bbe2f4a6ccbe08d3

## Engineering Highlights

- Implemented a 10-device IoT telemetry simulation.
- Configured MQTT topic-based communication for individual devices.
- Developed Node-RED workflows for message ingestion and processing.
- Implemented JavaScript functions for device data storage and processing.
- Developed REST endpoints for device information and sensor readings.
- Integrated Grafana Infinity with REST APIs for dashboard visualization.
- Created temperature and humidity monitoring panels.
- Implemented multi-device data handling using Node-RED global context.

## Current Implementation Status

The project includes a working 10-device IoT monitoring prototype, MQTT-based communication, Node-RED processing workflows, REST APIs, and Grafana visualization.

Anomaly detection uses rule-based logic rather than a trained machine learning model.

Sensor readings are simulated for demonstration purposes. The project does not currently implement autonomous AI-based incident analysis or physical device control.

## Planned Enhancements

- AI-powered incident analysis using an open-source language model.
- Natural-language queries for IoT operational data.
- Improved anomaly detection.
- Predictive maintenance and equipment health insights.
- Historical time-series analysis.
- AI-assisted troubleshooting with human approval.

## Data Disclaimer

This project uses simulated sensor readings and original demonstration logic. It does not contain proprietary company data or intellectual property.

The public MQTT broker is intended for demonstration purposes only. No sensitive information should be published through it.

## Author

**Nitika**

GitHub: https://github.com/nitika145
