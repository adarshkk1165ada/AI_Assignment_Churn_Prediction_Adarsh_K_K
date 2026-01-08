from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# Initialize FastAPI app
# --------------------------------------------------
app = FastAPI(title="Churn Prediction API")

# --------------------------------------------------
# Resolve project root directory
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# --------------------------------------------------
# Load trained artifacts
# --------------------------------------------------
model = joblib.load(BASE_DIR / "models" / "logistic_regression_model.pkl")
feature_columns = joblib.load(BASE_DIR / "models" / "feature_columns.pkl")
scaler = joblib.load(BASE_DIR / "models" / "scaler.pkl")

# --------------------------------------------------
# Home route
# --------------------------------------------------
@app.get("/")
def home():
    return {"message": "Churn Prediction API is running"}

# --------------------------------------------------
# Prediction route
# --------------------------------------------------
@app.post("/predict")
def predict_churn(data: dict):

    # 1. Convert input to DataFrame
    input_df = pd.DataFrame([data])

    # 2. Add missing columns (model expects full feature set)
    for col in feature_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    # 3. Reorder columns exactly as training
    input_df = input_df[feature_columns]

    # 4. Scale numerical columns
    num_cols = ['SeniorCitizen', 'tenure', 'MonthlyCharges', 'TotalCharges']
    input_df[num_cols] = scaler.transform(input_df[num_cols])

    # 5. Predict
    prediction = model.predict(input_df)[0]

    return {"churn_prediction": prediction}
