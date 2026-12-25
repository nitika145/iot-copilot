
import json
import random
import time
from datetime import datetime, timezone


def generate_sensor_data():

    sensor_data = {
        "device_id": "SENSOR_001",
        "building": "Building_A",
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(30, 70), 2),
        "energy": round(random.uniform(100, 250), 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    return sensor_data


if __name__ == "__main__":

    while True:
        data = generate_sensor_data()

        message = json.dumps(data)

        print(message)

        time.sleep(5)
