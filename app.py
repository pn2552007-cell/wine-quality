
import streamlit as st
import pandas as pd
import numpy as np
import joblib


st.set_page_config(
    page_title="Wine Quality",
    page_icon="🍷"
)

@st.cache_resource
def load_model():
    return joblib.load("wine_quality.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()

st.title("🍷 Wine Quality Check")
st.write("Enter the wine features to predict its quality.")

with st.form("User inputs"):

    st.subheader("Wine Features")

    fixed = st.number_input("Fixed acidity", min_value=3.0, max_value=16.0, value=7.4)
    volatile = st.number_input("Volatile acidity", min_value=0.0, max_value=2.0, value=0.7)
    citric = st.number_input("Citric acid", min_value=0.0, max_value=1.0, value=0.0)
    residual = st.number_input("Residual sugar", min_value=0.0, max_value=20.0, value=1.9)
    chlorides = st.number_input("Chlorides", min_value=0.0, max_value=1.0, value=0.076)
    free_sulfur = st.number_input("Free sulfur dioxide", min_value=0.0, max_value=100.0, value=11.0)
    total_sulfur = st.number_input("Total sulfur dioxide", min_value=0.0, max_value=300.0, value=34.0)
    density = st.number_input("Density", min_value=0.9, max_value=1.1, value=0.9978, format="%.4f")
    ph = st.number_input("pH", min_value=2.0, max_value=5.0, value=3.51)
    sulphates = st.number_input("Sulphates", min_value=0.0, max_value=2.0, value=0.56)
    alcohol = st.number_input("Alcohol", min_value=8.0, max_value=16.0, value=9.4)

    submit = st.form_submit_button("Predict Wine Quality")

if submit:

    input_data = pd.DataFrame([[
        fixed,
        volatile,
        citric,
        residual,
        chlorides,
        free_sulfur,
        total_sulfur,
        density,
        ph,
        sulphates,
        alcohol
    ]], columns=[
        "fixed acidity",
        "volatile acidity",
        "citric acid",
        "residual sugar",
        "chlorides",
        "free sulfur dioxide",
        "total sulfur dioxide",
        "density",
        "pH",
        "sulphates",
        "alcohol"
    ])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    if prediction[0] == 1:
        st.success("Good Quality Wine! 🍷")
    else:
        st.error("Bad Quality Wine")

