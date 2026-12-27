# IoT Copilot | Real-Time IoT Monitoring & Automation

An end-to-end IoT monitoring and automation project demonstrating multi-device telemetry ingestion, MQTT communication, Node-RED workflows, rule-based anomaly detection, REST API development, and real-time Grafana visualization.

Built to demonstrate practical skills in **IoT Integration, Application Support, Production Monitoring, Data Processing, and Automation**.

## Dashboard Preview

![IoT Copilot Dashboard](iot-copilot-dashboard.png)

## Key Features

- **Multi-Device Monitoring:** Simulates five independent IoT sensor devices.
- **MQTT Integration:** Publishes live sensor telemetry through an MQTT broker.
- **Workflow Automation:** Processes incoming device data using Node-RED.
- **Anomaly Detection:** Identifies abnormal temperature conditions using configurable rules.
- **Incident Management:** Generates severity classifications and automated troubleshooting recommendations.
- **REST API Development:** Exposes individual and multi-device sensor data through HTTP endpoints.
- **Device Health Monitoring:** Calculates ONLINE, STALE, and OFFLINE status based on the latest received reading.
- **Real-Time Visualization:** Displays sensor metrics through Grafana gauges and a multi-device monitoring table.
- **Python Data Analysis:** Collects sensor readings and prepares datasets for further analysis.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python, JavaScript |
| IoT Communication | MQTT, EMQX |
| Workflow Automation | Node-RED |
| Monitoring | Grafana Cloud |
| API Integration | REST APIs, JSON |
| Data Processing | Pandas |
| Development | Google Colab, GitHub |
| Hosting | Render |

## System Architecture

**Sensor Simulation → MQTT Broker → Node-RED → Data Processing → Anomaly Detection → Incident Recommendations → REST APIs → Grafana Dashboard**

## Live Demonstration

- **Application:** https://iot-copilot-2agh.onrender.com
- **Multi-Device REST API:** https://iot-copilot-2agh.onrender.com/iot-devices
- **Latest Sensor Data API:** https://iot-copilot-2agh.onrender.com/iot-data

## Engineering Highlights

- Integrated five simulated IoT devices using MQTT topic-based communication.
- Implemented real-time message processing and automation workflows.
- Developed JavaScript functions for sensor threshold evaluation and incident generation.
- Implemented multi-device data handling using Node-RED flow context.
- Developed REST endpoints to expose processed telemetry.
- Integrated Grafana with REST APIs for live operational monitoring.
- Implemented automatic dashboard refresh for continuously changing sensor values.

## Current Implementation Status

The working prototype supports five simulated devices publishing readings every five seconds, with Node-RED processing and Grafana visualization.

The anomaly detection currently uses rule-based logic, not a trained machine learning model.

## Planned Enhancements

- AI-powered IoT assistant for natural-language sensor queries.
- Machine learning-based anomaly detection.
- Predictive maintenance and equipment health insights.
- Historical time-series database integration.
- AI-generated operational recommendations.

## Data Disclaimer

This project uses simulated sensor readings and original demonstration logic. It does not contain proprietary company data or intellectual property.

## Author

**Nitika**

GitHub: https://github.com/nitika145
