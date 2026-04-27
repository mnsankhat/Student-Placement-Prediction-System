import streamlit as st
import pickle
import numpy as np

st.title("Student Placement Predictor")

# Load model safely
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# User Inputs
cgpi = st.number_input("Enter CGPI", min_value=0.0, max_value=10.0, step=0.1)
iq = st.number_input("Enter IQ", min_value=0.0, max_value=200.0, step=1.0)


# Predict Button
if st.button("Predict"):
   
 while cgpi <= 10:
    cgpi = cgpi+0.5
    iq = iq+10 
    input_data = np.array([[cgpi, iq]])
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.success("Placement ho jayega ✅")
    else:
        st.error("Placement nahi hoga ❌")
