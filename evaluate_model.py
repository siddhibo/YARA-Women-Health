import pickle
import numpy as np
from sklearn.metrics import accuracy_score, classification_report
import json

# Load model and scaler
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# Sample evaluation dataset
data = [
    {
        "age": 24, "weight": 55, "height": 164, "bmi": 20.4, "blood_group": 1,
        "cycle": 1, "cycle_length": 28, "marriage_years": 1, "pregnant": 0,
        "abortions": 0, "hip": 36, "waist": 27, "weight_gain": 0,
        "hair_growth": 0, "skin_darkening": 0, "hair_loss": 0, "pimples": 0,
        "fast_food": 0, "exercise": 1, "label": 0
    },
    {
        "age": 30, "weight": 75, "height": 160, "bmi": 29.3, "blood_group": 2,
        "cycle": 0, "cycle_length": 40, "marriage_years": 4, "pregnant": 0,
        "abortions": 1, "hip": 41, "waist": 35, "weight_gain": 1,
        "hair_growth": 1, "skin_darkening": 1, "hair_loss": 1, "pimples": 1,
        "fast_food": 1, "exercise": 0, "label": 1
    },
    {
        "age": 27, "weight": 62, "height": 158, "bmi": 24.8, "blood_group": 3,
        "cycle": 1, "cycle_length": 30, "marriage_years": 2, "pregnant": 1,
        "abortions": 0, "hip": 38, "waist": 29, "weight_gain": 0,
        "hair_growth": 0, "skin_darkening": 0, "hair_loss": 0, "pimples": 0,
        "fast_food": 1, "exercise": 1, "label": 0
    },
    {
        "age": 31, "weight": 80, "height": 155, "bmi": 33.3, "blood_group": 0,
        "cycle": 0, "cycle_length": 50, "marriage_years": 5, "pregnant": 0,
        "abortions": 2, "hip": 43, "waist": 37, "weight_gain": 1,
        "hair_growth": 1, "skin_darkening": 1, "hair_loss": 1, "pimples": 1,
        "fast_food": 1, "exercise": 0, "label": 1
    }
]

# Prepare inputs and labels
X = [list(item.values())[:-1] for item in data]
y_true = [item["label"] for item in data]

# Scale inputs
X_scaled = scaler.transform(X)

# Predict
y_pred = model.predict(X_scaled)

# Show results
print("✅ Accuracy:", accuracy_score(y_true, y_pred))
print("\n📊 Classification Report:\n", classification_report(y_true, y_pred))
