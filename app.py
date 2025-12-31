from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from user_input import UserInput
import pickle
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler, OrdinalEncoder
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "diabetes_model.pkl"

app = FastAPI()
scaler = StandardScaler()
# Load the model
with MODEL_PATH.open("rb") as f:
    model = pickle.load(f)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# You need to recreate the preprocessing steps used during training
# This should match exactly what you used in model.py
# Update your preprocess_input function in app.py:
def preprocess_input(data_dict):
    """
    Since you're using a Pipeline with preprocessing,
    you don't need manual preprocessing - the pipeline handles it!
    """
    # Create DataFrame with the exact same column names as training
    df = pd.DataFrame([data_dict])

    # Calculate BMI from height and weight
    df["bmi"] = df["weight"] / (df["height"] ** 2)

    # Remove height and weight as they're not in the training features
    expected_columns = [
        "gender",
        "age",
        "hypertension",
        "heart_disease",
        "smoking_history",
        "bmi",
        "HbA1c_level",
        "blood_glucose_level",
    ]
    df = df[expected_columns]

    return df  # Return DataFrame, not values, since pipeline expects DataFrame


@app.get("/health")
def health_check():
    """
    Health check endpoint to verify the service is running.
    """
    return JSONResponse(content={"status": "ok"}, status_code=200)


@app.get("/version")
def version():
    """
    Version endpoint to return the current version of the API.
    """
    return JSONResponse(content={"version": "1.0.0"}, status_code=200)


@app.post("/predict")
def predict_result(data: UserInput):
    try:
        # Convert UserInput to dictionary
        input_data = {
            "gender": data.gender,
            "age": data.age,
            "hypertension": data.hypertension if data.hypertension is not None else 0,
            "heart_disease": (
                data.heart_disease if data.heart_disease is not None else 0
            ),
            "smoking_history": data.smoking_history,
            "weight": data.weight,
            "height": data.height,
            "HbA1c_level": (
                data.HbA1c_level if data.HbA1c_level is not None else 5.0
            ),  # Default value
            "blood_glucose_level": (
                data.blood_glucose_level
                if data.blood_glucose_level is not None
                else 100.0
            ),  # Default value
        }

        # Preprocess the input
        processed_input = preprocess_input(input_data)

        # Make prediction using the pipeline (no need for manual preprocessing)
        prediction = model.predict(processed_input)[0]

        return JSONResponse(
            status_code=200,
            content={
                "prediction": int(prediction),
                "message": "Diabetes" if prediction == 1 else "No Diabetes",
            },
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    # host="0.0.0.0" makes the server accessible from any network interface
    uvicorn.run(
        "app:app",  # "<module_name>:<FastAPI instance name>"
        host="0.0.0.0",
        port=8000,
        reload=True,  # remove in production
    )
