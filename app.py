import streamlit as st
import pickle
import numpy as np

# Aapki saved model file ka exact naam 'rain' hai
with open ("random_forest_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Rain Prediction App")

# Apne dataset ke columns ke mutabiq inputs
temperature = st.number_input("Temperature", value=25.0)
humidity = st.number_input("Humidity", value=60.0)
wind_speed = st.number_input("Wind Speed", value=10.0)
cloud_cover = st.number_input("Cloud Cover", value=50.0)
pressure = st.number_input("Pressure", value=1013.0)

if st.button("Predict"):
    features = np.array([[temperature, humidity, wind_speed, cloud_cover, pressure]])
    prediction = model.predict(features)
    if prediction[0] == 1 or str(prediction[0]).lower() == "rain":
        st.success("Prediction: Rain")
    else:
        st.info("Prediction: No Rain")