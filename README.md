# IoT Copilot | Real-Time IoT Monitoring & AI-Assisted Operations

An end-to-end Industrial IoT project demonstrating multi-device telemetry ingestion, MQTT communication, Node-RED workflow automation, rule-based anomaly detection, REST API integration, Grafana visualization, and AI-assisted incident analysis.

The project combines IoT integration with Python and open-source language models to explore intelligent industrial monitoring and operational support.

## Dashboard Preview

![IoT Copilot Dashboard](iot-copilot-dashboard.png)

## Key Features

- **Multi-Device Monitoring:** Simulates five independent IoT sensor devices.
- **MQTT Integration:** Publishes sensor telemetry through an MQTT broker.
- **Workflow Automation:** Processes incoming device data using Node-RED.
- **Anomaly Detection:** Identifies abnormal temperature conditions using configurable rules.
- **Incident Management:** Generates severity classifications and troubleshooting recommendations.
- **REST API Development:** Exposes individual and multi-device sensor information through HTTP endpoints.
- **Device Health Monitoring:** Identifies ONLINE, STALE, and OFFLINE device conditions.
- **Grafana Visualization:** Displays sensor metrics and multi-device monitoring information.
- **Python Data Analysis:** Retrieves and analyses device information using Python and Pandas.
- **AI-Assisted Incident Analysis:** Uses the Qwen2.5-0.5B-Instruct language model to interpret IoT data and generate natural-language operational reports.
- **AI-Powered Queries:** Supports questions about critical devices, offline devices, temperatures, and system health.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python, JavaScript |
| IoT Communication | MQTT, EMQX |
| Workflow Automation | Node-RED |
| AI / LLM | Qwen2.5-0.5B-Instruct, Hugging Face Transformers |
| Monitoring | Grafana Cloud |
| API Integration | REST APIs, JSON |
| Data Processing | Pandas |
| Development | Google Colab, GitHub |
| Hosting | Render |

## System Architecture

**IoT Sensor Simulation → MQTT Broker → Node-RED → Data Processing → Rule-Based Anomaly Detection → Incident Recommendations → REST APIs → Grafana Dashboard**

**AI Analysis Layer:**

**REST API → Python Data Retrieval → Device Health Analysis → Qwen Language Model → AI-Generated Incident Reports**

## Live Demonstration

- **Node-RED Application:** https://iot-copilot-2agh.onrender.com
- **Multi-Device REST API:** https://iot-copilot-2agh.onrender.com/iot-devices
- **Latest Sensor Data API:** https://iot-copilot-2agh.onrender.com/iot-data
- **Grafana Dashboard:** https://loyalkingfisher822.grafana.net/d/niw5n5t/iot2

## Engineering Highlights

- Integrated five simulated IoT devices using MQTT topic-based communication.
- Implemented message processing and automation workflows in Node-RED.
- Developed JavaScript functions for threshold evaluation and incident generation.
- Implemented multi-device data handling using Node-RED flow context.
- Developed REST endpoints to expose processed telemetry.
- Integrated Grafana with REST APIs for operational monitoring.
- Built Python functions for device health analysis and incident investigation.
- Integrated an open-source language model for AI-assisted IoT analysis.
- Developed natural-language incident reporting using current API data.
- Added verified device counts and incident information to improve report accuracy.

## Current Implementation Status

The project includes a working five-device IoT monitoring prototype, MQTT-based communication, Node-RED processing, REST APIs, and Grafana visualization.

The anomaly detection currently uses rule-based logic rather than a trained machine learning model.

The AI assistant uses a locally loaded open-source Qwen model in Google Colab to analyse retrieved device information and generate operational reports.

AI-generated recommendations are advisory and require human verification. Physical device control and autonomous execution are not implemented.

## Planned Enhancements

- Tool-calling AI agent with structured decision-making.
- Improved factual validation of AI-generated reports.
- Human-approved operational automation.
- Machine learning-based anomaly detection.
- Predictive maintenance and equipment health insights.
- Historical time-series data analysis.
- More advanced AI-assisted troubleshooting.

## Data Disclaimer

This project uses simulated sensor readings and original demonstration logic. It does not contain proprietary company data or intellectual property.

## Author

**Nitika**

GitHub: https://github.com/nitika145
