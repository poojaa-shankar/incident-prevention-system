import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

SERVICE_NAME = "payment-service"
TOPIC = "logs_stream"

def generate_log():
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "service": SERVICE_NAME,
        "latency_ms": random.randint(50, 300),
        "error": random.random() < 0.1,
        "level": "ERROR" if random.random() < 0.1 else "INFO"
    }

if __name__ == "__main__":
    print("📤 Producer started...")
    while True:
        log = generate_log()
        producer.send(TOPIC, log)
        print("Sent:", log)
        time.sleep(1)
