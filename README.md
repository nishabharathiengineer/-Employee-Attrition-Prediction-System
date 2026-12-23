# Employee Attrition Prediction & Retention Analytics System

## Project Overview
A Machine Learning-based application that predicts employee attrition using HR analytics data and helps organizations understand employee retention risks.

## Technologies Used
- Python
- Pandas, NumPy
- Scikit-learn
- XGBoost
- FastAPI
- Streamlit

## Machine Learning Models
- Logistic Regression
- Random Forest
- XGBoost

## Model Evaluation
Models were compared using Accuracy, Precision, Recall and F1-score.

Selected Model: Balanced Logistic Regression.

## Application Features
- Employee information input
- Employee attrition prediction
- Attrition probability display
- FastAPI REST API
- Interactive Streamlit interface

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start FastAPI:

```bash
uvicorn main:app --reload
```

Start Streamlit in another terminal:

```bash
streamlit run streamlit_app.py
```

## Author
Machine Learning Project
