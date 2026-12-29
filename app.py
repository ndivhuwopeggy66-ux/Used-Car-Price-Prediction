import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗"
)

st.title("🚗 Used Car Price Prediction")

st.write("""
Welcome to my Used Car Price Prediction application.

This project uses machine learning to estimate
the prices of used vehicles.
""")

st.subheader("Project Overview")

st.write("Developed using Python, Pandas and Scikit-learn.")

st.success("Welcome! Your application is running.")