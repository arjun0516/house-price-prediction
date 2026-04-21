import streamlit as st
import numpy as np
import pickle

# Load model and scaler
st.markdown("## 🏠 House Price Prediction App")
st.markdown("Enter details below to estimate house price.")
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))



# Numerical inputs
area = st.number_input("Area", min_value=0)
bedrooms = st.number_input("Bedrooms", min_value=0)
bathrooms = st.number_input("Bathrooms", min_value=0)
stories = st.number_input("Stories", min_value=0)
parking = st.number_input("Parking", min_value=0)

# Categorical inputs (convert to 0/1)
mainroad = st.selectbox("Main Road", ["Yes", "No"])
guestroom = st.selectbox("Guest Room", ["Yes", "No"])
basement = st.selectbox("Basement", ["Yes", "No"])
hotwaterheating = st.selectbox("Hot Water Heating", ["Yes", "No"])
airconditioning = st.selectbox("Air Conditioning", ["Yes", "No"])
prefarea = st.selectbox("Preferred Area", ["Yes", "No"])

furnishing = st.selectbox("Furnishing Status", ["Furnished", "Semi-Furnished", "Unfurnished"])

# Convert to numbers
mainroad_yes = 1 if mainroad == "Yes" else 0
guestroom_yes = 1 if guestroom == "Yes" else 0
basement_yes = 1 if basement == "Yes" else 0
hotwaterheating_yes = 1 if hotwaterheating == "Yes" else 0
airconditioning_yes = 1 if airconditioning == "Yes" else 0
prefarea_yes = 1 if prefarea == "Yes" else 0

furnishingstatus_semi = 1 if furnishing == "Semi-Furnished" else 0
furnishingstatus_unfurnished = 1 if furnishing == "Unfurnished" else 0

# Prediction
if st.button("Predict Price"):

    features = np.array([[
        area, bedrooms, bathrooms, stories, parking,
        mainroad_yes, guestroom_yes, basement_yes,
        hotwaterheating_yes, airconditioning_yes, prefarea_yes,
        furnishingstatus_semi, furnishingstatus_unfurnished
    ]])

    features_scaled = scaler.transform(features)
    prediction = model.predict(features_scaled)

    st.markdown(f"### 💰 Predicted Price: $ {prediction[0]:,.2f}")