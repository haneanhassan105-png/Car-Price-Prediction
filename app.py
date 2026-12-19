
import streamlit as st
import pandas as pd
import joblib
import requests

# Page Configuration
st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# Load Model and Dataset
model = joblib.load("models/car_price_model.pkl")
data = pd.read_csv("dataset/UsedCarInfo.csv")

# Prepare Options
brands = sorted(data["brand"].dropna().unique().tolist())
transmissions = sorted(data["transmission"].dropna().unique().tolist())
fuel_types = sorted(data["fuel_type"].dropna().unique().tolist())

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    width: 100%;
    height: 45px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🚗 Car Price Prediction")
st.markdown("### Discover the estimated value of your car")
st.write("Enter your car specifications below to get an estimated price.")

st.divider()

# Car Information
st.subheader("🚘 Car Information")

col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox("Car Brand", brands)

    transmission = st.selectbox("Transmission", transmissions)

    year = st.number_input(
        "Year of Manufacture",
        min_value=1961,
        max_value=2026,
        value=2020
    )

    energy = st.number_input(
        "Engine Capacity (cc)",
        min_value=50,
        max_value=5700,
        value=1500
    )

with col2:
    brand_models = sorted(
        data.loc[data["brand"] == brand, "model"]
        .dropna().unique().tolist()
    )

    car_model = st.selectbox("Car Model", brand_models)

    fuel_type = st.selectbox("Fuel Type", fuel_types)

    kilometers = st.number_input(
        "Kilometers Run",
        min_value=0,
        max_value=950000,
        value=50000
    )

st.divider()

# Currency Selection
currency = st.selectbox(
    "Choose Display Currency",
    ["BDT - Bangladeshi Taka", "EGP - Egyptian Pound"]
)

# Prediction
if st.button("Predict Price 🚀"):

    input_data = pd.DataFrame([{
        "brand": brand,
        "model": car_model,
        "transmission": transmission,
        "fuel_type": fuel_type,
        "year_of_manufacture": year,
        "energy_capacity": energy,
        "kilometers_run": kilometers
    }])

    predicted_price = model.predict(input_data)[0]

    st.markdown("### Estimated Car Price")

    if currency == "BDT - Bangladeshi Taka":

        st.success(f"৳ {predicted_price:,.2f}")
        st.caption("Currency: Bangladeshi Taka (BDT)")

    else:
        try:
            response = requests.get(
                "https://open.er-api.com/v6/latest/BDT",
                timeout=10
            )

            response.raise_for_status()
            exchange_data = response.json()

            if exchange_data["result"] != "success":
                raise ValueError("Exchange rate unavailable")

            exchange_rate = exchange_data["rates"]["EGP"]

            egyptian_price = predicted_price * exchange_rate

            st.success(f"{egyptian_price:,.2f} EGP")

            st.caption(
                f"1 BDT = {exchange_rate:.4f} EGP"
            )

            st.caption(
                "Converted from Bangladeshi Taka to Egyptian Pound."
            )

        except Exception:
            st.error(
                "Could not get the exchange rate. Please try again."
            )

st.divider()

st.caption("Car Price Prediction | Machine Learning Project")
