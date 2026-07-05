import streamlit as st
import pandas as pd
import pickle

# Load files
model = pickle.load(open("model.pkl", "rb"))
sc = pickle.load(open("sc.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders.pkl", "rb"))

st.set_page_config(page_title="Customer Churn Prediction")

st.title("📞 Customer Churn Prediction")

st.write("Enter customer details below:")

gender = st.selectbox("Gender", ["Female", "Male"])
SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
Partner = st.selectbox("Partner", ["No", "Yes"])
Dependents = st.selectbox("Dependents", ["No", "Yes"])


tenure_group = st.selectbox(
    "Tenure Group",
    ["0-12", "13-24", "25-36", "37-48", "49-60", "61-72"]
)

PhoneService = st.selectbox("Phone Service", ["No", "Yes"])

MultipleLines = st.selectbox(
    "Multiple Lines",
    ["No", "Yes", "No phone service"]
)

InternetService = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

OnlineSecurity = st.selectbox(
    "Online Security",
    ["No", "Yes", "No internet service"]
)

OnlineBackup = st.selectbox(
    "Online Backup",
    ["No", "Yes", "No internet service"]
)

DeviceProtection = st.selectbox(
    "Device Protection",
    ["No", "Yes", "No internet service"]
)

TechSupport = st.selectbox(
    "Tech Support",
    ["No", "Yes", "No internet service"]
)

StreamingTV = st.selectbox(
    "Streaming TV",
    ["No", "Yes", "No internet service"]
)

StreamingMovies = st.selectbox(
    "Streaming Movies",
    ["No", "Yes", "No internet service"]
)

Contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

PaperlessBilling = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

PaymentMethod = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0)

TotalCharges = st.number_input("Total Charges", min_value=0.0)

# Encode categorical inputs
gender = label_encoders["gender"].transform([gender])[0]
Partner = label_encoders["Partner"].transform([Partner])[0]
Dependents = label_encoders["Dependents"].transform([Dependents])[0]
tenure_group = label_encoders["tenure_group"].transform([tenure_group])[0]
PhoneService = label_encoders["PhoneService"].transform([PhoneService])[0]
MultipleLines = label_encoders["MultipleLines"].transform([MultipleLines])[0]
InternetService = label_encoders["InternetService"].transform([InternetService])[0]
OnlineSecurity = label_encoders["OnlineSecurity"].transform([OnlineSecurity])[0]
OnlineBackup = label_encoders["OnlineBackup"].transform([OnlineBackup])[0]
DeviceProtection = label_encoders["DeviceProtection"].transform([DeviceProtection])[0]
TechSupport = label_encoders["TechSupport"].transform([TechSupport])[0]
StreamingTV = label_encoders["StreamingTV"].transform([StreamingTV])[0]
StreamingMovies = label_encoders["StreamingMovies"].transform([StreamingMovies])[0]
Contract = label_encoders["Contract"].transform([Contract])[0]
PaperlessBilling = label_encoders["PaperlessBilling"].transform([PaperlessBilling])[0]
PaymentMethod = label_encoders["PaymentMethod"].transform([PaymentMethod])[0]

# Input DataFrame
input_data = pd.DataFrame([[
    gender,
    SeniorCitizen,
    Partner,
    Dependents,
    PhoneService,
    MultipleLines,
    InternetService,
    OnlineSecurity,
    OnlineBackup,
    DeviceProtection,
    TechSupport,
    StreamingTV,
    StreamingMovies,
    Contract,
    PaperlessBilling,
    PaymentMethod,
    MonthlyCharges,
    TotalCharges,
    tenure_group]], 
    columns=[
    'gender',
    'SeniorCitizen',
    'Partner',
    'Dependents',
    'PhoneService',
    'MultipleLines',
    'InternetService',
    'OnlineSecurity',
    'OnlineBackup',
    'DeviceProtection',
    'TechSupport',
    'StreamingTV',
    'StreamingMovies',
    'Contract',
    'PaperlessBilling',
    'PaymentMethod',
    'MonthlyCharges',
    'TotalCharges',
    'tenure_group'
])

# Scale
input_scaled = sc.transform(input_data)

if st.button("Predict"):

    prediction = model.predict(input_scaled)[0]

    if prediction == 1:
        st.error("⚠️ Customer is likely to Churn.")
    else:
        st.success("✅ Customer is likely to Stay.")