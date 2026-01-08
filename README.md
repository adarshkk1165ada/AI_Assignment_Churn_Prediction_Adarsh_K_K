# Customer Churn Prediction – AI Assignment

## Overview

This project implements an end-to-end **Customer Churn Prediction System** using Machine Learning and **FastAPI**.

The objective is to predict whether a customer is likely to churn (`Yes` / `No`) based on customer attributes such as tenure, service usage, contract type, and billing details.

This project is designed to clearly demonstrate:
- Data preprocessing and feature handling
- Machine learning model building and evaluation
- Explanation of model logic and decisions
- Deployment of a trained model using FastAPI
- Clean, reproducible, and professional project structure

---

## Project Structure

```text
AI_Assignment_Churn_prediction_Adarsh_K_K/
├── data/
│   ├── raw/
│   │   └── churn.csv
│   └── processed/
│       ├── churn_cleaned.csv
│       ├── X_preprocessed.csv
│       └── y.csv
│
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_understanding.ipynb
│   ├── 03_preprocessing.ipynb
│   └── 04_model_building.ipynb
│
├── models/
│   ├── logistic_regression_model.pkl
│   ├── feature_columns.pkl
│   └── scaler.pkl
│
├── api/
│   └── app.py
│
├── docs/
│   └── deployment_notes.md
│
├── results/
│   └── eda/
│       ├── churn_distribution.png
│       └── tenure_distribution.png
│
├── requirements.txt
├── .gitignore
└── README.md



####         Dataset         ####


The dataset is provided as a CSV file.

Target variable: Churn (Yes / No)

Contains both numerical and categorical features.

Both raw and processed datasets are included to clearly show the data cleaning and preprocessing steps.


###         Data Preprocessing       ###


Key preprocessing steps include:

Handling missing values

Converting data types where required

One-hot encoding of categorical variables

Feature scaling using StandardScaler

Train–test split with stratification

Preprocessing artifacts (scaler and feature order) are saved to ensure consistency during prediction.

###         Model Building       ###


Two machine learning models were trained and evaluated:

Logistic Regression

Random Forest Classifier



###      Evaluation Metrics     ###


Models were evaluated using:

Accuracy – overall correctness

Precision – correctness of churn predictions

Recall – ability to identify churned customers

F1-score – balance between precision and recall

Logistic Regression provided the best overall balance and was selected for deployment due to its stability and interpretability.

Model Explanation
Logistic Regression assigns weights to each feature:

Positive weights increase churn probability

Negative weights decrease churn probability

Key observations:

Longer tenure reduces churn likelihood

Contract type and payment method influence retention

Higher charges may increase churn risk



###      API Deployment (FastAPI)    ###


The trained model is deployed as a REST API using FastAPI.

  ##  Why FastAPI?  ##
Lightweight and fast

Automatic interactive documentation

Commonly used in production ML systems



###       Setup Instructions      ###

System Requirements
Python 3.10+ (tested on Python 3.11)

OS: Windows / Linux / macOS

Git

###  Environment Setup     ###

Clone the repository

bash
Copy code
git clone <repository-url>
cd AI_Assignment_Churn_prediction_Adarsh_K_K

Create and activate a virtual environment

bash
Copy code
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux / macOS

Install dependencies

bash
Copy code
pip install -r requirements.txt



###       Running Notebooks      ###
Open notebooks using Jupyter Notebook or the VS Code Jupyter extension.
Execute in the following order:

01_data_ingestion.ipynb

02_data_understanding.ipynb

03_preprocessing.ipynb

04_model_building.ipynb



###     Running the API    ###

bash
Copy code
uvicorn api.app:app --host 127.0.0.1 --port 8001
Open the interactive API documentation at:

arduino
Copy code
http://127.0.0.1:8001/docs



###      Making Predictions    ###

Example Request
json
Copy code
{
  "SeniorCitizen": 0,
  "tenure": 12,
  "MonthlyCharges": 70,
  "TotalCharges": 840,
  "gender_Male": 1,
  "Partner_Yes": 0
}
Example Response
json
Copy code
{
  "churn_prediction": "No"
}



###           Deployment Notes          ###


This project demonstrates local deployment using FastAPI.

The API runs while the server process is active.

All training-time preprocessing steps are preserved for prediction.

The same API can be deployed to cloud platforms without code changes.

See docs/deployment_notes.md for additional details.




###          Improvement Ideas       ###


Hyperparameter tuning

Handling class imbalance

Feature selection

Advanced ensemble models

Optional UI layer for non-technical users



###        Conclusion       ###


This project demonstrates a complete machine learning workflow:
data preprocessing, model training, evaluation, explanation, and deployment.

The focus is on clarity, correctness, and reproducibility.