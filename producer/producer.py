import csv
import json
import time
import random
from kafka import KafkaProducer
from kafka.errors import NoBrokersAvailable

# Retry connecting to Kafka
max_retries = 30
for i in range(max_retries):
    try:
        producer = KafkaProducer(
            bootstrap_servers='kafka:9092',
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        print("Successfully connected to Kafka!")
        break
    except NoBrokersAvailable:
        if i < max_retries - 1:
            print(f"Kafka not ready, retrying... ({i+1}/{max_retries})")
            time.sleep(2)
        else:
            raise

topic = "web-traffic"

with open("/data/web_logs.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        producer.send(topic, row)
        print("Sent:", row)
        # Randomize delay between 0.1 and 2.5 seconds to simulate real traffic patterns
        delay = random.uniform(0.1, 2.5)
        time.sleep(delay)