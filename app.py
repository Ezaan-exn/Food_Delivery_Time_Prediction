import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("food_delivery_model.pkl")
columns = joblib.load("columns.pkl")

st.set_page_config(
    page_title="Food Delivery Time Prediction",
    page_icon="🚚",
    layout="centered"
)

st.title("🚚 Smart Food Delivery Time Prediction")

st.write("Predict the estimated food delivery time using Machine Learning.")
# User Inputs

distance = st.number_input(
    "Distance (km)",
    min_value=0.1,
    max_value=100.0,
    value=5.0
)

prep_time = st.number_input(
    "Preparation Time (minutes)",
    min_value=1,
    max_value=120,
    value=20
)

experience = st.number_input(
    "Courier Experience (years)",
    min_value=0.0,
    max_value=20.0,
    value=3.0
)

weather = st.selectbox(
    "Weather",
    ["Clear", "Foggy", "Rainy", "Snowy", "Windy"]
)

traffic = st.selectbox(
    "Traffic Level",
    ["Low", "Medium", "High"]
)

time_day = st.selectbox(
    "Time of Day",
    ["Morning", "Afternoon", "Evening", "Night"]
)

vehicle = st.selectbox(
    "Vehicle Type",
    ["Bike", "Scooter", "Car"]
)

if st.button("Predict Delivery Time"):

    input_data = {
        'Distance_km': distance,
        'Preparation_Time_min': prep_time,
        'Courier_Experience_yrs': experience,

        'Weather_Foggy': 0,
        'Weather_Rainy': 0,
        'Weather_Snowy': 0,
        'Weather_Windy': 0,

        'Traffic_Level_Low': 0,
        'Traffic_Level_Medium': 0,

        'Time_of_Day_Evening': 0,
        'Time_of_Day_Morning': 0,
        'Time_of_Day_Night': 0,

        'Vehicle_Type_Car': 0,
        'Vehicle_Type_Scooter': 0
    }

    # Weather Encoding
    if weather == "Foggy":
        input_data['Weather_Foggy'] = 1
    elif weather == "Rainy":
        input_data['Weather_Rainy'] = 1
    elif weather == "Snowy":
        input_data['Weather_Snowy'] = 1
    elif weather == "Windy":
        input_data['Weather_Windy'] = 1

    # Traffic Encoding
    if traffic == "Low":
        input_data['Traffic_Level_Low'] = 1
    elif traffic == "Medium":
        input_data['Traffic_Level_Medium'] = 1

    # Time Encoding
    if time_day == "Evening":
        input_data['Time_of_Day_Evening'] = 1
    elif time_day == "Morning":
        input_data['Time_of_Day_Morning'] = 1
    elif time_day == "Night":
        input_data['Time_of_Day_Night'] = 1

    # Vehicle Encoding
    if vehicle == "Car":
        input_data['Vehicle_Type_Car'] = 1
    elif vehicle == "Scooter":
        input_data['Vehicle_Type_Scooter'] = 1

    sample = pd.DataFrame([input_data])

    prediction = model.predict(sample)

    st.success(f"Estimated Delivery Time: {prediction[0]:.2f} minutes")