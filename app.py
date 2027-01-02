
import streamlit as st
import pandas as pd
import joblib
from datetime import date

st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗"
)

# Load trained model
saved_model = joblib.load("used_car_price_model.joblib")
model = saved_model["model"]
feature_columns = saved_model["feature_columns"]

st.title("🚗 Used Car Price Prediction")

st.write(
    "Enter the vehicle details below to estimate its price "
    "using a trained Random Forest model."
)

# Get available categories from the trained features
def get_categories(prefix):
    return [
        col[len(prefix):]
        for col in feature_columns
        if col.startswith(prefix)
    ]

st.subheader("Vehicle Details")

brand_options = get_categories("Brand_")
model_options = get_categories("model_")
transmission_options = get_categories("Transmission_")
owner_options = get_categories("Owner_")
fuel_options = get_categories("FuelType_")

brand = st.selectbox("Vehicle brand", ["Other / baseline"] + brand_options)
car_model = st.selectbox("Vehicle model", ["Other / baseline"] + model_options)
transmission = st.selectbox("Transmission", ["Other / baseline"] + transmission_options)
owner = st.selectbox("Owner type", ["Other / baseline"] + owner_options)
fuel = st.selectbox("Fuel type", ["Other / baseline"] + fuel_options)

year = st.number_input(
    "Year of manufacture",
    min_value=1980,
    max_value=date.today().year,
    value=2020
)

mileage = st.number_input(
    "Mileage (km)",
    min_value=0,
    value=50000
)

if st.button("Predict car price"):

    # Create a row with exactly the model's training features
    input_data = pd.DataFrame(
        [[0] * len(feature_columns)],
        columns=feature_columns
    )

    # Set numerical features
    values = {
        "Year": year,
        "Age": date.today().year - year,
        "kmDriven": mileage,
        "PostedYear": date.today().year,
        "PostedMonth": date.today().month,
        "PostedDay": date.today().day
    }

    for column, value in values.items():
        if column in input_data.columns:
            input_data.loc[0, column] = value

    # Set selected categorical features
    selections = {
        "Brand_": brand,
        "model_": car_model,
        "Transmission_": transmission,
        "Owner_": owner,
        "FuelType_": fuel
    }

    for prefix, selected in selections.items():
        if selected != "Other / baseline":
            column = prefix + selected
            if column in input_data.columns:
                input_data.loc[0, column] = 1

    # Predict price
    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated car price: ₹{prediction:,.2f}"
    )

    st.caption(
        "Prediction is an estimate based on the trained model. "
        "Unselected categories use the model's reference category."
    )
