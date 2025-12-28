import streamlit as st
import pandas as pd
import pickle
import numpy as np

model = pickle.load(open('traffic_model.pkl', 'rb'))

st.title("🚦 Civil Engineering: Traffic Predictor")
st.markdown("---")

# Buttons for your 4 inputs
day = st.sidebar.selectbox("Day", [0,1,2,3,4,5,6], format_func=lambda x: ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][x])
hour = st.sidebar.slider("Hour (0-23)", 0, 23, 8)
road = st.sidebar.selectbox("Road Type", [1,2,3], format_func=lambda x: ['Urban', 'Highway', 'Rural'][x-1])
weather = st.sidebar.selectbox("Weather", [1,2,3], format_func=lambda x: ['Clear', 'Rainy', 'Storm'][x-1])

if st.button("Predict Volume"):
    features = np.array([[day, hour, road, weather]])
    prediction = model.predict(features)
    st.header(f"Result: {int(prediction[0])} vehicles/hr")

    # Engineering Advice
    if prediction[0] > 1500:
        st.error("⚠️ HIGH CONGESTION: Adjust signal timing.")
    else:
        st.success("✅ Normal Flow: Road at stable capacity.")
