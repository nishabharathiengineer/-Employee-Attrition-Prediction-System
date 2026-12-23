
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="👥",
    layout="wide"
)

# FastAPI URL
API_URL = "https://employee-attrition-api-uts1.onrender.com/predict"

# Title
st.title("Employee Attrition Prediction System")
st.write("Predict whether an employee is likely to leave the company.")

st.divider()

# Categorical options
options = {
    "BusinessTravel": [
        "Travel_Rarely",
        "Travel_Frequently",
        "Non-Travel"
    ],
    "Department": [
        "Sales",
        "Research & Development",
        "Human Resources"
    ],
    "EducationField": [
        "Life Sciences",
        "Medical",
        "Marketing",
        "Technical Degree",
        "Other",
        "Human Resources"
    ],
    "Gender": ["Male", "Female"],
    "JobRole": [
        "Sales Executive",
        "Research Scientist",
        "Laboratory Technician",
        "Manufacturing Director",
        "Healthcare Representative",
        "Manager",
        "Sales Representative",
        "Research Director",
        "Human Resources"
    ],
    "MaritalStatus": [
        "Single",
        "Married",
        "Divorced"
    ],
    "OverTime": ["Yes", "No"]
}

# Numeric features
numeric_features = [
    "Age",
    "DailyRate",
    "DistanceFromHome",
    "Education",
    "EnvironmentSatisfaction",
    "HourlyRate",
    "JobInvolvement",
    "JobLevel",
    "JobSatisfaction",
    "MonthlyIncome",
    "MonthlyRate",
    "NumCompaniesWorked",
    "PercentSalaryHike",
    "PerformanceRating",
    "RelationshipSatisfaction",
    "StockOptionLevel",
    "TotalWorkingYears",
    "TrainingTimesLastYear",
    "WorkLifeBalance",
    "YearsAtCompany",
    "YearsInCurrentRole",
    "YearsSinceLastPromotion",
    "YearsWithCurrManager"
]

# Employee form
with st.form("employee_form"):

    st.subheader("Employee Details")

    employee = {}

    st.write("### Numeric Details")

    col1, col2, col3 = st.columns(3)

    for i, feature in enumerate(numeric_features):
        with [col1, col2, col3][i % 3]:
            employee[feature] = st.number_input(
                feature,
                min_value=0,
                value=1,
                step=1
            )

    st.divider()

    st.write("### Categorical Details")

    col1, col2 = st.columns(2)

    for i, (feature, values) in enumerate(options.items()):
        with [col1, col2][i % 2]:
            employee[feature] = st.selectbox(
                feature,
                values
            )

    submit = st.form_submit_button(
        "Predict Attrition",
        use_container_width=True
    )

# Prediction
if submit:

    try:
        with st.spinner("Predicting employee attrition..."):

            response = requests.post(
                API_URL,
                json=employee,
                timeout=120
            )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction completed successfully!")

            st.subheader("Prediction Result")

            st.json(result)

        else:
            st.error(
                f"API Error: {response.status_code}"
            )
            st.write(response.text)

    except requests.exceptions.RequestException as e:

        st.error("Unable to connect to the prediction API.")
        st.write(str(e))

    except Exception as e:

        st.error("Something went wrong.")
        st.write(str(e))

