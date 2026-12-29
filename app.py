import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗"
)

st.title("🚗 Used Car Price Prediction")

st.write("Welcome to my machine learning project!")

st.subheader("Project Overview")

st.write(
    "This application uses machine learning "
    "to predict used car prices."
)

st.success("Application running successfully!")

brand = st.selectbox(
    "Vehicle brand",
    ["Toyota", "Volkswagen", "BMW", "Ford"]
)

year = st.selectbox(
    "Year of manufacture",
    [2024, 2023, 2022, 2021, 2020]
)

fuel = st.selectbox(
    "Fuel type",
    ["Petrol", "Diesel", "Hybrid", "Electric"]
)

mileage = st.number_input(
    "Mileage (km)",
    min_value=0,
    value=50000
)

if st.button("Predict car price"):
    st.write("Your vehicle details have been submitted!")