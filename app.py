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
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM EXECUTIVE UI DESIGN
# =====================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {
    --bg-canvas: #F3F5F9;
    --bg-surface: #FFFFFF;
    --bg-sidebar: #0B1220;
    --bg-sidebar-card: #131D31;
    --text-primary: #0F172A;
    --text-secondary: #475569;
    --text-muted: #64748B;
    --border-subtle: #E2E8F0;
    --border-strong: #CBD5E1;
    --accent: #4F46E5;
    --accent-hover: #4338CA;
    --accent-soft: #EEF2FF;
    --risk-fg: #DC2626;
    --risk-bg: #FEF2F2;
    --risk-border: #FECACA;
    --safe-fg: #059669;
    --safe-bg: #ECFDF5;
    --safe-border: #A7F3D0;
}

html, body, [class*="css"], .stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(circle at 12% 0%, rgba(79, 70, 229, 0.06), transparent 36%),
        radial-gradient(circle at 88% 4%, rgba(16, 185, 129, 0.05), transparent 32%),
        var(--bg-canvas);
    color: var(--text-primary);
}

.block-container {
    max-width: 1480px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

/* ---------- SIDEBAR ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B1220 0%, #0F172A 100%) !important;
    border-right: 1px solid rgba(148, 163, 184, 0.14);
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
    padding-left: 1.15rem;
    padding-right: 1.15rem;
}

section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown div,
section[data-testid="stSidebar"] label {
    color: #CBD5E1;
}

.sb-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding-bottom: 1.25rem;
    margin-bottom: 1.25rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.15);
}

.sb-logo {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 19px;
    color: #FFFFFF;
    box-shadow: 0 8px 18px rgba(79, 70, 229, 0.35);
    flex-shrink: 0;
}

.sb-title {
    font-size: 18px;
    font-weight: 800;
    color: #FFFFFF !important;
    letter-spacing: -0.02em;
    line-height: 1.15;
}

.sb-subtitle {
    font-size: 11px;
    color: #94A3B8 !important;
    font-weight: 500;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

.sb-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #64748B !important;
    margin: 1.1rem 0 0.55rem 0;
}

.sb-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 12px;
    padding: 13px 14px;
    margin-bottom: 10px;
}

.sb-status-row {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12.5px;
    font-weight: 600;
    color: #E2E8F0 !important;
}

.sb-dot {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: #10B981;
    box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.18);
    flex-shrink: 0;
}

.sb-muted {
    font-size: 11.5px;
    color: #94A3B8 !important;
    margin-top: 6px;
    line-height: 1.45;
}

.sb-step {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 8px 0;
    border-bottom: 1px solid rgba(148, 163, 184, 0.08);
}

.sb-step:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.sb-step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    font-weight: 700;
    color: #A5B4FC !important;
    background: rgba(79, 70, 229, 0.2);
    border: 1px solid rgba(129, 140, 248, 0.25);
    border-radius: 6px;
    padding: 2px 6px;
    margin-top: 1px;
    flex-shrink: 0;
}

.sb-step-title {
    font-size: 12.5px;
    font-weight: 600;
    color: #E2E8F0 !important;
    line-height: 1.25;
}

.sb-step-meta {
    font-size: 11px;
    color: #94A3B8 !important;
    margin-top: 2px;
}

.sb-artifact {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10.5px;
    color: #CBD5E1 !important;
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 7px;
    padding: 6px 9px;
    margin-top: 6px;
    word-break: break-all;
}

/* ---------- HERO HEADER ---------- */
.hero-shell {
    background: linear-gradient(125deg, #0F172A 0%, #1E293B 58%, #312E81 100%);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 18px;
    padding: 24px 28px;
    margin-bottom: 22px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.10);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
}

.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #C7D2FE;
    background: rgba(79, 70, 229, 0.28);
    border: 1px solid rgba(165, 180, 252, 0.25);
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.15;
    margin: 0;
}

.hero-subtitle {
    color: #CBD5E1;
    font-size: 14px;
    font-weight: 400;
    margin-top: 6px;
    max-width: 620px;
}

.hero-stats {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

.hero-stat-pill {
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 12px;
    padding: 10px 15px;
    min-width: 112px;
}

.hero-stat-label {
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #94A3B8;
}

.hero-stat-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 3px;
}

