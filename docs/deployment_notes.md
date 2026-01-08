# Deployment Notes – Churn Prediction System

## 1. What “Deployment” Means in This Project

In this project, deployment means:
- Packaging a trained machine learning model
- Exposing it through an API
- Making predictions accessible to other software systems

This is **local deployment**, which demonstrates correct engineering practice.
Cloud deployment (AWS/GCP) is an infrastructure extension.

---

## 2. Training–Prediction Consistency (Most Important Concept)

The model was **not trained on raw CSV data**.

During training, data went through:
- Missing value handling
- One-hot encoding for categorical features
- Feature scaling for numerical features
- Fixed feature column ordering

Because of this:

> **Prediction input must follow the same transformations as training input.**

To guarantee consistency, the following artifacts were saved:
- `logistic_regression_model.pkl` – trained model
- `feature_columns.pkl` – exact feature order expected by the model
- `scaler.pkl` – numerical feature scaler used during training

These files allow the API to rebuild the correct input format during prediction.

---

## 3. Why the API Uses JSON

The model itself does **not understand JSON**.
It only accepts numerical arrays.

JSON is used because:
- It is the standard format for APIs
- It is language-agnostic
- It works well over HTTP

Prediction flow:User Input → JSON → DataFrame → Numerical Array → Model → Prediction

JSON is a **transport format**, not a training format.

---

## 4. Do Real Users Enter JSON?

No.

Real users typically interact through:
- Web forms
- Dashboards
- Mobile apps

These interfaces:
- Collect inputs in a user-friendly way
- Convert them to JSON internally
- Send JSON to the API

Tools like **Streamlit** can be used as a frontend, but are optional.

---

## 5. API Availability and Scope

This API runs locally using FastAPI and Uvicorn.

- The API is accessible **only while the server is running**
- When the laptop is off or the process stops, the API stops
- This is expected behavior for local deployment

The same API can be deployed to cloud platforms without code changes.

---

## 6. Why This Deployment Is Valid

This deployment proves:
- Model reproducibility
- Correct preprocessing logic
- API integration
- Real-world ML system understanding

It satisfies the deployment requirement of the assignment.
