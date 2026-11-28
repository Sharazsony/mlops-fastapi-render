# main.py - FastAPI app that serves the Iris model
import os
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

bundle = joblib.load(os.path.join(os.path.dirname(__file__), "model.joblib"))
model = bundle["model"]
classes = bundle["classes"]

app = FastAPI(title="Iris Flower Predictor - MLOps Lab",
              description="Send 4 flower measurements, get back the flower type.")


class IrisInput(BaseModel):
    sepal_length: float = Field(..., examples=[5.1])
    sepal_width: float = Field(..., examples=[3.5])
    petal_length: float = Field(..., examples=[1.4])
    petal_width: float = Field(..., examples=[0.2])


@app.get("/")
def home():
    return {"message": "Iris model API is running. Go to /docs to test it."}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(data: IrisInput):
    features = [[data.sepal_length, data.sepal_width,
                 data.petal_length, data.petal_width]]
    idx = int(model.predict(features)[0])
    confidence = float(model.predict_proba(features)[0][idx])
    return {"prediction": classes[idx], "confidence": round(confidence, 3)}
