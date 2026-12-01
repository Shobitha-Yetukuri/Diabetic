import streamlit as st
import joblib
import numpy as np
# Load model and scaler
model=joblib.load('m.pkl')
st.set_page_config(page_title="Diabetic Diagnosis", page_icon="🩺")
st.title("🩺 Diabetic Diagnosis")
st.write("Enter the feature values below to predict the diagnosis.")
# User Inputs
Gender = st.number_input("Gender", min_value=0.0, format="%.4f")
OGTT = st.number_input("OGTT", min_value=0.0, format="%.4f")
DBP = st.number_input("DBP", min_value=0.0, format="%.4f")
BMI = st.number_input("BMI", min_value=0.0, format="%.4f")
Age = st.number_input("Age", min_value=0.0, format="%.4f")
if st.button("Diabetic"):
    input_data = np.array([[
        Gender,
        OGTT,
        DBP,
        BMI,
        Age
    ]])
    # Predict
    prediction = model.predict(input_data)
    # Display Result
    if prediction[0] == "YES" or prediction[0] == 1:
        st.error("🔴 Diagnosis: YES")
    else:
        st.success("🟢 Diagnosis: NO")