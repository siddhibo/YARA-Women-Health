from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import pickle
import os

# Set paths relative to this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "../ml_training/model.pkl")
scaler_path = os.path.join(BASE_DIR, "../ml_training/scaler.pkl")

# Initialize the API
app = FastAPI(title="PCOS Prediction API", version="1.0")

# ✅ Enable CORS for frontend on port 8080
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and scaler
with open(model_path, "rb") as f:
    model = pickle.load(f)

with open(scaler_path, "rb") as f:
    scaler = pickle.load(f)

# Define the input schema
class PCOSInput(BaseModel):
    age: float
    weight: float
    height: float
    bmi: float
    blood_group: int
    cycle: int
    cycle_length: float
    marriage_years: float
    pregnant: int
    abortions: int
    hip: float
    waist: float
    weight_gain: int
    hair_growth: int
    skin_darkening: int
    hair_loss: int
    pimples: int
    fast_food: int
    exercise: int

# Define the prediction endpoint
@app.post("/predict")
def predict_pcos(data: PCOSInput):
    input_values = np.array([[v for v in data.dict().values()]])
    input_scaled = scaler.transform(input_values)
    prediction = model.predict(input_scaled)[0]
    return {"prediction": int(prediction), "meaning": "1 = PCOS likely, 0 = unlikely"}