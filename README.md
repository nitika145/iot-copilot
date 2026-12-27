# IoT Copilot – Real-Time IoT Monitoring & Automation

An open-source IoT monitoring prototype that simulates multiple sensor devices, processes live telemetry, detects abnormal conditions, monitors device health, and generates automated operational recommendations.

## Project Features

- Simulation of 5 IoT sensor devices
- Live MQTT sensor data publishing
- Temperature, humidity, energy and pressure monitoring
- Node-RED-based data processing and automation
- Rule-based anomaly detection
- Critical, warning and normal severity classification
- Automated incident reports and recommendations
- REST APIs for individual and multi-device monitoring
- Latest sensor data storage for multiple devices
- Device health monitoring (Online, Stale, Offline)
- Real-time Grafana dashboard with sensor gauges and multi-device table
- Python-based sensor data collection and analysis

## Technology Stack

- Python
- Google Colab
- MQTT
- EMQX MQTT Broker
- Node-RED
- Grafana Cloud
- REST APIs
- JSON
- Pandas
- Matplotlib
- GitHub
- Render

## Project Architecture

**Sensor Simulation → MQTT Broker → Node-RED → Data Processing → Anomaly Detection → Incident Recommendations → REST API → Grafana Dashboard**

## Live Project

- **Node-RED Application:** https://iot-copilot-2agh.onrender.com
- **Multi-Device API:** https://iot-copilot-2agh.onrender.com/iot-devices
- **Single-Device API:** https://iot-copilot-2agh.onrender.com/iot-data

## Current Project Status

The prototype currently supports five simulated IoT devices publishing sensor readings every five seconds.

Node-RED processes incoming MQTT messages, performs rule-based anomaly detection, generates operational recommendations and exposes sensor data through REST APIs.

Grafana Cloud displays live sensor readings through gauges and a multi-device monitoring table with automatic refresh.

## Future Enhancements

- AI-powered IoT assistant
- Machine learning-based anomaly detection
- Predictive maintenance
- Historical time-series database
- AI-generated operational insights

## Data Disclaimer

This project uses simulated sensor readings and original demonstration logic. No proprietary company data or intellectual property is included.

## Author

Nitika
