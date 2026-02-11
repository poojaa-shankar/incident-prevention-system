from kafka import KafkaConsumer
import json, time
from collections import deque

WINDOW = 10
events = deque()

consumer = KafkaConsumer(
    "logs_stream",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode())
)

last = time.time()

for msg in consumer:
    now = time.time()
    events.append((now, msg.value))

    while events and now - events[0][0] > WINDOW:
        events.popleft()

    if now - last >= WINDOW:
        total = len(events)
        errors = sum(e["error"] for _, e in events)
        avg_latency = sum(e["latency_ms"] for _, e in events) / total

        print(f"Errors: {errors}, Avg Latency: {avg_latency:.2f}")
        last = now
