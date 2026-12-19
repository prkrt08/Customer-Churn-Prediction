from pathlib import Path
import pickle

import pandas as pd
import streamlit as st

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
)

# =====================================================
# STYLES
# =====================================================
st.markdown(
    """
    <style>
        .result-label {
            font-size: 0.9rem;
            font-weight: 600;
            letter-spacing: 0.04em;
            opacity: 0.8;
            margin-bottom: 0.25rem;
        }
        .result-value {
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        .footer {
            text-align: center;
            font-size: 0.85rem;
            opacity: 0.7;
            margin-top: 2.5rem;
            padding-top: 1rem;
            border-top: 1px solid rgba(128, 128, 128, 0.25);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# MODEL LOADING
# =====================================================
# Change this to match your actual model filename in the repo
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"


@st.cache_resource
def load_model(path: Path):
    if path.suffix == ".joblib":
        import joblib

        return joblib.load(path)
    try:
        with open(path, "rb") as f:
            return pickle.load(f)
    except Exception:
        import joblib

        return joblib.load(path)


# =====================================================
# HEADER
# =====================================================
st.title("📊 Customer Churn Prediction")
st.write("Enter customer details below to predict whether they are likely to churn.")

if not MODEL_PATH.exists():
    st.error(
        f"Model file not found at `{MODEL_PATH.name}`. "
        "Update `MODEL_PATH` in `app.py` to match your saved model filename."
    )
    st.stop()

try:
    model = load_model(MODEL_PATH)
except Exception as exc:
    st.error(f"Failed to load model `{MODEL_PATH.name}`: {exc}")
    st.stop()

# =====================================================
# INPUT FORM
# =====================================================
with st.form("churn_form"):
    c1, c2, c3 = st.columns(3)

    with c1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        senior_citizen = st.selectbox("Senior Citizen", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
        partner = st.selectbox("Partner", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["Yes", "No"])
        tenure = st.number_input("Tenure (months)", min_value=0, max_value=100, value=12)
        phone_service = st.selectbox("Phone Service", ["Yes", "No"])

    with c2:
        multiple_lines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
        internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
        online_security = st.selectbox("Online Security", ["No", "Yes", "No internet service"])
        online_backup = st.selectbox("Online Backup", ["No", "Yes", "No internet service"])
        device_protection = st.selectbox("Device Protection", ["No", "Yes", "No internet service"])
        tech_support = st.selectbox("Tech Support", ["No", "Yes", "No internet service"])

    with c3:
        streaming_tv = st.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
        streaming_movies = st.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])
        contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
        paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)",
            ],
        )
        monthly_charges = st.number_input("Monthly Charges ($)", min_value=0.0, value=70.0, step=0.5)
        total_charges = st.number_input("Total Charges ($)", min_value=0.0, value=float(tenure * monthly_charges), step=1.0)

    submitted = st.form_submit_button("Predict Churn", type="primary", use_container_width=True)

# =====================================================
# PREDICTION & RESULT
# =====================================================
if submitted:
    # Column names must match the features your model/pipeline was trained on
    input_df = pd.DataFrame(
        [
            {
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
        ]
    )

    try:
        prediction = model.predict(input_df)[0]

        churn_probability = None
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(input_df)[0]
            if hasattr(model, "classes_"):
                classes = [str(c).strip().lower() for c in model.classes_]
                pos_idx = next(
                    (i for i, c in enumerate(classes) if c in {"yes", "1", "true", "churn"}),
                    1 if len(proba) > 1 else 0,
                )
            else:
                pos_idx = 1 if len(proba) > 1 else 0
            churn_probability = float(proba[pos_idx])
    except Exception as exc:
        st.error(
            f"Prediction failed: {exc}\n\n"
            "Check that `input_df` columns and preprocessing match what your model was trained on."
        )
        st.stop()

    is_churn = str(prediction).strip().lower() in {"yes", "1", "true", "churn"}

    with st.container(border=True):
        if churn_probability is not None:
            safe_prob = min(max(churn_probability, 0.0), 1.0)
            probability_percentage = safe_prob * 100

            col1, col2 = st.columns(2)

            with col1:
                if is_churn:
                    st.error("⚠️ This customer is likely to churn.")
                    st.markdown(
                        '<div class="result-label">Customer is predicted to churn.</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    st.success("✅ This customer is likely to stay.")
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
                st.progress(safe_prob)
        else:
            if is_churn:
                st.error("⚠️ This customer is likely to churn.")
            else:
                st.success("✅ This customer is likely to stay.")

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
