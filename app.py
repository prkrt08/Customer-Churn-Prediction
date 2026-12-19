import streamlit as st
import pandas as pd
import joblib

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ChurnIQ | Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CUSTOM DESIGN (UI ONLY)
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg: #EEF2F1;
    --surface: #FFFFFF;
    --ink: #10231F;
    --ink-soft: #4B5F5A;
    --ink-faint: #7A8D88;
    --line: #D5DEDB;
    --accent: #0F766E;
    --accent-dark: #0B5A54;
    --risk: #B42318;
    --risk-bg: #FDECEA;
    --safe: #137A4B;
    --safe-bg: #E6F5EC;
}

/* Base */
html, body, .stApp, .stApp * {
    font-family: 'Instrument Sans', -apple-system, 'Segoe UI', sans-serif;
}

.stApp {
    background-color: var(--bg);
    color: var(--ink);
}

.block-container {
    max-width: 1280px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Page header */
.app-header {
    background: var(--ink);
    border-radius: 14px;
    padding: 30px 34px;
    margin-bottom: 30px;
    border-left: 8px solid var(--accent);
}

.app-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 700;
    letter-spacing: -0.8px;
    line-height: 1.15;
}

.app-subtitle {
    color: #B7C9C5;
    font-size: 15px;
    margin-top: 10px;
    max-width: 640px;
    line-height: 1.5;
}

/* Section headings */
.section-heading {
    color: var(--ink);
    font-size: 20px;
    font-weight: 700;
    letter-spacing: -0.3px;
    margin-bottom: 4px;
}

.section-description {
    color: var(--ink-soft);
    font-size: 14px;
    margin-bottom: 18px;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--surface);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 20px 22px;
}

/* Form wrapper: no extra frame around the three cards */
div[data-testid="stForm"] {
    border: none;
    padding: 0;
    background: transparent;
}

/* Input labels */
div[data-testid="stWidgetLabel"] label p {
    color: var(--ink);
    font-weight: 600;
    font-size: 14px;
}

/* Input fields */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #F8FAF9;
    border: 1px solid var(--line);
    border-radius: 8px;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 1px var(--accent);
}

/* Predict button */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: var(--accent);
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
    min-height: 52px;
    font-size: 16px;
    font-weight: 600;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: var(--accent-dark);
    color: #FFFFFF;
    border: none;
}

div[data-testid="stFormSubmitButton"] > button:focus-visible {
    outline: 3px solid #99D5CF;
    outline-offset: 2px;
}

/* Result */
.result-label {
    color: var(--ink-soft);
    font-size: 14px;
    font-weight: 600;
}

.result-value {
    font-size: 44px;
    font-weight: 700;
    letter-spacing: -1.5px;
    line-height: 1.1;
    margin: 6px 0 12px 0;
}

.result-value.risk { color: var(--risk); }
.result-value.safe { color: var(--safe); }

.result-note {
    color: var(--ink-soft);
    font-size: 14px;
    margin-top: 10px;
}

div[data-testid="stProgress"] > div > div > div {
    background-color: #DDE6E3;
    height: 10px;
}

div[data-testid="stProgress"] > div > div > div > div {
    background-color: var(--accent);
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: var(--line);
}

