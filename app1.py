
import streamlit as st
import pandas as pd
import joblib

st.title("Flight Fare Prediction")
st.write("Enter flight details to predict the ticket price.")

# Load model
model = joblib.load(r"flight_fare.pkl")
columns = joblib.load(r"model_columns.pkl")

# Get user inputs
airline = st.selectbox("Airline", ["AirAsia", "Air_India", "GO_FIRST", "Indigo", "SpiceJet", "Vistara"])

source = st.selectbox("Source City", ["Bangalore", "Chennai", "Delhi", "Hyderabad", "Kolkata", "Mumbai"])

destination = st.selectbox("Destination City", ["Bangalore", "Chennai", "Delhi", "Hyderabad", "Kolkata", "Mumbai"])

departure = st.selectbox("Departure Time", ["Morning", "Afternoon", "Evening", "Night", "Early_Morning", "Late_Night"])

arrival = st.selectbox("Arrival Time", ["Morning", "Afternoon", "Evening", "Night", "Early_Morning", "Late_Night"])

stops = st.selectbox("Stops", ["zero", "one", "two_or_more"])

travel_class = st.selectbox("Class", ["Economy", "Business"])

duration = st.number_input("Duration (Hours)", min_value=0.1, value=2.0)

days_left = st.number_input("Days Left", min_value=1, value=30)

# Predict
if st.button("Predict Price"):

    if source == destination:
        st.warning("Source and destination cannot be the same.")

    else:
        data = pd.DataFrame([{
            "airline": airline,
            "source_city": source,
            "destination_city": destination,
            "departure_time": departure,
            "arrival_time": arrival,
            "stops": stops,
            "class": travel_class,
            "duration": duration,
            "days_left": days_left
        }])

        data = pd.get_dummies(data, drop_first=True, dtype=int)
        data = data.reindex(columns=columns, fill_value=0)

        price = model.predict(data)[0]

        st.success(f"Estimated Flight Price: ₹{price:,.2f}")
