from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

# ==============================
# CORS
# ==============================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==============================
# LOAD MODEL + SCALER
# ==============================

model = joblib.load("../model/house_model.pkl")
scaler = joblib.load("../model/scaler.pkl")

# ==============================
# INPUT SCHEMA
# ==============================

class HouseData(BaseModel):
    bedrooms: int
    bathrooms: float
    sqft_living: int
    floors: float
    waterfront: int
    condition: int

# ==============================
# HOME ROUTE
# ==============================

@app.get("/")
def home():
    return {
        "message": "HomeWorth AI API Running"
    }

# ==============================
# PREDICTION ROUTE
# ==============================

@app.post("/predict")
def predict(data: HouseData):

    features = np.array([[
        data.bedrooms,
        data.bathrooms,
        data.sqft_living,
        data.floors,
        data.waterfront,
        data.condition
    ]])

    scaled_features = scaler.transform(features)

    prediction = model.predict(scaled_features)

    return {
        "predicted_price": round(prediction[0], 2)
    }