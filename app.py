import streamlit as st
import joblib
import numpy as np
from PIL import Image

st.set_page_config(layout="wide")

bg = Image.open("asteroid.jpg")
st.image(bg, use_container_width=True)
st.title("Asteroid Hazard Prediction")
model = joblib.load('D:/ML_learn/Supervised/Project/asteroid_model.pkl')

st.subheader("Asteroid Parameters")
absolute_magnittude = st.number_input("Absolute Magnitude (H)")
estimated_diameter_min = st.number_input("Estimated Diameter Min (km)")
estimated_diameter_max = st.number_input("Estimated Diameter Max (km)")
velocity = st.number_input("Relative Velocity (km/s)")
miss_distance = st.number_input("Miss Distance (km)")

predict = st.button("Predict")

st.subheader("Prediction")
if predict:
    x = np.array([[absolute_magnittude, estimated_diameter_min, estimated_diameter_max, velocity, miss_distance]])
    pred = model.predict(x)[0]

    if pred == 1:
        st.error("Potentially Hazardous Asteroid")

    else:
        st.success("Safe")


        