/* Footer */
.footer {
    text-align: center;
    color: var(--ink-faint);
    font-size: 13px;
    padding-top: 30px;
    padding-bottom: 10px;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD TRAINED MODEL
# =====================================================

@st.cache_resource
def load_model():
    model = joblib.load("customer_churn_model.pkl")
    feature_columns = joblib.load("feature_columns.pkl")
    return model, feature_columns

model, feature_columns = load_model()

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown("""
<div class="app-header">
    <div class="app-title">📊 Customer Churn Prediction</div>
    <div class="app-subtitle">
        Enter a customer's profile, services and billing details to see how likely they are to leave.
    </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# CUSTOMER INPUT FORM
# =====================================================

st.markdown(
    '<div class="section-heading">Customer information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Fill in all three sections, then run the prediction.</div>',
    unsafe_allow_html=True
)

with st.form("customer_form"):

    # -------------------------------------------------
    # SECTION 1: CUSTOMER PROFILE
    # -------------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">👤 Customer profile</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">Personal information and service usage.</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            gender = st.selectbox(
                "Gender",
                ["Female", "Male"]
            )

            senior_citizen = st.selectbox(
                "Senior Citizen",
                [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            partner = st.selectbox(
                "Partner",
                ["Yes", "No"]
            )

        with col2:
            dependents = st.selectbox(
                "Dependents",
                ["Yes", "No"]
            )

            tenure = st.number_input(
                "Tenure (Months)",
                min_value=0,
                max_value=100,
                value=12
            )

            phone_service = st.selectbox(
                "Phone Service",
                ["Yes", "No"]
            )

        with col3:
            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["No", "Yes", "No phone service"]
            )

            internet_service = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

    st.write("")

    # -------------------------------------------------
    # SECTION 2: ADDITIONAL SERVICES
    # -------------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">🌐 Additional services</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">Select the services the customer subscribes to.</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        service_options = ["No", "Yes", "No internet service"]

        with col1:
            online_security = st.selectbox(
                "Online Security",
                service_options
            )

            online_backup = st.selectbox(
                "Online Backup",
                service_options
            )

        with col2:
            device_protection = st.selectbox(
                "Device Protection",
                service_options
            )

            tech_support = st.selectbox(
                "Tech Support",
                service_options
            )

        with col3:
            streaming_tv = st.selectbox(
                "Streaming TV",
                service_options
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                service_options
            )

    st.write("")

    # -------------------------------------------------
    # SECTION 3: BILLING AND CONTRACT
    # -------------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">💳 Billing & contract</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            "<div class=\"section-description\">Payment and billing details for this customer.</div>",
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"]
            )

            paperless_billing = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"]
            )

        with col2:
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
                "Monthly Charges ($)",
                min_value=0.0,
                value=70.0,
                step=1.0
            )

        with col3:
            total_charges = st.number_input(
                "Total Charges ($)",
                min_value=0.0,
                value=840.0,
                step=1.0
            )

    st.write("")

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True
    )

# =====================================================
# PREDICTION LOGIC
# =====================================================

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
        0,
        index=[0],
        columns=feature_columns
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

    # Add numerical values
    for feature in numeric_features:
        customer_encoded[feature] = customer[feature]

    # Add categorical values
    for feature in categorical_features:

        for column in feature_columns:

            prefix = feature + "_"

            if column.startswith(prefix):

                category = column[len(prefix):]

                if customer[feature] == category:
                    customer_encoded.at[0, column] = 1

    # Generate prediction
    prediction = model.predict(customer_encoded)[0]

    # =================================================
    # PREDICTION RESULT
    # =================================================

    st.write("")
    st.divider()

    st.markdown(
        '<div class="section-heading">Prediction result</div>',
        unsafe_allow_html=True
    )

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(customer_encoded)[0]

        churn_probability = probabilities[
            list(model.classes_).index("Yes")
        ]

        probability_percentage = churn_probability * 100

        with st.container(border=True):

            col1, col2 = st.columns([1.4, 1])

            with col1:

                st.markdown(
                    '<div class="result-label">Customer status</div>',
                    unsafe_allow_html=True
                )

                if prediction == "Yes":

                    st.error("⚠️ This customer is likely to churn.")

                    st.markdown(
                        '<div class="result-note">Potential churn risk detected.</div>',
                        unsafe_allow_html=True
                    )

                else:

                    st.success("✅ This customer is likely to stay.")

                    st.markdown(
                        '<div class="result-note">Customer is predicted to stay.</div>',
                        unsafe_allow_html=True
                    )

            with col2:

                st.markdown(
                    '<div class="result-label">Churn probability</div>',
                    unsafe_allow_html=True
                )

                value_class = "risk" if prediction == "Yes" else "safe"

                st.markdown(
                    f'<div class="result-value {value_class}">{probability_percentage:.2f}%</div>',
                    unsafe_allow_html=True
                )

                st.progress(float(churn_probability))

    else:

        with st.container(border=True):

            if prediction == "Yes":
                st.error("⚠️ This customer is likely to churn.")
            else:
                st.success("✅ This customer is likely to stay.")

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    Customer Churn Prediction | Machine Learning Project<br>
    Built with Python, Scikit-learn and Streamlit
</div>
""", unsafe_allow_html=True)
