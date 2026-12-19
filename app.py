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
st.markdown(
    """
    <div class="footer">
        Customer Churn Prediction | Machine Learning Project<br>
        Built with Python, Scikit-learn and Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)
