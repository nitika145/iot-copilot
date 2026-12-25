
import json
import time
import random
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883

TOPIC = "iot-copilot/nitika145/building-a/sensor-001"


def generate_sensor_data():

    return {
        "device_id": "SENSOR_001",
        "building": "Building_A",
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(30, 70), 2),
        "energy": round(random.uniform(100, 250), 2)
    }


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="iot_copilot_sensor_001"
)

client.connect(BROKER, PORT, 60)
client.loop_start()

try:
    while True:
        data = generate_sensor_data()
        message = json.dumps(data)

        client.publish(TOPIC, message)

        print("Published:", message)

        time.sleep(5)

except KeyboardInterrupt:
    print("Stopping sensor...")

finally:
    client.loop_stop()
    client.disconnect()
