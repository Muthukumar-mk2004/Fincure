import streamlit as st
import pickle
import numpy as np

# Load model (FIXED)
with open("insurance_model.pkl", "rb") as f:
    model = pickle.load(f)


st.set_page_config(page_title="Insurance Charges Predictor", layout="centered")
st.title("🩺 Insurance Charges Prediction App")

st.markdown("Provide the required information to predict **insurance charges**.")

# Inputs matching the model's training features
gender = st.selectbox("Gender", ["Male", "Female"])
smoker = st.selectbox("Smoker?", ["Yes", "No"])
past_consultations = st.number_input("Past Consultations", min_value=0, max_value=50, step=1)
hospital_exp = st.number_input("Hospital Expenditure (₹)", min_value=0, max_value=1000000, step=1000)
annual_salary = st.number_input("Annual Salary (₹)", min_value=10000, max_value=10000000, step=10000)

# Encode categorical inputs
gender_enc = 1 if gender == "Male" else 0
smoker_enc = 1 if smoker == "Yes" else 0

# Final feature vector
input_data = np.array([[gender_enc, smoker_enc, past_consultations, hospital_exp, annual_salary]])

# Prediction
if st.button("Predict Insurance Charges"):
    prediction = model.predict(input_data)[0]
    st.success(f"🧾 Estimated Insurance Charges: ₹ {prediction:,.2f}")

