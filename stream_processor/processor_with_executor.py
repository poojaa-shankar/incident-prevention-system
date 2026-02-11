import os
from kafka import KafkaConsumer
import json, time, pickle, numpy as np
from collections import deque
from decision_engine.decision import make_decision
from executor.executor import execute_action
from explainability.explain import explain

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "model", "incident_model.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

WINDOW = 10
events = deque()
last = time.time()

consumer = KafkaConsumer(
    "logs_stream",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode())
)

print("🤖 Full system running")

for msg in consumer:
    now = time.time()
    events.append((now, msg.value))

    while events and now - events[0][0] > WINDOW:
        events.popleft()

    if now - last >= WINDOW:
        total = len(events)
        errors = sum(e["error"] for _, e in events)
        latency = sum(e["latency_ms"] for _, e in events) / total
        error_rate = errors / total * 100

        risk = 1 - model.decision_function([[error_rate, latency]])[0]
        decision = make_decision(risk)

        print(explain(error_rate, latency, risk, decision))
        execute_action(decision)

        last = now
