import streamlit as st 
import pandas as pd
import joblib
from pathlib import Path

# 1. Load the trained machine learning model
model_path = Path(__file__).parent / "house_price_model.pkl"
model = joblib.load(model_path)

# 2. Set up the Streamlit page
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# 3. Application title and introduction
st.title("🏠 California House Price Prediction")

st.write(
    "Welcome! This application uses a trained Random Forest "
    "machine learning model to estimate house prices."
)

st.info(
    "Note: This model uses California housing area-level "
    "statistics, not the exact specifications of an individual house."
)

# 4. Collect input features
st.header("Enter Housing Information")

with st.form("house_price_form"):

    med_inc = st.number_input(
        "Median Income (in tens of thousands of dollars)",
        min_value=0.0,
        value=3.0
    )

    house_age = st.number_input(
        "Median House Age (years)",
        min_value=0.0,
        value=20.0
    )

    ave_rooms = st.number_input(
        "Average Number of Rooms",
        min_value=0.0,
        value=5.0
    )

    ave_bedrms = st.number_input(
        "Average Number of Bedrooms",
        min_value=0.0,
        value=1.0
    )

    population = st.number_input(
        "Area Population",
        min_value=0.0,
        value=1000.0
    )

    ave_occup = st.number_input(
        "Average Household Occupancy",
        min_value=0.0,
        value=3.0
    )

    latitude = st.number_input(
        "Latitude",
        min_value=32.0,
        max_value=42.0,
        value=34.0
    )

    longitude = st.number_input(
        "Longitude",
        min_value=-125.0,
        max_value=-114.0,
        value=-118.0
    )

    # 5. Prediction button
    submitted = st.form_submit_button("Predict House Price")

# 6. Make prediction when the button is clicked
if submitted:

    input_data = pd.DataFrame({
        "MedInc": [med_inc],
        "HouseAge": [house_age],
        "AveRooms": [ave_rooms],
        "AveBedrms": [ave_bedrms],
        "Population": [population],
        "AveOccup": [ave_occup],
        "Latitude": [latitude],
        "Longitude": [longitude]
    })

    prediction = model.predict(input_data)

    # The model predicts in units of $100,000
    predicted_price = prediction[0] * 100000

    # 7. Display the prediction
    st.success("Prediction completed!")

    st.subheader("Estimated House Price")

    st.write(f"## ${predicted_price:,.2f}")

    st.caption(
        "This is a machine learning estimate, not a guaranteed market price."
    )