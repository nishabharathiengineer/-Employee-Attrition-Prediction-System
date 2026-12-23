
import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from typing import Dict, Any

# Load saved ML model and preprocessing objects
model_data = joblib.load(
    r"C:\Users\nisha\Downloads\employee_attrition_model.pkl"
)

model = model_data["model"]
encoder = model_data["encoder"]
scaler = model_data["scaler"]

num_cols = model_data["num_cols"]
cat_cols = model_data["cat_cols"]
feature_columns = model_data["feature_columns"]

# Create FastAPI application
app = FastAPI(
    title="Employee Attrition Prediction API",
    description="Predict employee attrition using Machine Learning",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Employee Attrition Prediction API is running!"
    }


@app.post("/predict")
def predict(data: Dict[str, Any]):

    try:
        # Check required input features
        required_cols = num_cols + cat_cols
        missing_cols = [
            col for col in required_cols if col not in data
        ]

        if missing_cols:
            raise HTTPException(
                status_code=400,
                detail={"missing_features": missing_cols}
            )

        # Create input DataFrame
        input_df = pd.DataFrame(
            [[data[col] for col in required_cols]],
            columns=required_cols
        )

        # Encode categorical features
        encoded_data = encoder.transform(input_df[cat_cols])

        encoded_df = pd.DataFrame(
            encoded_data,
            columns=encoder.get_feature_names_out(cat_cols)
        )

        # Combine numerical and encoded features
        final_df = pd.concat(
            [input_df[num_cols], encoded_df],
            axis=1
        )

        # Keep original training feature order
        final_df = final_df[feature_columns]

        # Scale input data
        scaled_data = scaler.transform(final_df)

        # Predict attrition
        prediction = model.predict(scaled_data)[0]

        # Get prediction probability
        probabilities = model.predict_proba(scaled_data)[0]
        yes_index = list(model.classes_).index("Yes")

        return {
            "prediction": str(prediction),
            "attrition_probability": round(
                float(probabilities[yes_index]) * 100, 2
            )
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
