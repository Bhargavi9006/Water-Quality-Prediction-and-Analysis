
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Water Quality Prediction",
    page_icon="💧",
    layout="wide"
)

st.title("💧 Water Quality Prediction")
st.write(
    "Predict water potability using Machine Learning models."
)

@st.cache_resource
def load_models():
    return {
        "Logistic Regression": joblib.load(
            "saved_models/logistic_regression.pkl"
        ),
        "Decision Tree": joblib.load(
            "saved_models/decision_tree.pkl"
        ),
        "Random Forest": joblib.load(
            "saved_models/random_forest.pkl"
        )
    }

try:
    models = load_models()
    st.success("Models loaded successfully!")

    st.subheader("Enter Water Quality Parameters")

    with st.form("water_form"):

        col1, col2, col3 = st.columns(3)

        with col1:
            ph = st.number_input("pH", value=7.0)
            hardness = st.number_input("Hardness", value=196.0)
            solids = st.number_input("Solids", value=22000.0)

        with col2:
            chloramines = st.number_input("Chloramines", value=7.0)
            sulfate = st.number_input("Sulfate", value=333.0)
            conductivity = st.number_input("Conductivity", value=426.0)

        with col3:
            organic_carbon = st.number_input("Organic Carbon", value=14.0)
            trihalomethanes = st.number_input("Trihalomethanes", value=66.0)
            turbidity = st.number_input("Turbidity", value=4.0)

        model_name = st.selectbox(
            "Select Machine Learning Model",
            list(models.keys())
        )

        submit = st.form_submit_button("Predict Potability")

    if submit:

        input_data = pd.DataFrame([{
            "ph": ph,
            "Hardness": hardness,
            "Solids": solids,
            "Chloramines": chloramines,
            "Sulfate": sulfate,
            "Conductivity": conductivity,
            "Organic_carbon": organic_carbon,
            "Trihalomethanes": trihalomethanes,
            "Turbidity": turbidity
        }])

        prediction = models[model_name].predict(input_data)[0]

        st.subheader("Prediction Result")

        if prediction == 1:
            st.success("Predicted Result: Potable")
        else:
            st.warning("Predicted Result: Non-Potable")

        st.write("Selected Model:", model_name)

        st.info(
            "This is an educational ML prediction, not a "
            "certification of drinking-water safety. "
            "Laboratory testing is required."
        )

except Exception as e:
    st.error(f"Unable to load or run the model: {e}")
