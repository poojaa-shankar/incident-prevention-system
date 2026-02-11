import time
import random
import json
from datetime import datetime

SERVICE_NAME = "payment-service"

def generate_log():
    latency = random.randint(50, 300)  # milliseconds
    error = random.random() < 0.1       # 10% chance of error

    log = {
        "timestamp": datetime.utcnow().isoformat(),
        "service": SERVICE_NAME,
        "latency_ms": latency,
        "error": error,
        "level": "ERROR" if error else "INFO",
        "message": "Request failed" if error else "Request successful"
    }

    return log

if __name__ == "__main__":
    while True:
        log = generate_log()
        print(json.dumps(log))
        time.sleep(1)
