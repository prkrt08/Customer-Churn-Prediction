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
