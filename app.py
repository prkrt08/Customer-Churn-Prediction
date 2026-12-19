import streamlit as st

# --- Result display (expects `prediction` and `churn_probability`) ---
# `churn_probability` should be in [0.0, 1.0] (e.g. model.predict_proba(X)[0][1]),
# or `None` if your model does not support predict_proba.
is_churn = str(prediction).strip().lower() in {"yes", "1", "true", "churn"}

with st.container(border=True):
    if churn_probability is not None:
        safe_prob = min(max(float(churn_probability), 0.0), 1.0)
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