/* ---------- CLEAN FORM WRAPPER & CARDS ---------- */
div[data-testid="stForm"] {
    border: none !important;
    padding: 0 !important;
    background: transparent !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-surface) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 16px !important;
    padding: 20px 22px !important;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03), 0 6px 18px rgba(15, 23, 42, 0.03) !important;
}

.workspace-bar {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: 12px;
}

.workspace-title {
    color: var(--text-primary);
    font-size: 17px;
    font-weight: 750;
    letter-spacing: -0.02em;
}

.workspace-sub {
    color: var(--text-muted);
    font-size: 12.5px;
    font-weight: 500;
}

.card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 12px;
    margin-bottom: 14px;
    border-bottom: 1px solid #F1F5F9;
}

.card-header-left {
    display: flex;
    align-items: center;
    gap: 11px;
}

.step-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    color: #4F46E5;
    background: #EEF2FF;
    border: 1px solid #C7D2FE;
    border-radius: 8px;
    padding: 4px 8px;
    flex-shrink: 0;
}

.section-heading {
    color: #0F172A;
    font-size: 15.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    line-height: 1.2;
}

.section-description {
    color: #64748B;
    font-size: 12px;
    margin-top: 2px;
}

.section-chip {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10.5px;
    font-weight: 600;
    color: #475569;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 999px;
    padding: 3px 9px;
    white-space: nowrap;
}

/* ---------- INPUTS ---------- */
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] p {
    color: #334155 !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    letter-spacing: 0.005em;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
    color: #0F172A !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input,
div[data-baseweb="input"] input {
    color: #0F172A !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
}

div[data-baseweb="select"] > div:hover,
div[data-baseweb="input"] > div:hover {
    border-color: #94A3B8 !important;
    background-color: #FFFFFF !important;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within {
    border-color: var(--accent) !important;
    background-color: #FFFFFF !important;
    box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.14) !important;
}

div[data-baseweb="input"] button {
    color: #475569 !important;
    background: transparent !important;
}

/* Dropdown menu readability */
div[data-baseweb="popover"] ul {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 10px !important;
}

div[data-baseweb="popover"] li {
    color: #0F172A !important;
    font-size: 13.5px !important;
}

/* ---------- PRIMARY ACTION BUTTON ---------- */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #4F46E5 0%, #3730A3 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    min-height: 50px !important;
    font-size: 15px !important;
    font-weight: 650 !important;
    letter-spacing: -0.01em !important;
    box-shadow: 0 8px 20px rgba(79, 70, 229, 0.25) !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s ease !important;
    margin-top: 4px;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.06);
    transform: translateY(-1px);
    box-shadow: 0 12px 24px rgba(79, 70, 229, 0.32) !important;
    color: #FFFFFF !important;
}

div.stButton > button:active,
div[data-testid="stFormSubmitButton"] > button:active {
    transform: translateY(0);
}

/* ---------- RESULT PANEL ---------- */
.result-badge-risk {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--risk-fg);
    background: var(--risk-bg);
    border: 1px solid var(--risk-border);
    padding: 4px 10px;
    border-radius: 999px;
}

.result-badge-safe {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--safe-fg);
    background: var(--safe-bg);
    border: 1px solid var(--safe-border);
    padding: 4px 10px;
    border-radius: 999px;
}

.result-badge-idle {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #4F46E5;
    background: #EEF2FF;
    border: 1px solid #C7D2FE;
    padding: 4px 10px;
    border-radius: 999px;
}

.gauge-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 18px 8px 10px 8px;
}

.result-label {
    color: #64748B;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.result-value {
    font-family: 'JetBrains Mono', monospace;
    color: #0F172A;
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.02em;
    margin-top: 2px;
}

.result-caption {
    color: #475569;
    font-size: 12.5px;
    line-height: 1.5;
    margin-top: 4px;
    text-align: center;
}

.idle-title {
    color: #0F172A;
    font-size: 17px;
    font-weight: 750;
    margin-top: 12px;
    text-align: center;
}

.idle-text {
    color: #64748B;
    font-size: 13px;
    line-height: 1.55;
    text-align: center;
    max-width: 300px;
    margin: 6px auto 14px auto;
}

.snapshot-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin-top: 14px;
}

.snapshot-item {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 9px 11px;
}

