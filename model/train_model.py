import os
import pickle
import numpy as np
from sklearn.ensemble import IsolationForest

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "model", "incident_model.pkl")

# Generate normal behavior data
X = []
for _ in range(500):
    X.append([
        np.random.uniform(0, 5),     # error rate %
        np.random.uniform(50, 200)   # latency ms
    ])

# Train model
model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X)

# Save model
with open(MODEL_PATH, "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved at:")
print(MODEL_PATH)
