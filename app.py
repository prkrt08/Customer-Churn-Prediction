
import streamlit as st
import pandas as pd
import joblib

# =====================================================
# PAGE CONFIGURATION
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
# CUSTOM PROFESSIONAL DESIGN
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: #F5F7FB;
        color: #172B4D;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .section-heading {
        color: #173B70;
        font-size: 21px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .section-description {
        color: #718096;
        font-size: 13px;
        margin-bottom: 18px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 18px;
    }

    label {
        color: #263B59 !important;
        font-weight: 600 !important;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
    }

    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {
        border-color: #2563EB;
        box-shadow: 0 0 0 1px #2563EB;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #2457D6, #3978EF);
        color: white;
        border: none;
        border-radius: 9px;
        min-height: 48px;
        font-size: 16px;
        font-weight: 650;
        transition: 0.2s ease;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #1746B8;
        color: white;
        border: none;
    }

    .result-label {
        color: #64748B;
        font-size: 14px;
        font-weight: 600;
    }

    .result-value {
        color: #173B70;
        font-size: 27px;
        font-weight: 750;
        margin-top: 8px;
    }

    .footer {
        text-align: center;
        color: #94A3B8;
        font-size: 13px;
        padding-top: 30px;
        padding-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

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

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg, #142B50, #2457D6);
        padding: 30px 32px;
        border-radius: 16px;
        margin-bottom: 28px;
    ">

        <div style="
            color: #BFDBFE;
            font-size: 13px;
            font-weight: 600;
            letter-spacing: 1.5px;
            margin-bottom: 10px;
        ">
            MACHINE LEARNING APPLICATION
        </div>

        <div style="
            color: white;
            font-size: 35px;
            font-weight: 750;
            letter-spacing: -1px;
        ">
            📊 Customer Churn Prediction
        </div>

        <div style="
            color: #DBEAFE;
            font-size: 15px;
            margin-top: 10px;
        ">
            Understand customer behavior and identify potential churn risks.
        </div>

    </div>
    """,
    unsafe_allow_html=True
)

# =====================================================
# CUSTOMER INPUT FORM
# =====================================================

st.markdown(
    '<div class="section-heading">Customer Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Enter the customer details below to generate a churn prediction.</div>',
    unsafe_allow_html=True
)

with st.form("customer_form"):

    # SECTION 1: CUSTOMER PROFILE

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">👤 Customer Profile</div>',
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

    # SECTION 2: ADDITIONAL SERVICES

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">🌐 Additional Services</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">Select the services subscribed to by the customer.</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        service_options = [
            "No",
            "Yes",
            "No internet service"
        ]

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

    # SECTION 3: BILLING AND CONTRACT

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">💳 Billing & Contract</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            "<div class='section-description'>Provide the customer's payment and billing details.</div>",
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
        '<div class="section-heading">Prediction Result</div>',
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
                    '<div class="result-label">CUSTOMER STATUS</div>',
                    unsafe_allow_html=True
                )

                if prediction == "Yes":

                    st.error(
                        "⚠️ This customer is likely to churn."
                    )

                    st.markdown(
                        '<div class="result-label">Potential churn risk detected.</div>',
                        unsafe_allow_html=True
                    )

                else:

                    st.success(
                        "✅ This customer is likely to stay."
                    )

                    st.markdown(
                        '<div class="result-label">Customer is predicted to stay.</div>',
                        unsafe_allow_html=True
                    )

            with col2:

                st.markdown(
                    '<div class="result-label">CHURN PROBABILITY</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="result-value">{probability_percentage:.2f}%</div>',
                    unsafe_allow_html=True
                )

                st.progress(float(churn_probability))

    else:

        with st.container(border=True):

            if prediction == "Yes":
                st.error(
                    "⚠️ This customer is likely to churn."
                )

            else:
                st.success(
                    "✅ This customer is likely to stay."
                )

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
    <div class="footer">
        Customer Churn Prediction | Machine Learning Project<br>
        Built with Python, Scikit-learn and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)

# =====================================================

st.set_page_config(
    page_title="ChurnIQ | Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =====================================================
# CUSTOM PROFESSIONAL DESIGN
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: #F5F7FB;
        color: #172B4D;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .section-heading {
        color: #173B70;
        font-size: 21px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .section-description {
        color: #718096;
        font-size: 13px;
        margin-bottom: 18px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 18px;
    }

    label {
        color: #263B59 !important;
        font-weight: 600 !important;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
    }

    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {
        border-color: #2563EB;
        box-shadow: 0 0 0 1px #2563EB;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #2457D6, #3978EF);
        color: white;
        border: none;
        border-radius: 9px;
        min-height: 48px;
        font-size: 16px;
        font-weight: 650;
        transition: 0.2s ease;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #1746B8;
        color: white;
        border: none;
    }

    .result-label {
        color: #64748B;
        font-size: 14px;
        font-weight: 600;
    }

    .result-value {
        color: #173B70;
        font-size: 27px;
        font-weight: 750;
        margin-top: 8px;
    }

    .footer {
        text-align: center;
        color: #94A3B8;
        font-size: 13px;
        padding-top: 30px;
        padding-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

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

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg, #142B50, #2457D6);
        padding: 30px 32px;
        border-radius: 16px;
        margin-bottom: 28px;
    ">
        <div style="
            color: #BFDBFE;
            font-size: 13px;
            font-weight: 600;
            letter-spacing: 1.5px;
            margin-bottom: 10px;
        ">
            MACHINE LEARNING APPLICATION
        </div>

        <div style="
            color: white;
            font-size: 35px;
            font-weight: 750;
            letter-spacing: -1px;
        ">
            📊 Customer Churn Prediction
        </div>

        <div style="
            color: #DBEAFE;
            font-size: 15px;
            margin-top: 10px;
        ">
            Understand customer behavior and identify potential churn risks.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# CUSTOMER INPUT FORM
# =====================================================

st.markdown(
    '<div class="section-heading">Customer Information</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-description">Enter the customer details below to generate a churn prediction.</div>',
    unsafe_allow_html=True,
)

with st.form("customer_form"):

    # SECTION 1: CUSTOMER PROFILE

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">👤 Customer Profile</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="section-description">Personal information and service usage.</div>',
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            gender = st.selectbox(
                "Gender",
                ["Female", "Male"],
            )

            senior_citizen = st.selectbox(
                "Senior Citizen",
                [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No",
            )

            partner = st.selectbox(
                "Partner",
                ["Yes", "No"],
            )

        with col2:
            dependents = st.selectbox(
                "Dependents",
                ["Yes", "No"],
            )

            tenure = st.number_input(
                "Tenure (Months)",
                min_value=0,
                max_value=100,
                value=12,
            )

            phone_service = st.selectbox(
                "Phone Service",
                ["Yes", "No"],
            )

        with col3:
            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["No", "Yes", "No phone service"],
            )

            internet_service = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"],
            )

    st.write("")

    # SECTION 2: ADDITIONAL SERVICES

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">🌐 Additional Services</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="section-description">Select the services subscribed to by the customer.</div>',
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)

        service_options = [
            "No",
            "Yes",
            "No internet service",
        ]

        with col1:
            online_security = st.selectbox(
                "Online Security",
                service_options,
            )

            online_backup = st.selectbox(
                "Online Backup",
                service_options,
            )

        with col2:
            device_protection = st.selectbox(
                "Device Protection",
                service_options,
            )

            tech_support = st.selectbox(
                "Tech Support",
                service_options,
            )

        with col3:
            streaming_tv = st.selectbox(
                "Streaming TV",
                service_options,
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                service_options,
            )

    st.write("")

    # SECTION 3: BILLING AND CONTRACT

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">💳 Billing & Contract</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div class='section-description'>Provide the customer's payment and billing details.</div>",
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"],
            )

            paperless_billing = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"],
            )

        with col2:
            payment_method = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)",
                ],
            )

            monthly_charges = st.number_input(
                "Monthly Charges ($)",
                min_value=0.0,
                value=70.0,
                step=1.0,
            )

        with col3:
            total_charges = st.number_input(
                "Total Charges ($)",
                min_value=0.0,
                value=840.0,
                step=1.0,
            )

    st.write("")

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True,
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
        "TotalCharges": total_charges,
    }

    customer_encoded = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns,
    )

    numeric_features = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges",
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
        "PaymentMethod",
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
        '<div class="section-heading">Prediction Result</div>',
        unsafe_allow_html=True,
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
                    '<div class="result-label">CUSTOMER STATUS</div>',
                    unsafe_allow_html=True,
                )

                if prediction == "Yes":

                    st.error(
                        "⚠️ This customer is likely to churn."
                    )

                    st.markdown(
                        '<div class="result-label">Potential churn risk detected.</div>',
                        unsafe_allow_html=True,
                    )

                else:

                    st.success(
                        "✅ This customer is likely to stay."
                    )

                    st.markdown(
                        '<div class="result-label">Customer is predicted to stay.</div>',
                        unsafe_allow_html=True,
                    )

            with col2:

                st.markdown(
                    '<div class="result-label">CHURN PROBABILITY</div>',
                    unsafe_allow_html=True,
                )

                st.markdown(
                    f'<div class="result-value">{probability_percentage:.2f}%</div>',
                    unsafe_allow_html=True,
                )

                st.progress(float(churn_probability))

    else:

        with st.container(border=True):

            if prediction == "Yes":
                st.error(
                    "⚠️ This customer is likely to churn."
                )

            else:
                st.success(
                    "✅ This customer is likely to stay."
                )

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
    <div class="footer">
        Customer Churn Prediction | Machine Learning Project<br>
        Built with Python, Scikit-learn and Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)