.snapshot-k {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #64748B;
}

.snapshot-v {
    font-size: 13px;
    font-weight: 650;
    color: #0F172A;
    margin-top: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.check-list {
    margin-top: 14px;
    border-top: 1px solid #F1F5F9;
    padding-top: 12px;
}

.check-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 7px 0;
    font-size: 12.5px;
    color: #334155;
    border-bottom: 1px dashed #E2E8F0;
}

.check-row:last-child {
    border-bottom: none;
}

.check-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    color: #4F46E5;
    background: #EEF2FF;
    border-radius: 6px;
    padding: 2px 7px;
}

/* Styled native alerts & progress bar */
div[data-testid="stAlert"] {
    border-radius: 11px !important;
    padding: 12px 14px !important;
    font-weight: 600 !important;
    font-size: 13.5px !important;
    margin-top: 10px !important;
    margin-bottom: 8px !important;
}

div[data-testid="stProgress"] {
    margin-top: 8px !important;
}

div[data-testid="stProgress"] > div > div,
div[data-testid="stProgress"] [role="progressbar"] {
    background-color: #E2E8F0 !important;
    border-radius: 999px !important;
    height: 9px !important;
}

div[data-testid="stProgress"] > div > div > div > div,
div[data-testid="stProgress"] [role="progressbar"] > div {
    border-radius: 999px !important;
}

/* ---------- FOOTER ---------- */
.footer {
    text-align: center;
    color: #64748B;
    font-size: 12.5px;
    padding-top: 26px;
    padding-bottom: 6px;
    margin-top: 18px;
    border-top: 1px solid #E2E8F0;
}

.footer strong {
    color: #334155;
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
# SIDEBAR NAVIGATION & MODEL STATUS
# =====================================================

with st.sidebar:
    st.markdown(
        """
<div class="sb-brand">
<div class="sb-logo">📊</div>
<div>
<div class="sb-title">ChurnIQ</div>
<div class="sb-subtitle">Retention Suite</div>
</div>
</div>

<div class="sb-label">System Status</div>
<div class="sb-card">
<div class="sb-status-row"><span class="sb-dot"></span>Model Ready</div>
<div class="sb-muted">Cached inference artifacts loaded for real-time customer churn scoring.</div>
</div>

<div class="sb-label">Input Workflow</div>
<div class="sb-card">
<div class="sb-step">
<div class="sb-step-num">01</div>
<div>
<div class="sb-step-title">Customer Profile</div>
<div class="sb-step-meta">Demographics &amp; core lines</div>
</div>
</div>
<div class="sb-step">
<div class="sb-step-num">02</div>
<div>
<div class="sb-step-title">Additional Services</div>
<div class="sb-step-meta">Security, support &amp; streaming</div>
</div>
</div>
<div class="sb-step">
<div class="sb-step-num">03</div>
<div>
<div class="sb-step-title">Billing &amp; Contract</div>
<div class="sb-step-meta">Terms, payment &amp; charges</div>
</div>
</div>
<div class="sb-step">
<div class="sb-step-num">04</div>
<div>
<div class="sb-step-title">Prediction Output</div>
<div class="sb-step-meta">Status &amp; churn probability</div>
</div>
</div>
</div>

<div class="sb-label">Loaded Artifacts</div>
<div class="sb-card">
<div class="sb-muted" style="margin-top:0;">Active files powering predictions:</div>
<div class="sb-artifact">customer_churn_model.pkl</div>
<div class="sb-artifact">feature_columns.pkl</div>
</div>
""",
        unsafe_allow_html=True
    )

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    """
<div class="hero-shell">
<div>
<div class="hero-eyebrow">● Machine Learning Application</div>
<h1 class="hero-title">Customer Churn Prediction</h1>
<div class="hero-subtitle">Understand customer behavior, evaluate service subscriptions, and identify potential churn risks in a unified assessment workspace.</div>
</div>
<div class="hero-stats">
<div class="hero-stat-pill">
<div class="hero-stat-label">Inputs</div>
<div class="hero-stat-value">19 Fields</div>
</div>
<div class="hero-stat-pill">
<div class="hero-stat-label">Sections</div>
<div class="hero-stat-value">3 Groups</div>
</div>
<div class="hero-stat-pill">
<div class="hero-stat-label">Output</div>
<div class="hero-stat-value">Live Score</div>
</div>
</div>
</div>
""",
    unsafe_allow_html=True
)

