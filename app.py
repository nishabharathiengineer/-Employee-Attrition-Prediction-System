import streamlit as st
import joblib
import requests

# Load model details
data = joblib.load(
    r"C:\Users\nisha\Downloads\employee_attrition_model.pkl"
)

num_cols = data["num_cols"]
cat_cols = data["cat_cols"]
encoder = data["encoder"]

st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="📊",
    layout="wide"
)

# Design
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
h1, h2, h3 {
    color: #17365d;
}
div.stButton > button {
    background-color: #17365d;
    color: white;
    width: 100%;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)

# Heading
st.title("Employee Attrition Prediction")
st.write("HR Analytics | Machine Learning Based Prediction")
st.info("Enter employee details to predict attrition.")

# Input form
with st.form("employee_form"):

    st.subheader("Personal & Job Information")

    employee = {}

    cols = st.columns(3)

    for i, col in enumerate(num_cols):
        with cols[i % 3]:
            employee[col] = st.number_input(
                col, min_value=0, value=0
            )

    st.subheader("Employee Category Details")

    cols = st.columns(2)

    for i, (col, values) in enumerate(
        zip(cat_cols, encoder.categories_)
    ):
        with cols[i % 2]:
            employee[col] = st.selectbox(
                col, list(values)
            )

    submit = st.form_submit_button("Predict Attrition")

# Prediction
if submit:

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=employee
        )

        if response.status_code == 200:

            result = response.json()

            st.subheader("Prediction Results")

            if result["prediction"] == "Yes":
                st.error("Employee may leave the company.")
            else:
                st.success("Employee is likely to stay.")

            st.metric(
                "Model Attrition Score",
                str(result["attrition_probability"]) + "%"
            )

        else:
            st.error(response.text)

    except requests.exceptions.ConnectionError:
        st.error("Please start FastAPI first.")

st.divider()

st.caption(
    "Employee Attrition Prediction & Retention Analytics System"
)
