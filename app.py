from datetime import date
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("bike_demand_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Bike Rental Prediction",
    page_icon="🚲",
    layout="centered"
)

# Application title
st.title("🚲 Bike Rental Demand Prediction")

st.write(
    "Enter the details below to predict the expected number of bike rentals."
)

# User inputs
st.header("Enter Bike Rental Details")

season_options = {
    "Spring": 1,
    "Summer": 2,
    "Fall": 3,
    "Winter": 4
}

season_name = st.selectbox(
    "Season",
    list(season_options.keys())
)

season = season_options[season_name]

selected_date = st.date_input(
    "Select Date",
    value=date(2012, 1, 1),
    min_value=date(2011, 1, 1),
    max_value=date(2012, 12, 31)
)

# Create date-based features
yr = selected_date.year - 2011
mnth = selected_date.month
day = selected_date.day
year_from_date = selected_date.year
month_from_date = selected_date.month
dayofyear = selected_date.timetuple().tm_yday

hr = st.slider("Hour", 0, 23, 12)

holiday_option = st.selectbox(
    "Holiday",
    ["No", "Yes"]
)

holiday = 1 if holiday_option == "Yes" else 0

weekday_options = {
    "Sunday": 0,
    "Monday": 1,
    "Tuesday": 2,
    "Wednesday": 3,
    "Thursday": 4,
    "Friday": 5,
    "Saturday": 6
}

weekday_name = st.selectbox(
    "Weekday",
    list(weekday_options.keys())
)

weekday = weekday_options[weekday_name]

workingday_option = st.selectbox(
    "Working Day",
    ["No", "Yes"]
)

workingday = 1 if workingday_option == "Yes" else 0

weather_options = {
    "Clear / Few Clouds": 1,
    "Mist / Cloudy": 2,
    "Light Rain / Light Snow": 3,
    "Heavy Rain / Snow / Fog": 4
}

weather_name = st.selectbox(
    "Weather Condition",
    list(weather_options.keys())
)

weathersit = weather_options[weather_name]

temp = st.slider(
    "Temperature (0 to 1)",
    0.0, 1.0, 0.5
)

atemp = st.slider(
    "Feels-like Temperature (0 to 1)",
    0.0, 1.0, 0.5
)

hum = st.slider(
    "Humidity (0 to 1)",
    0.0, 1.0, 0.5
)

windspeed = st.slider(
    "Wind Speed (0 to 1)",
    0.0, 1.0, 0.2
)

# Prediction button
if st.button("Predict Bike Rentals"):

    input_data = pd.DataFrame([{
    "season": season,
    "yr": yr,
    "mnth": mnth,
    "hr": hr,
    "holiday": holiday,
    "weekday": weekday,
    "workingday": workingday,
    "weathersit": weathersit,
    "temp": temp,
    "atemp": atemp,
    "hum": hum,
    "windspeed": windspeed,

    # Date-based features
    "year_from_date": year_from_date,
    "day": day,
    "dayofyear": dayofyear,
    "month_from_date": month_from_date
}])

    # Make prediction
    prediction = model.predict(input_data)

    # Display result
    st.success(
        f"Predicted Bike Rentals: {max(0, round(prediction[0]))}"
    )