# =====================================================
# MAIN TWO-COLUMN WORKSPACE
# =====================================================

form_col, result_col = st.columns([1.62, 1], gap="large")

with form_col:

    st.markdown(
        """
<div class="workspace-bar">
<div class="workspace-title">Customer Information</div>
<div class="workspace-sub">Complete the three sections below to generate a prediction</div>
</div>
""",
        unsafe_allow_html=True
    )

    with st.form("customer_form"):

        # SECTION 1: CUSTOMER PROFILE

        with st.container(border=True):

            st.markdown(
                """
<div class="card-header">
<div class="card-header-left">
<span class="step-badge">01</span>
<div>
<div class="section-heading">Customer Profile</div>
<div class="section-description">Personal information and core service usage</div>
</div>
</div>
<span class="section-chip">8 fields</span>
</div>
""",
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

        # SECTION 2: ADDITIONAL SERVICES

        with st.container(border=True):

            st.markdown(
                """
<div class="card-header">
<div class="card-header-left">
<span class="step-badge">02</span>
<div>
<div class="section-heading">Additional Services</div>
<div class="section-description">Add-on security, support, and streaming subscriptions</div>
</div>
</div>
<span class="section-chip">6 fields</span>
</div>
""",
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

        # SECTION 3: BILLING AND CONTRACT

        with st.container(border=True):

            st.markdown(
                """
<div class="card-header">
<div class="card-header-left">
<span class="step-badge">03</span>
<div>
<div class="section-heading">Billing &amp; Contract</div>
<div class="section-description">Contract duration, payment method, and charge history</div>
</div>
</div>
<span class="section-chip">5 fields</span>
</div>
""",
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

        submitted = st.form_submit_button(
            "🔍 Predict Customer Churn",
            use_container_width=True
        )

# =====================================================
# PREDICTION LOGIC & RESULT CONSOLE
# =====================================================

with result_col:

    st.markdown(
        """
<div class="workspace-bar">
<div class="workspace-title">Prediction Result</div>
<div class="workspace-sub">Risk readout</div>
</div>
""",
        unsafe_allow_html=True
    )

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
        # PREDICTION RESULT DISPLAY
        # =================================================

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(customer_encoded)[0]

            churn_probability = probabilities[
                list(model.classes_).index("Yes")
            ]

            probability_percentage = churn_probability * 100

            # Visual styling tokens derived strictly from prediction
            is_churn = prediction == "Yes"
            ring_color = "#DC2626" if is_churn else "#059669"
            track_color = "#FEE2E2" if is_churn else "#D1FAE5"
            badge_html = (
                '<span class="result-badge-risk">● Churn Risk</span>'
                if is_churn
                else '<span class="result-badge-safe">● Likely Retained</span>'
            )
            circumference = 364.42
            clamped_prob = max(0.0, min(1.0, float(churn_probability)))
            dash_offset = circumference * (1.0 - clamped_prob)

            with st.container(border=True):

                st.markdown(
                    f"""
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
<div class="result-label">CUSTOMER STATUS</div>
{badge_html}
</div>
<div class="gauge-wrap">
<svg width="168" height="168" viewBox="0 0 140 140">
<circle cx="70" cy="70" r="58" fill="none" stroke="{track_color}" stroke-width="11" />
<circle cx="70" cy="70" r="58" fill="none" stroke="{ring_color}" stroke-width="11"
stroke-linecap="round"
stroke-dasharray="{circumference:.2f}"
stroke-dashoffset="{dash_offset:.2f}"
transform="rotate(-90 70 70)" />
<text x="70" y="67" text-anchor="middle" font-family="JetBrains Mono, monospace"
font-size="22" font-weight="700" fill="#0F172A">{probability_percentage:.2f}%</text>
<text x="70" y="86" text-anchor="middle" font-family="Inter, sans-serif"
font-size="8.5" font-weight="700" letter-spacing="0.9" fill="#64748B">CHURN PROBABILITY</text>
</svg>
</div>
""",
                    unsafe_allow_html=True
                )

                if prediction == "Yes":

                    st.error(
                        "⚠️ This customer is likely to churn."
                    )

                    st.markdown(
                        '<div class="result-caption">Potential churn risk detected.</div>',
                        unsafe_allow_html=True
                    )

                else:

                    st.success(
                        "✅ This customer is likely to stay."
                    )

                    st.markdown(
                        '<div class="result-caption">Customer is predicted to stay.</div>',
                        unsafe_allow_html=True
                    )

                st.markdown(
                    f"""
<style>
div[data-testid="stProgress"] > div > div > div > div,
div[data-testid="stProgress"] [role="progressbar"] > div {{
    background-color: {ring_color} !important;
}}
</style>
<div style="display:flex; justify-content:space-between; align-items:baseline; margin-top:16px;">
<div class="result-label">CHURN PROBABILITY</div>
<div class="result-value" style="font-size:20px; color:{ring_color};">{probability_percentage:.2f}%</div>
</div>
""",
                    unsafe_allow_html=True
                )

                st.progress(float(churn_probability))

                st.markdown(
                    f"""
<div class="snapshot-grid">
<div class="snapshot-item">
<div class="snapshot-k">Contract</div>
<div class="snapshot-v">{contract}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Tenure</div>
<div class="snapshot-v">{tenure} months</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Monthly Charges</div>
<div class="snapshot-v">&#36;{monthly_charges:,.2f}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Total Charges</div>
<div class="snapshot-v">&#36;{total_charges:,.2f}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Internet Service</div>
<div class="snapshot-v">{internet_service}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Payment Method</div>
<div class="snapshot-v" title="{payment_method}">{payment_method}</div>
</div>
</div>
""",
                    unsafe_allow_html=True
                )

        else:

            with st.container(border=True):

                st.markdown(
                    '<div class="result-label" style="margin-bottom:8px;">CUSTOMER STATUS</div>',
                    unsafe_allow_html=True
                )

                if prediction == "Yes":
                    st.error(
                        "⚠️ This customer is likely to churn."
                    )

                else:
                    st.success(
                        "✅ This customer is likely to stay."
                    )

                st.markdown(
                    f"""
<div class="snapshot-grid">
<div class="snapshot-item">
<div class="snapshot-k">Contract</div>
<div class="snapshot-v">{contract}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Tenure</div>
<div class="snapshot-v">{tenure} months</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Monthly Charges</div>
<div class="snapshot-v">&#36;{monthly_charges:,.2f}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Total Charges</div>
<div class="snapshot-v">&#36;{total_charges:,.2f}</div>
</div>
</div>
""",
                    unsafe_allow_html=True
                )

    else:

        with st.container(border=True):

            st.markdown(
                """
<div style="display:flex; justify-content:space-between; align-items:center;">
<div class="result-label">ASSESSMENT PANEL</div>
<span class="result-badge-idle">● Awaiting Input</span>
</div>
<div class="gauge-wrap" style="padding-top:24px;">
<svg width="160" height="160" viewBox="0 0 140 140">
<circle cx="70" cy="70" r="58" fill="none" stroke="#E2E8F0" stroke-width="10" stroke-dasharray="6 6" />
<text x="70" y="68" text-anchor="middle" font-family="JetBrains Mono, monospace"
font-size="24" font-weight="700" fill="#94A3B8">--%</text>
<text x="70" y="86" text-anchor="middle" font-family="Inter, sans-serif"
font-size="8.5" font-weight="700" letter-spacing="0.9" fill="#94A3B8">CHURN PROBABILITY</text>
</svg>
</div>
<div class="idle-title">Ready to Score Customer</div>
<div class="idle-text">Review or update the customer attributes on the left, then click <strong>Predict Customer Churn</strong> to view status and risk probability here.</div>
<div class="check-list">
<div class="check-row">
<span>01 · Customer Profile</span>
<span class="check-tag">8 inputs</span>
</div>
<div class="check-row">
<span>02 · Additional Services</span>
<span class="check-tag">6 inputs</span>
</div>
<div class="check-row">
<span>03 · Billing &amp; Contract</span>
<span class="check-tag">5 inputs</span>
</div>
</div>
""",
                unsafe_allow_html=True
            )

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
<div class="footer">
<strong>ChurnIQ</strong> · Customer Churn Prediction | Machine Learning Project<br>
Built with Python, Scikit-learn and Streamlit
</div>
""",
    unsafe_allow_html=True
)
