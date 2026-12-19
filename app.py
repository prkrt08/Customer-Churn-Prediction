
import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

model = joblib.load("customer_churn_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

# ---------------- APP HEADER ----------------

st.title("📊 Customer Churn Prediction")
st.write(
    "Predict whether a telecom customer is likely to leave the service."
)

st.divider()

# ---------------- INPUT FORM ----------------

st.subheader("Enter Customer Details")

with st.form("customer_form"):

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Customer Information")

        gender = st.selectbox("Gender", ["Female", "Male"])
        senior_citizen = st.selectbox("Senior Citizen", [0, 1])
        partner = st.selectbox("Partner", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["Yes", "No"])

        tenure = st.number_input(
            "Tenure (Months)", min_value=0, max_value=100, value=12
        )

        phone_service = st.selectbox("Phone Service", ["Yes", "No"])

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["No", "Yes", "No phone service"]
        )

        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["No", "Yes", "No internet service"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["No", "Yes", "No internet service"]
        )

    with col2:
        st.subheader("Services and Billing")

        device_protection = st.selectbox(
            "Device Protection",
            ["No", "Yes", "No internet service"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["No", "Yes", "No internet service"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["No", "Yes", "No internet service"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["No", "Yes", "No internet service"]
        )

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless_billing = st.selectbox(
            "Paperless Billing", ["Yes", "No"]
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

        monthly_charges = st.number_input(
            "Monthly Charges", min_value=0.0, value=70.0
        )

        total_charges = st.number_input(
            "Total Charges", min_value=0.0, value=840.0
        )

    submitted = st.form_submit_button(
        "Predict Churn",
        use_container_width=True
    )

# ---------------- PREDICTION ----------------

if submitted:

    customer = {
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }

    customer_encoded = pd.DataFrame(
        0, index=[0], columns=feature_columns
    )

    numeric_features = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    categorical_features = [
        "gender",
        "Partner",
        "Dependents",
        "PhoneService",
        "MultipleLines",
        "InternetService",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
        "Contract",
        "PaperlessBilling",
        "PaymentMethod"
    ]

    # Add numeric values
    for feature in numeric_features:
        customer_encoded[feature] = customer[feature]

    # Add categorical values using the training feature names
    for feature in categorical_features:

        for column in feature_columns:

            prefix = feature + "_"

            if column.startswith(prefix):

                category = column[len(prefix):]

                if customer[feature] == category:
                    customer_encoded.at[0, column] = 1

    # Generate prediction
    prediction = model.predict(customer_encoded)[0]

    st.divider()
    st.subheader("Prediction Result")

    if prediction == "Yes":
        st.error("⚠️ This customer is likely to churn.")

    else:
        st.success("✅ This customer is likely to stay.")

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(customer_encoded)[0]
        churn_probability = probability[
            list(model.classes_).index("Yes")
        ]

        st.metric(
            "Churn Probability",
            f"{churn_probability * 100:.2f}%"
        )

        st.progress(float(churn_probability))

