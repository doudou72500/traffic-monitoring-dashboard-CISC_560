import time
import random
import json
from faker import Faker

fake = Faker()

def generate_traffic_data():
    return {
        "timestamp": time.time(),
        "city": fake.city(),
        "vehicle_count": random.randint(0, 100),
        "average_speed": round(random.uniform(20, 80), 2),
        "weather": random.choice(["Clear", "Rain", "Fog"]),
        "incident": random.choice([0, 1])
    }

if __name__ == "__main__":
    while True:
        data = generate_traffic_data()

        print(data)  # live stream in terminal

        # save to file
        with open("data/traffic_data.json", "a") as f:
            f.write(json.dumps(data) + "\n")

        time.sleep(1)
