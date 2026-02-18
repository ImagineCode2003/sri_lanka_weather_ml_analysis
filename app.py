import streamlit as st
import joblib

model = joblib.load("weather_model.pk1")
st.title("🌦️ Sri Lanka Weather Predictor")

humidity = st.slider("Humidity (%): ", 0, 100, 60)
rainfall = st.slider("Rainfall (mm): ", 0, 50, 5)
wind = st.slider("Wind Speed (km/h): ", 0.0, 36.0, 10.0)

wind_ms = wind / 3.6

if st.button("Predict Temperature"):
    result = model.predict([[humidity, rainfall, wind]])
    st.success(f"Predicted Temperature: {result[0]: .2f} °C")


